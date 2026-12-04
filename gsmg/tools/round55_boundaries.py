"""Reproduce the registered Round 55 tests and export one row per expanded gap."""
import argparse
import csv
from collections import Counter, defaultdict
from itertools import accumulate, product
from math import isqrt, log2, prod
from pathlib import Path
from random import Random
import zlib

import numpy as np

from round54_faed import ABC, EXPANSION, ROOT, extract
from fresh_artifact_checks import spiral

DRAWS = 4095
TOTALS = {
    "DBBI": 3275681815859172405428203770,
    "FAED": 351774482512646553418300715657301688582992998039556802721716615534505200063836313626567849346374973812741420243895713792,
}


def expand(s):
    return "".join(EXPANSION[c] for c in s)


def offsets(s):
    return list(accumulate((len(EXPANSION[c]) for c in s), initial=0))


def is_prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))


class Parses:
    """Forward/backward path counts on (number of tokens, expanded offset)."""

    def __init__(self, text, n, weights=None, prescribed=None):
        self.text, self.n = text, n
        self.weights = weights or dict.fromkeys(ABC, 1)
        self.allowed = [(prescribed or {}).get(k, ABC) for k in range(n)]
        self.edges = [[(i + len(word), c) for c, word in EXPANSION.items()
                       if text.startswith(word, i)] for i in range(len(text) + 1)]
        forward = [{0: 1}]
        for k in range(1, n + 1):
            layer = defaultdict(int)
            for i, count in forward[-1].items():
                for j, c in self.edges[i]:
                    if c in self.allowed[k-1] and n - k <= len(text) - j <= 3 * (n - k):
                        layer[j] += count * self.weights[c]
            forward.append(layer)
        self.forward = forward
        self.total = forward[-1][len(text)]
        self.back = [{} for _ in forward]
        self.back[-1][len(text)] = 1
        self.mass = [0] * (len(text) + 1)
        self.mass[-1] = self.total
        for k in reversed(range(n)):
            for i, count in forward[k].items():
                ways = sum(self.weights[c] * self.back[k+1].get(j, 0) for j, c in self.edges[i]
                           if c in self.allowed[k])
                if ways:
                    self.back[k][i] = ways
                    self.mass[i] += count * ways
        assert self.total == self.back[0][0] and sum(self.mass) == (n + 1) * self.total
        self.free = np.array([i for i, m in enumerate(self.mass) if 0 < m < self.total], dtype=int)
        self.p = np.array([m / self.total for m in self.mass])

    def unrank(self, rank):
        """One-to-one enumeration of the unweighted parses in dictionary order."""
        assert 0 <= rank < self.total
        tokens, cuts = [], [0]
        for k in range(self.n):
            for j, c in self.candidates(k, cuts[-1], True):
                count = self.back[k+1].get(j, 0)
                if rank < count:
                    tokens.append(c)
                    cuts.append(j)
                    break
                rank -= count
        assert len(tokens) == self.n and rank == 0
        return "".join(tokens), cuts

    def samples(self, seed):
        assert all(w == 1 for w in self.weights.values())
        rng = Random(seed)
        for _ in range(DRAWS):
            yield self.unrank(rng.randrange(self.total))

    def candidates(self, k, i, budget):
        return [(j, c) for j, c in self.edges[i]
                if not budget or (c in self.allowed[k] and self.back[k+1].get(j))]


def check_small_cases():
    # Evaluate independent direct enumeration, weights, indexed and unindexed marginals, and ranks.
    for source in ("db", "gb", "hfi", "bgdc"):
        n, text = len(source), expand(source)
        brute = ["".join(w) for w in product(ABC, repeat=n) if expand(w) == text]
        for weights in (dict.fromkeys(ABC, 1), dict(zip(ABC, range(1, 10)))):
            p = Parses(text, n, weights)
            values = [prod(weights[c] for c in w) for w in brute]
            mass = Counter()
            ordinal = Counter()
            for w, value in zip(brute, values):
                for k, i in enumerate(offsets(w)):
                    mass[i] += value
                    ordinal[k, i] += value
            assert p.total == sum(values) and p.mass == [mass[i] for i in range(len(text)+1)]
            for k, layer in enumerate(p.forward):
                assert all(x * p.back[k].get(i, 0) == ordinal[k, i] for i, x in layer.items())
            if weights["i"] == 1:
                assert [p.unrank(i)[0] for i in range(p.total)] == brute


