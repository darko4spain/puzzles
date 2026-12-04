"""Round 54. Reconstruct the stated affine audit and test fixed coordinate models."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt
from pathlib import Path
import json
import re

import numpy as np
from scipy.stats import binom, chi2_contingency, hypergeom


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data/testnetbtc"
RESULTS = ARCHIVE / "reproduction/results"
APPLE = ROOT / "data/downloads/applelamps-puzle/gsmgio-5btc-puzzle-master"
ABC = "abcdefghi"
EXPANSION = dict(zip(ABC, ("a", "b", "c", "bb", "bc", "cc", "bbc", "bcc", "ccc")))


def digest(data):
    return sha256(data).hexdigest()


def minimal_bytes(n):
    return n.to_bytes((n.bit_length() + 7) // 8, "big")


def extract():
    pages = [ROOT / "data/gsmg.io/salphaseion-page.html",
             *sorted((ARCHIVE / "reference/artifacts/pages").glob("salphaseion_page_*.html"))]
    soups = []
    for path in pages:
        area = re.search(r"<textarea\b[^>]*>(.*?)</textarea>", path.read_text(), re.S)[1]
        soups.append("".join(area.split()))
    soup = soups[0]
    assert len(soups) == 3 and all(s == soup for s in soups)
    assert soup == (ROOT / "work/salphaseion-joined.txt").read_text().strip()
    assert digest(soup.encode()) == "26e37652067c549c0eee624356be9ffd40a243901197335a41f91fb6c78e6156"
    bits = "".join(f"{c:08b}" for c in b"matrixsumlist").translate(str.maketrans("01", "ab"))
    assert soup.count(bits) == 1
    head, tail = soup.split(bits)
    field, word1, word2, _ = tail.split("z", 3)
    for value, name in [(head, "dbbi"), (field, "faed")]:
        assert value.encode() == (RESULTS / f"{name}.txt").read_bytes()
        print(name, len(value), digest(value.encode()), value[:12], value[-15:], sorted(Counter(value).items()))
    assert len(head) == 91 and len(field) == 570 and set(head) == set(field) == set(ABC)
    for raw, expected in [(word1, b"lastwordsbeforearchichoice"), (word2, b"thispassword")]:
        decoded = minimal_bytes(int(raw.translate(str.maketrans(ABC + "o", "1234567890"))))
        assert decoded == expected
        print("decimal control", len(raw), decoded)
    return head, field


def digit_string(field, multiplier, addend):
    return "".join(str((multiplier * ABC.index(c) + addend) % 9) for c in field)


def claimed_steps(field):
    source = (ARCHIVE / "sources/discussions/puzzlehunt/issues/051.md").read_text()
    post = source.split("### Comment 9 —")[1].split("### Comment 10 —")[0]
    quoted = re.search(r"^f a e d [a-i ]+$", post, re.M)[0].replace(" ", "")
    assert quoted == field
    raw, mapped = re.findall(r"^([0-8]{100,})$", post, re.M)
    claimed_hex = re.search(r"^([0-9a-f]{100,})$", post.split("Step 4:")[1], re.M)[1]
    claimed_text = re.search(r"^\*\*(Cryptography .*?)\*\*$", post, re.M)[1].encode()
    assert bytes.fromhex(claimed_hex) == claimed_text
    for name, actual, quoted_digits in [("raw digits", digit_string(field, 1, 0), raw),
                                         ("affine digits", digit_string(field, 2, -16), mapped)]:
        mismatch = next((i for i, (a, b) in enumerate(zip(actual, quoted_digits)) if a != b),
                        min(len(actual), len(quoted_digits)))
        print(name, "quoted length", len(quoted_digits), "matching prefix length", mismatch,
              "actual/quoted next character", actual[mismatch:mismatch+1], quoted_digits[mismatch:mismatch+1])
    max_width = len(minimal_bytes(9**len(field) - 1))
    print("quoted hex chars, prose bytes, base-9 byte ceiling", len(claimed_hex), len(claimed_text), max_width)
    return claimed_text


def affine_audit(head, field, target):
    # Source formula 2(C-8) = 2C+2 mod 9. Verify its inverse at every symbol.
    digits = digit_string(field, 2, -16)
    assert "".join(ABC[(5 * int(d) + 8) % 9] for d in digits) == field
    for name, text in [("FAED", field), ("DBBI", head)]:
        data = minimal_bytes(int(digit_string(text, 2, -16), 9))
        print("stated base-9 BE", name, len(data), data[:12].hex(), digest(data),
              "keyword", b"cryptography" in data.lower())
    maxima = {}
    outputs = set()
    keyword = full = ascii_only = attempts = 0
    for m, k, reverse, base in product(range(9), range(9), (False, True), (9, 10, 16)):
        if gcd(m, 9) != 1:
            continue
        s = digit_string(field[::-1] if reverse else field, m, k)
        data = minimal_bytes(int(s, base))
        for output in (data, data[::-1]):
            outputs.add(output)
            keyword += b"cryptography" in output.lower()
            full += output == target
            strict = sum(32 <= c <= 126 for c in output)
            ascii_only += strict == len(output)
            for label, count in [("ASCII 32..126", strict),
                                 ("plus HT/LF/CR", strict + sum(c in (9, 10, 13) for c in output))]:
                maxima[base, label] = max(maxima.get((base, label), 0), count / len(output))
            attempts += 1
    assert attempts == 648
    print("attempts, distinct byte strings, keyword, full target, all printable", attempts,
          len(outputs), keyword, full, ascii_only)
    for key, ratio in sorted(maxima.items()):
        print("printable maximum", *key, f"{ratio:.4%}")


def archives():
    for family in ("sfield_cipher", "sfield_base9_substitution"):
        manifest = (APPLE / f"{family}_preregistered.json").read_bytes()
        results = json.loads((APPLE / f"{family}_results.json").read_bytes())
        seal = (APPLE / f"{family}_preregistered.sha256").read_text().strip()
        assert digest(manifest) == seal == results["manifest_sha256"]
        specs = json.loads(manifest)
        for key, filename in [("S91", "dbbi"), ("S570", "faed")]:
            assert specs["source"]["fields"][key]["sha256"] == digest((RESULTS / f"{filename}.txt").read_bytes())
        if family == "sfield_cipher":
            for spec, label in [("coordinate_family", "coordinate"), ("base9_pair_control", "base9-pairs")]:
                assert len(specs[spec]["specs"]) * 2 == results["evaluated"][label]
        print("archived report", family, seal, results.get("evaluated", results.get("representations_evaluated")),
              "accepted", results["accepted_count"])


def square_sums(head, field):
    # All shared assignments of named symbols to three ordered rows; columns cancel.
    exact, totals = [], Counter()
    head_counts, field_counts = Counter(head), Counter(field)
    for top in combinations(ABC, 3):
        others = [c for c in ABC if c not in top]
        for middle in combinations(others, 3):
            rows = ["".join(top), "".join(middle), "".join(c for c in others if c not in middle)]
            sums = tuple(sum(i * counts[c] for i, row in enumerate(rows, 1) for c in row)
                         for counts in (head_counts, field_counts))
            if sums == (169, 1225):
                exact.append(rows)
            totals[tuple(isqrt(n)**2 == n for n in sums)] += 1
    assert sum(totals.values()) == 1680
    print("shared row assignments: (DBBI square, FAED square)", sorted(totals.items()),
          "exact target", exact)


def expansion_preimages(source, allowed=None):
    """Coefficient k counts same-length parses of the exact expansion with k g's."""
    expanded = "".join(EXPANSION[c] for c in source)
    ends = [[(i + len(word), letter) for letter, word in EXPANSION.items()
             if expanded.startswith(word, i)] for i in range(len(expanded))] + [[]]
    # One layer per source symbol. A transition labeled g shifts the histogram by one.
    states = {0: np.array([1], dtype=object)}
    for used in range(1, len(source) + 1):
        following = {}
        remaining = len(source) - used
        alphabet = ABC if allowed is None else allowed.get(used-1, ABC)
        for i, histogram in states.items():
            for j, letter in ends[i]:
                if letter in alphabet and remaining <= len(expanded) - j <= 3 * remaining:
                    is_g = int(letter == "g")
                    if j not in following:
                        following[j] = np.zeros(used+1, dtype=object)
                    following[j][is_g:is_g+used] += histogram
        states = following
    return states[len(expanded)]