def priority_witness(p, source, budget, from_right=False):
    # A priority order exists exactly when every required preference admits a topological ordering.
    required = {}
    cuts = offsets(source)
    for k, chosen in enumerate(source):
        i = cuts[k+1] if from_right else cuts[k]
        if from_right:
            alternatives = [c for c, word in EXPANSION.items() if p.text.endswith(word, 0, i)
                            and (not budget or p.forward[k].get(i-len(word), 0))]
        else:
            alternatives = [c for _, c in p.candidates(k, i, budget)]
        for other in alternatives:
            if other != chosen:
                required.setdefault((chosen, other), (k+1, i))
    for (a, b), pos in required.items():
        if (b, a) in required:
            return (a, b, pos, required[b, a])
    pending = set(ABC)
    while pending:
        available = {b for b in pending if not any((a, b) in required for a in pending)}
        if not available:
            return "longer preference cycle"
        pending -= available
    return "a consistent order exists"


def greedy(p, longest, budget, runs=False):
    i, labels = 0, []
    choose = max if longest else min
    while i < len(p.text):
        candidates = p.candidates(len(labels), i, budget)
        if runs:
            candidates = [(j, c) for j, c in candidates if len(set(EXPANSION[c])) == 1]
        j, c = choose(candidates, key=lambda pair: pair[0])
        labels.append(c)
        i = j
    return "".join(labels)


def rule_report(name, p, source):
    def describe(label, s):
        first = next((k for k, (a, b) in enumerate(zip(s, source), 1) if a != b), None)
        print(name, label, "tokens", len(s), "first divergence (1-based)", first, "exact", s == source)
    for budget in (False, True):
        for longest in (True, False):
            describe(f"budget={budget}, longest={longest}", greedy(p, longest, budget))
        print(name, "priority witness (winner, loser, (token, gap), opposite); budget", budget,
              priority_witness(p, source, budget))
    print(name, "supplementary right-to-left priority witness with budget",
          priority_witness(p, source, True, from_right=True))
    describe("maximal runs, homogeneous longest", greedy(p, True, False, runs=True))
    print(name, "mixed-run canonical tokens", sum(len(set(EXPANSION[c])) > 1 for c in source))
    side = isqrt(len(p.text))
    ends = set(offsets(source))
    print(name, "row ends matched/internal", sum(i in ends for i in range(side, len(p.text), side)), side-1)
    columns = "".join(p.text[j::side] for j in range(side))
    mismatch = next((i for i, (a, b) in enumerate(zip(columns, p.text)) if a != b), None)
    print(name, "column traversal first expanded mismatch (zero-based)", mismatch,
          "multicell canonical footprints", sum(len(EXPANSION[c]) > 1 for c in source))
    # Reset longest matching at every physical row or column end.
    for label, sequence in (("rows", p.text), ("columns", columns)):
        tokens = []
        for i in range(0, len(sequence), side):
            line = sequence[i:i+side]
            while line:
                c = max((c for c in ABC if line.startswith(EXPANSION[c])), key=lambda c: len(EXPANSION[c]))
                tokens.append(c)
                line = line[len(EXPANSION[c]):]
        describe(f"longest within {label}", "".join(tokens))


def mask(cuts, size):
    out = np.zeros(size, dtype=bool)
    out[cuts] = True
    return out


def monte_tail(sample, obs, lower=False):
    sample = np.asarray(sample)
    count = int((sample <= obs + 1e-12).sum() if lower else (sample >= obs - 1e-12).sum())
    return f"{count}/{DRAWS}; p={(count+1)/(DRAWS+1):.6f}"