def report_expansion(name, source, allowed=None):
    histogram = expansion_preimages(source, allowed)
    observed = source.count("g")
    total = sum(histogram)
    support = np.flatnonzero(histogram)
    mean = sum(k * n for k, n in enumerate(histogram)) / total
    print(name, "same-length source strings", total, "g range", support[0], support[-1],
          "mean", mean, "P(g>=observed)", sum(histogram[observed:]) / total,
          "P(g<=observed)", sum(histogram[:observed+1]) / total)
    return total


def shortest_segmentation(source):
    """Shortest possible parse of the published expanded string, allowing any token boundaries."""
    expanded = "".join(EXPANSION[c] for c in source)
    distance = [0] + [len(expanded)+1] * len(expanded)
    for i in range(len(expanded)):
        for word in EXPANSION.values():
            if expanded.startswith(word, i):
                j = i + len(word)
                distance[j] = min(distance[j], distance[i]+1)
    return distance[-1]


def header_constraints(order):
    square = order + "klmnopqrstuvwxyz"
    allowed = {}
    for k in range(4):
        prefix = "btcseed"[2*k:2*k+2]
        # The corner letter fixes the two rows. A following payload letter fixes both columns.
        rows = divmod(square.index(prefix[0]), 5)
        cols = divmod(square.index(prefix[1]), 5) if len(prefix) == 2 else (None, None)
        for i, row, col in zip((k, 285+k), rows, cols):
            allowed[i] = "".join(c for c in order if square.index(c)//5 == row
                                 and (col is None or square.index(c)%5 == col))
    return allowed