def global_stats(name, p, source, seed):
    side = isqrt(len(p.text))
    places = np.arange(1, len(p.text))
    # Direct integer complements preserve rare misses even at probabilities very close to one.
    cut_prob = np.array([m/p.total for m in p.mass])
    miss_prob = np.array([(p.total-m)/p.total for m in p.mass])
    def metrics(s, cuts):
        flags = mask(cuts, len(p.mass))
        status_prob = np.where(flags, cut_prob, miss_prob)[places]
        surprise = -np.log2(status_prob)
        row_score = np.bincount((places-1)//side, weights=surprise, minlength=side)
        packed = np.packbits(flags[p.free]).tobytes()
        return [len(zlib.compress(packed, 9)), len(zlib.compress(s.encode(), 9)),
                status_prob.min(), row_score.max()], row_score
    observed, row_scores = metrics(source, offsets(source))
    samples = np.array([metrics(s, cuts)[0] for s, cuts in p.samples(seed)])
    for i, label in enumerate(("compressed discretionary mask bytes", "compressed source bytes",
                               "rarest status", "max row surprisal bits")):
        print(name, label, "observed", observed[i], "null 2.5/50/97.5%",
              np.quantile(samples[:, i], [.025, .5, .975]).round(6), monte_tail(samples[:, i], observed[i], i < 3))
    print(name, "max row (one-based)", np.argmax(row_scores)+1)


def report_gaps(name, p, source, writer):
    ends = {x: k for k, x in enumerate(offsets(source))}
    n = p.total
    rare = {True: [], False: []}
    indexed_forced = forced = impossible = 0
    for i, m in enumerate(p.mass):
        k = ends.get(i)
        cut = k is not None
        joint = p.forward[k][i] * p.back[k][i] if cut else None
        if 0 < i < len(p.text):
            forced += m == n
            impossible += m == 0
            indexed_forced += joint == n
            if 0 < m < n:
                rare[cut].append((m if cut else n-m, i))
        if writer:
            writer.writerow([name, i, int(cut), k if cut else "", "forced" if m == n else
                             "impossible" if m == 0 else "discretionary", m, n, format(m/n, ".15g"),
                             joint if cut else "", format(joint/n, ".15g") if cut else ""])
    print(name, "forced/canonical discretionary/impossible/all discretionary/ordinal forced (internal)",
          forced, p.n-1-forced, impossible, len(p.free), indexed_forced)
    implied = {i for i in range(1, len(p.text)) if "a" in p.text[i-1:i+1] or p.text[i-1:i+1] == "cb"}
    assert implied == {i for i in range(1, len(p.text)) if p.mass[i] == n}
    for cut, values in rare.items():
        min_mass = min(values)[0]
        print(name, "least probable observed", "cuts" if cut else "noncuts",
              [(i, ends.get(i), round(m/n, 6)) for m, i in sorted(values)[:5]],
              "number tied for minimum", sum(m == min_mass for m, i in values))


def dbbi_poster_control(base, source):
    # Published 83-cell branch. The marker choices come from the poster independently of source cuts.
    grid = (ROOT / "work/grid14_klass.txt").read_text().splitlines()
    walk = [grid[14*r+c] for r, c in spiral(14)]
    bits = "".join("1" if color in {"black", "blue"} else "0" for color in walk)
    assert int(bits[:192], 2).to_bytes(24, "big") == b"gsmg.io/theseedisplanted"
    marks = iter("be" if v == "yellow" else "b" for v in walk if v in {"blue", "yellow", "fefe"})
    prescribed, ordinal = {}, 0
    for cell in range(1, 84):
        if is_prime(cell):
            marker = next(marks)
            for c in marker:
                prescribed[ordinal] = c
                ordinal += 1
        else:
            ordinal += 1
    assert ordinal == len(source) and all(source[k] == c for k, c in prescribed.items())
    constrained = Parses(base.text, base.n, prescribed=prescribed)
    new_cuts = [i for i in base.free if constrained.mass[i] == constrained.total]
    new_misses = [i for i in base.free if constrained.mass[i] == 0]
    ends = set(offsets(source))
    assert all(i in ends for i in new_cuts) and all(i not in ends for i in new_misses)
    print("DBBI known poster control, pinned tokens, remaining parses, new forced cuts/noncuts",
          len(prescribed), constrained.total, list(map(int, new_cuts)), list(map(int, new_misses)))


def holdout(train, held_text, n, truth=None):
    base = Parses(held_text, n)
    weights = {c: train.count(c)+1 for c in ABC}
    pred = Parses(held_text, n, weights)
    assert np.array_equal(pred.free, base.free)
    offset = len(expand(train))
    prime = np.array([i for i in base.free if is_prime(offset+i)])
    gap = min(prime, key=lambda i: (base.mass[i], i))
    # Both models share one denominator across all gaps. Compare changes using integer arithmetic.
    peak = max(base.free, key=lambda i: abs(pred.mass[i]*base.total - base.mass[i]*pred.total))
    for label, candidate in (("prime", gap), ("source model", peak)):
        print("forecast", label, "absolute gap", offset+candidate, "uniform", base.p[candidate],
              "weighted", pred.p[candidate], "predict cut", True if label == "prime" else pred.p[candidate] >= .5)
    if truth is None:
        return
    assert expand(truth) == held_text and len(truth) == n
    def scores(cuts):
        flags = mask(cuts, len(base.mass))
        y = flags[base.free]
        gain = np.mean((y-base.p[base.free])**2 - (y-pred.p[base.free])**2)
        return flags[prime].sum(), gain
    cuts = offsets(truth)
    actual = scores(cuts)
    samples = np.array([scores(ends) for _, ends in base.samples(5503)])
    print("holdout split, discretionary n, prime n, observed cuts, expected, tail", offset,
          len(base.free), len(prime), actual[0], base.p[prime].sum(), monte_tail(samples[:, 0], actual[0]))
    y = mask(cuts, len(base.mass))[base.free]
    print("holdout Brier uniform, weighted, gain, tail", np.mean((y-base.p[base.free])**2),
          np.mean((y-pred.p[base.free])**2), actual[1], monte_tail(samples[:, 1], actual[1]))
    ratio = prod(weights[c] for c in truth)*base.total
    print("holdout exact path log2 likelihood gain", log2(ratio)-log2(pred.total),
          "forecast statuses", gap in cuts, peak in cuts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forecast-only", action="store_true")
    parser.add_argument("--write-table", type=Path, help="write exact and decimal probabilities as TSV")
    args = parser.parse_args()
    check_small_cases()
    head, field = extract()
    train, test = field[:285], field[285:]
    holdout(train, expand(test), len(test), None if args.forecast_only else test)
    if args.forecast_only:
        return
    classes = defaultdict(list)
    for a, b in product(ABC, repeat=2):
        classes[expand(a+b)].append(a+b)
    print("all two-token collision classes", [v for v in classes.values() if len(v)>1])
    handle = args.write_table.open("w", newline="") if args.write_table else None
    try:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n") if handle else None
        if writer:
            writer.writerow(["field", "expanded_gap", "canonical_cut", "canonical_ordinal", "status",
                             "cut_numerator", "denominator", "p_cut", "ordinal_numerator", "p_ordinal"])
        for name, source, seed in (("FAED", field, 5501), ("DBBI", head, 5502)):
            p = Parses(expand(source), len(source))
            assert p.total == TOTALS[name]
            side = isqrt(len(p.text))
            label = f"{name} {side}x{side} (row-major):\n"
            saved_rows = (ROOT / "analysis/evidence-package-r8.md").read_text().split(label)[1].splitlines()[:side]
            assert all(len(row) == side for row in saved_rows) and "".join(saved_rows) == p.text
            rule_report(name, p, source)
            report_gaps(name, p, source, writer)
            global_stats(name, p, source, seed)
            if name == "DBBI":
                dbbi_poster_control(p, source)
    finally:
        if handle:
            handle.close()
    print("zlib runtime", zlib.ZLIB_RUNTIME_VERSION)


if __name__ == "__main__":
    main()