def bifid(head, field):
    square = "".join(dict.fromkeys(head + "abcdefghiklmnopqrstuvwxyz"))
    coords = [divmod(square.index(c), 5) for c in field]
    flat = [v for pair in coords for v in pair]
    output = "".join(square[r * 5 + c] for r, c in zip(flat[:len(field)], flat[len(field):])).upper()
    assert output.encode() == (RESULTS / "bifid_full.txt").read_bytes().strip()
    print("Bifid", square, output[:8], digest(output.encode()))
    return square[:9]


def coordinate_models(field, order):
    # The H-only fifth column of the historical 5x5 carries no row contrast.
    models = [("alphabetical 3x3", ["abc", "def", "ghi"]),
              ("DBBI-order 3x3", [order[:3], order[3:6], order[6:]]),
              ("historical square, shared columns", [order[:4], order[5:9]])]
    for label, rows in models:
        r, c = next((r, row.index("g")) for r, row in enumerate(rows) if "g" in row)
        for segment, seq in [("full", field), ("first half", field[:285]), ("second half", field[285:])]:
            table = np.array([[seq.count(letter) for letter in row] for row in rows])
            chi, p, df, fitted = chi2_contingency(table, correction=False)
            # Collapse to g vs its row/column peers. Product margins imply ad=bc.
            g = table[r, c]
            peers_row, peers_col = table[r].sum() - g, table[:, c].sum() - g
            outside = table.sum() - g - peers_row - peers_col
            predicted = peers_row * peers_col / outside
            print(label, segment, table.tolist(), f"chi2({df})={chi:.3f} p={p:.5f}",
                  f"g={g} fitted={fitted[r,c]:.2f} predicted-from-other-cells={predicted:.2f}")
    n = sum(field.count(c) for c in "ghi")
    tail = binom.sf(field.count("g") - 1, n, 1/3)
    print("within ghi, g count/total", field.count("g"), n, "exchangeable one-cell upper tail",
          tail, "three-cell Bonferroni bound", 3*tail)
    print("historical column I/G counts (i,g) in first 285, next 253, last 32",
          [(s.count("i"), s.count("g")) for s in (field[:285], field[285:-32], field[-32:])])
    print("last 32 Bifid records, input halves (e,g)",
          [(s.count("e"), s.count("g")) for s in (field[253:285], field[538:570])])
    runs = [len(m[0]) for m in re.finditer("g+", field)]
    print("g run lengths and multiplicities", sorted(Counter(runs).items()),
          "minimum g after one copy per run", len(runs),
          "maximum disjoint doubled g tokens", sum(n//2 for n in runs))


def prime_check(field):
    counts = np.array([field.count(c) for c in ABC])
    prime = [i for i in range(2, len(field)+1) if all(i % k for k in range(2, isqrt(i)+1))]
    chosen = "".join(field[i-1] for i in prime)
    observed = np.array([chosen.count(c) for c in ABC])
    mean = len(prime) * counts / len(field)
    def statistic(rows):
        return ((rows - mean)**2 / mean).sum(axis=-1)
    rng = np.random.default_rng(54)
    draws = rng.multivariate_hypergeometric(counts, len(prime), size=100_000)
    exceed = int(np.sum(statistic(draws) >= statistic(observed) - 1e-12))
    print("one-based prime sites", len(prime), observed.tolist(), "expected g", round(mean[6], 2),
          "g upper tail", hypergeom.sf(observed[6] - 1, len(field), counts[6], len(prime)),
          "Pearson", statistic(observed), "exceedances/100000", exceed)


if __name__ == "__main__":
    head, field = extract()
    affine_audit(head, field, claimed_steps(field))
    archives()
    order = bifid(head, field)
    square_sums(head, field)
    # Independent exhaustive enumeration verifies the small known-length cases, including g ambiguity.
    for witness in ("db", "gb", "gdb"):
        expanded = "".join(EXPANSION[c] for c in witness)
        brute = Counter(word.count("g") for word in product(ABC, repeat=len(witness))
                        if "".join(EXPANSION[c] for c in word) == expanded)
        assert expansion_preimages(witness).tolist() == [brute[k] for k in range(len(witness)+1)]
    report_expansion("DBBI", head)
    total = report_expansion("FAED", field)
    print("minimum source lengths for exact expansions", shortest_segmentation(head), shortest_segmentation(field))
    allowed = header_constraints(order)
    assert all(field[i] in letters for i, letters in allowed.items())
    with_header = report_expansion("FAED with BTCSEED", field, allowed)
    print("header constraints", sorted(allowed.items()), "fraction with header", with_header / total)
    coordinate_models(field, order)
    prime_check(field)
