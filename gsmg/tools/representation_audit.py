"""Reproduce the representation audit from archived HTML and PNGs. Requires numpy, Pillow."""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product, batched
from pathlib import Path
import base64
import math
import random
import re

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "data/testnetbtc/reference/artifacts"
RESULTS = ROOT / "data/testnetbtc/reproduction/results"
AI = "ABCDEFGHI"
FILL = "KLMNOPQRSTUVWXYZ"
TARGET = "BTCSEED"
PRIME = {n for n in range(2, 100) if all(n % d for d in range(2, math.isqrt(n) + 1))}
REG = (ROOT / "analysis/prereg-btcseed-audit-2026-12-02.md").read_text()
TERMS = set(re.search(r"^  BTC XBT.*?REWARD", REG, re.S | re.M)[0].split())
WORDS = {
    w
    for line in Path("/usr/share/dict/words").read_text().splitlines()
    if (w := line.strip().upper()).isascii() and w.isalpha()
}
ORDER = lambda s: "".join(dict.fromkeys(s))
digest = lambda s: sha256(s.encode()).hexdigest()


def sources():
    pages = sorted((ARCH / "pages").glob("salphaseion_page*.html"))
    pages.append(ROOT / "data/gsmg.io/salphaseion-page.html")
    texts = [
        re.findall(r"<textarea\b[^>]*>(.*?)</textarea>", p.read_text(), re.I | re.S)
        for p in pages
    ]
    compact = lambda s: "".join(s.split())
    soup, cosmic = map(compact, texts[0])
    assert all(list(map(compact, pair)) == [soup, cosmic] for pair in texts)
    h, label, m = soup[:91], soup[91:195], soup[195:765]
    binary = label.translate(str.maketrans("ab", "01"))
    assert int(binary, 2).to_bytes(13, "big") == b"matrixsumlist" and soup[765] == "z"
    assert all(
        s == (RESULTS / f).read_text().strip()
        for s, f in [(h, "dbbi.txt"), (m, "faed.txt")]
    )
    poster = ROOT / "data/repo-full/puzzle.png"
    assert poster.read_bytes() == (ARCH / "images/puzzle.png").read_bytes()
    with Image.open(poster) as im:
        rgb = im.convert("RGB")
    colors = {}
    for r, c in product(range(14), repeat=2):
        tile = rgb.crop((75 * c, 75 * r, min(rgb.width, 75 * c + 75), 75 * r + 75))
        colors[r, c] = max(tile.getcolors(tile.width * tile.height))[1]
    walked = []
    r, c, dr, dc = 0, 0, 1, 0
    for _ in range(196):
        walked.append(colors.pop((r, c)))
        if (r + dr, c + dc) not in colors:
            dr, dc = -dc, dr
        r, c = r + dr, c + dc
    blue, yellow, fe = (63, 72, 204), (255, 242, 0), (254, 254, 254)
    bits = "".join(str(int(c in (blue, (0, 0, 0)))) for c in walked)
    assert int(bits[:192], 2).to_bytes(24, "big") == b"gsmg.io/theseedisplanted"
    specials = [c for c in walked if c in (blue, yellow, fe)]
    marks = ["BE" if c == yellow else "B" for c in specials]
    assert len(marks) == 25 and walked.index(fe) == 163
    regular = [c for c in walked if c in (blue, yellow)]
    assert [i for i, c in enumerate(walked) if c in (blue, yellow)] == list(
        range(7, 192, 8)
    )
    by_byte = [
        "BE" if (c == yellow) ^ (i == walked.index(fe) // 8) else "B"
        for i, c in enumerate(regular)
    ]
    assert by_byte[:23] == marks[:22] + ["B"] and marks[22] == "BE"
    print(
        "sha256 soup, HEAD, MID, poster:",
        digest(soup),
        digest(h),
        digest(m),
        sha256(poster.read_bytes()).hexdigest(),
    )
    assert compact((ARCH / "pages/salphaseion_soup.txt").read_text()) == soup
    return h.upper(), m.upper(), marks, base64.b64decode(cosmic)[16:586]


def pair(q, a, b):
    i, j = q.index(a), q.index(b)
    return q[5 * (i // 5) + j // 5] + q[5 * (i % 5) + j % 5]


def block(s, order, p, forward=False):
    q = order + FILL
    out = []
    for start in range(0, len(s), p):
        v = [divmod(q.index(c), 5) for c in s[start : start + p]]
        if forward:
            digits = (*map(lambda xy: xy[0], v), *map(lambda xy: xy[1], v))
            cells = zip(digits[::2], digits[1::2])
        else:
            digits = [coordinate for point in v for coordinate in point]
            cells = zip(digits[: len(v)], digits[len(v) :])
        out.extend(q[5 * r + c] for r, c in cells)
    return "".join(out)


def segment(s, lex):
    reachable = {0}
    for i in range(len(s)):
        if i in reachable:
            reachable.update(
                j for j in range(i + 3, min(i + 12, len(s)) + 1) if s[i:j] in lex
            )
    return max(reachable)


def exhaustive(h, m):
    lex = TERMS | {w for w in WORDS if 3 <= len(w) <= 12}
    near = {t for t in TERMS if len(t) >= 4}
    every4 = re.compile(b"|".join(t.encode() for t in sorted(near)))
    every7 = re.compile(b"|".join(t.encode() for t in sorted(near) if len(t) >= 7))
    mid = np.array([AI.index(c) for c in m])
    wins = []
    counts = Counter()
    for chunk in batched(permutations(range(9)), 1000):
        perms = np.array(chunk, dtype=np.uint8)
        inv = perms.argsort(axis=1).astype(np.uint8)
        idx = inv[:, mid]
        a, b = np.hsplit(idx, 2)
        sq = np.column_stack(
            (
                perms + 65,
                np.broadcast_to(np.arange(75, 91, dtype=np.uint8), (len(perms), 16)),
            )
        )
        text = np.empty((len(perms), 570), dtype=np.uint8)
        text[:, ::2] = np.take_along_axis(sq, 5 * (a // 5) + b // 5, axis=1)
        text[:, 1::2] = np.take_along_axis(sq, 5 * (a % 5) + b % 5, axis=1)
        for perm, row in zip(perms, text):
            raw = row.tobytes()
            prefix = raw[:24].decode()
            s1 = segment(prefix, lex)
            counts["S1>=7"] += s1 >= 7
            counts["S1>7"] += s1 > 7
            counts["S2>=4"] += bool(every4.search(raw))
            counts["S2>=7"] += bool(every7.search(raw))
            if segment(prefix, TERMS) >= 7:
                assert prefix.startswith(TARGET)
                wins.append("".join(AI[i] for i in perm))
            else:
                assert not prefix.startswith(TARGET)
    hist = ORDER(h)
    observed = block(m, hist, 570)
    assert observed == (RESULTS / "bifid_full.txt").read_text().strip()
    print(
        "Historical output hash, S1, S2:",
        digest(observed),
        segment(observed[:24], lex),
        max(len(t) for t in near if t in observed),
    )
    print("A1", counts, "winners", wins)
    return wins


def square_audit(h, m, wins):
    domain = list(product(AI, repeat=2))
    tables = {w: [pair(w + FILL, a, b) for a, b in domain] for w in wins}

    def canonical(strings):
        ids = {}
        return tuple(ids.setdefault(x, len(ids)) for x in strings)

    for k in (0, 1):
        groups = defaultdict(list)
        for w, t in tables.items():
            groups[canonical(x[k] for x in t)].append(w)
        print("universal equality-pattern classes", k, list(groups.values()))
    q = ORDER(h)
    x = tables[q]
    actual = {w: block(m, w, 570) for w in wins}
    for w, t in tables.items():
        out = actual[w]
        assert out == "".join(pair(w + FILL, a, b) for a, b in zip(m[:285], m[285:]))
        assert len(set(t)) == 81 and all(
            (w + FILL)[5 * ((w + FILL).index(e) // 5) + (w + FILL).index(o) // 5] == a
            and (w + FILL)[5 * ((w + FILL).index(e) % 5) + (w + FILL).index(o) % 5] == b
            for (a, b), (e, o) in zip(domain, t)
        )
        odds = out[1::2]
        reduced = odds.replace("I", "").replace("O", "")
        print(
            "historical keyword partition count",
            w,
            sum(c not in q[:8] for c in reduced),
            "detached classes",
            "".join(e for e, o in zip(out[::2], odds) if o in "IO"),
        )
        print(
            "square",
            w,
            "even/odd differences vs historical",
            *(sum(a != b for a, b in zip(out[i::2], actual[q][i::2])) for i in (0, 1)),
            "I/O/size/distinct/Z positions",
            odds.count("I"),
            odds.count("O"),
            len(odds.replace("I", "").replace("O", "")),
            len(set(odds) - {"I", "O"}),
            [i for i, c in enumerate(out) if c == "Z"],
        )
    for u, v in combinations(wins, 2):
        a, b = tables[u], tables[v]
        odd_map = set((s[1], t[1]) for s, t in zip(a, b))
        if len(odd_map) == 25:
            print(
                "odd universal pair", u, v, sorted((s, t) for s, t in odd_map if s != t)
            )
    alt = tables["ECGAHBDIF"]
    for (a, b), historical, other in zip(domain, x, alt):
        assert (historical[0] != other[0]) == ("H" in (a, b))
        if historical[1] in "IO":
            assert historical == other
    assert all(ORDER(h[:i] + AI) == q for i in range(13, 92))
    assert all(ORDER(h[:i] + AI) != q for i in range(13))
    for k in (0, 1):
        groups = defaultdict(list)
        for w, t in tables.items():
            groups["".join(x[k] for x in t)].append(w)
        print("universal literal classes", k, list(groups.values()))
    for u, v in combinations(wins, 2):
        for k in (0, 1):
            same = canonical(s[k] for s in tables[u]) == canonical(
                s[k] for s in tables[v]
            )
            assert same == (canonical(actual[u][k::2]) == canonical(actual[v][k::2]))
    print("distinct input pairs observed", len(set(zip(m[:285], m[285:]))))
    print(
        "historical sample obs",
        [(name, val) for name, val in Counter(actual[q][::2]).items()],
    )
    entropy = lambda c: -sum(n / 81 * math.log2(n / 81) for n in c.values())
    he, ho = [entropy(Counter(s[k] for s in x)) for k in (0, 1)]
    print(
        "entropy",
        he,
        ho,
        he + ho - math.log2(81),
        math.log2(81) - he,
        570 * math.log2(9),
        sum(s[1] in FILL for s in x) / 81,
    )
    sizes = Counter(s[0] for s in x)
    print(
        "header completions, remaining bits",
        sizes["D"],
        math.log2(sizes["D"]) + 281 * math.log2(81),
    )


def grammar(h, marks):
    cursor = 0
    free = []
    for cell in range(1, 84):
        if cell in PRIME:
            token = marks[sum(p < cell for p in PRIME)]
            assert h.startswith(token, cursor)
            cursor += len(token)
        else:
            free.append(cursor)
            cursor += 1
    assert cursor == 91 and len(free) == 60

    def parse(i, cell, tokens):
        if i == len(h):
            return [(cell - 1, tokens)]
        if cell not in PRIME:
            return parse(i + 1, cell + 1, tokens)
        return [
            v
            for mark in ("B", "BE")
            if h.startswith(mark, i)
            for v in parse(i + len(mark), cell + 1, tokens + (mark,))
        ]

    print(
        "grammar parses", parse(0, 1, ()), "free letters", Counter(h[i] for i in free)
    )
    return free


def order_law(h, free, wins, include_unrestricted=True):
    # Enumerate ordinary draws up to the first mandatory E. Thereafter both marker
    # letters have appeared, and unseen ordinary letters arrive in size-biased order.
    ordinary = Counter(h[i] for i in free)
    prefixes = Counter()

    def front(pos, order, remaining, prob):
        if pos == 12:
            prefixes[order] += prob
        elif pos not in free:
            front(pos + 1, ORDER(order + h[pos]), remaining, prob)
        else:
            n = sum(remaining.values())
            for c, count in remaining.items():
                if count:
                    remaining[c] -= 1
                    front(pos + 1, ORDER(order + c), remaining, prob * count / n)
                    remaining[c] += 1

    assert h[10:12] == "BE" and sum(i < 12 for i in free) == 6
    front(0, "", ordinary.copy(), 1.0)

    def law(prefixes, freq):
        probs = Counter()

        def finish(order, missing, prob):
            if not missing:
                probs[order] += prob
                return
            total = sum(freq[c] for c in missing)
            for i, c in enumerate(missing):
                finish(
                    order + c, missing[:i] + missing[i + 1 :], prob * freq[c] / total
                )

        for prefix, p in prefixes.items():
            finish(prefix, "".join(c for c in AI if c not in prefix), p)
        assert abs(sum(probs.values()) - 1) < 1e-10
        return probs

    models = [(f"fixed grammar, {len(free)} ordinary + histogram", prefixes, ordinary)]
    if include_unrestricted:
        models.insert(0, ("fixed histogram", {"": 1}, Counter(h)))
    for title, prefixes, freq in models:
        probs = law(prefixes, freq)
        n = math.factorial(sum(freq.values())) // math.prod(
            map(math.factorial, freq.values())
        )
        H = -sum(p * math.log2(p) for p in probs.values())
        mass = probs[ORDER(h)]
        print(
            title,
            "support,input bits,H(order),H(input|order),observed remaining bits,",
            "P(hist order),P(any winner)",
            len(probs),
            math.log2(n),
            H,
            math.log2(n) - H,
            math.log2(n) + math.log2(mass),
            mass,
            sum(probs[w] for w in wins),
        )
        print("winner masses", [(w, probs[w]) for w in wins])
    total = sum((-1) ** k * math.comb(9, k) * (9 - k) ** 91 for k in range(10))
    print(
        "all surjections",
        math.log2(total),
        "fiber",
        math.log2(total // math.factorial(9)),
    )
    print("first indices", [(c, h.index(c) + 1) for c in ORDER(h)])


def controls(h, free):
    primes = np.array(sorted(p - 1 for p in PRIME if p <= 91))
    v = np.array([AI.index(c) + 1 for c in h], dtype=np.int16)
    rng = np.random.default_rng(430091)
    N = 200000
    hits = Counter()
    for _ in range(N // 1000):
        a = np.tile(v, (1000, 1))
        a[:, free] = rng.permuted(a[:, free], axis=1)
        tail = a[:, 17:]
        eq = (tail[:, :-1] == 2) & (tail[:, 1:] == 5)
        hits["tail be >=9"] += int((eq.sum(axis=1) >= 9).sum())
        hits["tail 37 odd"] += int(((tail % 2).sum(axis=1) == 37).sum())
        hits["tail sum prime"] += sum(
            int((tail.sum(axis=1) == p).sum())
            for p in range(200, 460)
            if all(p % d for d in range(2, math.isqrt(p) + 1))
        )
        hits["tail adjacent equal >=13"] += int(
            ((tail[:, 1:] == tail[:, :-1]).sum(axis=1) >= 13).sum()
        )
        for s in (a + 64).astype("u1").view("S91").ravel():
            raw = bytes(s)
            gaps = [len(z) for z in raw.split(b"BE")[1:-1] if z]
            tailg = [len(z) for z in raw[17:].split(b"BE") if z]
            hits["eight full interior primes"] += len(gaps) >= 8 and all(
                g in PRIME for g in gaps
            )
            hits["seven tail primes"] += len(tailg) >= 7 and all(
                g in PRIME for g in tailg
            )
            hits["exact seven lengths"] += tailg == [2, 5, 17, 13, 5, 11, 3]
    print("grammar shuffle N, counts", N, hits)

    # ROUND-41's T1..T7 on coherent full-HEAD draws, including T6.
    def stats(x):
        rows = len(x)
        lags = [x[:, i:] == x[:, :-i] for i in range(1, 91)]
        ac = np.max([z.mean(axis=1) for z in lags[:45]], axis=0)
        cols = []
        for w in range(2, 41):
            val = np.zeros(rows)
            widths = len(v) // w + (np.arange(w) < 91 % w)
            for lag in range(w, 91, w):
                b = lags[lag - 1]
                lengths = widths[np.arange(b.shape[1]) % w]
                val += np.sum(b * (2 / (w * lengths * (lengths - 1))), axis=1)
            cols.append(val)
        smooth = np.abs(np.diff(x, axis=1)).sum(axis=1)
        tr = np.sort(81 * x[:, :-2] + 9 * x[:, 1:-1] + x[:, 2:], axis=1)
        repeat = (np.diff(tr) == 0).sum(axis=1)
        # For a one-sided test of observed longest repeat = 4, existence suffices.
        grams = np.sort(
            729 * x[:, :-3] + 81 * x[:, 1:-2] + 9 * x[:, 2:-1] + x[:, 3:], axis=1
        )
        has4 = (np.diff(grams) == 0).any(axis=1)
        freq = np.bincount(v, minlength=10)[1:] * len(primes) / 91
        cnt = np.column_stack([(x[:, primes] == i).sum(axis=1) for i in range(1, 10)])
        chi = ((cnt - freq) ** 2 / freq).sum(axis=1)
        pos = np.nonzero(x == 2)[1].reshape(rows, -1)
        return np.array(
            [
                ac,
                np.max(cols, axis=0),
                smooth,
                repeat,
                has4,
                chi,
                np.var(np.diff(pos), axis=1),
            ]
        )

    obs = stats(v[None, :])
    assert (
        max(
            n
            for n in range(1, 91)
            if len({h[i : i + n] for i in range(92 - n)}) < 92 - n
        )
        == 4
    )
    ge = np.zeros(7)
    le = np.zeros(7)
    for _ in range(80):
        a = np.tile(v, (250, 1))
        a[:, free] = rng.permuted(a[:, free], axis=1)
        st = stats(a)
        ge += (st >= obs - 1e-12).sum(axis=1)
        le += (st <= obs + 1e-12).sum(axis=1)
    pv = (ge + 1) / 20001
    for ix in [2, 6]:
        pv[ix] = min(1, 2 * (min(ge[ix], le[ix]) + 1) / 20001)
    print("T1..T7, observed (T5 encoded as >=4), matched p", obs.ravel(), pv)


def solved_phase():
    raw = (ARCH / "plaintexts/phase32_plaintext.bin").read_bytes()
    assert (
        sha256(raw).hexdigest()
        == "b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34"
    )
    cipher = raw[447:1986].decode("latin1").encode("cp273")
    speech = "".join(
        chr(97 + (b"thematrixhasyou"[i % 15] - c) % 26) for i, c in enumerate(cipher)
    )
    digits = max(re.findall(rb"[0-9]{100,}", raw), key=len).decode()
    top = dict(zip("02356789", "FUBCDORA"))
    # The checkerboard uses slash as a literal in row 1 and period in row 4.
    alphabet = "FUBCDORA/LETHINGKYMVPSZJQWX."
    lower = {"1": alphabet[8:18], "4": alphabet[18:]}
    it = iter(digits)
    vic = "".join(lower[d][int(next(it))] if d in lower else top[d] for d in it)
    assert len(vic) == 91 and len(digits) == 149
    return speech, vic


def search_controls(h, m, cosmic):
    # Precompute which source coordinate supplies each of the first 24 output
    # letters in both directions. Cross-check against a full block implementation.
    rules = [
        ORDER(h),
        ORDER(h)[::-1],
        AI,
        "".join(sorted(AI, key=lambda c: (-h.count(c), c))),
    ]
    lex = TERMS | {w for w in WORDS if 3 <= len(w) <= 12}

    def recipes(orders):
        for order, p, fwd in product(
            orders, [2, 3, 5, 7, 13, 19, 91, 570], [False, True]
        ):
            rows = []
            cols = []
            for start in range(0, 24, p):
                n = min(p, 570 - start)
                idx = list(range(2 * start, 2 * (start + n)))
                if fwd:
                    d = idx[::2] + idx[1::2]
                    r, c = d[::2], d[1::2]
                else:
                    r, c = idx[:n], idx[n:]
                rows.extend(r)
                cols.extend(c)
            yield order, p, fwd, np.array(rows[:24]), np.array(cols[:24])

    def prefixes(s, orders):
        coords = {}
        for order, p, fwd, r, c in recipes(orders):
            if order not in coords:
                loc = np.array([order.index(x) for x in s])
                coords[order] = np.stack((loc // 5, loc % 5), axis=-1).ravel()
            digits = coords[order]
            q = order + FILL
            yield order, p, fwd, "".join(q[j] for j in 5 * digits[r] + digits[c])

    scores = []
    for o, p, f, s in prefixes(m, rules):
        assert s == block(m, o, p, f)[:24]
        scores.append((segment(s, TERMS), segment(s, lex), o, p, f))
    print(
        "B actual hits",
        [(a, o, p, f) for a, _, o, p, f in scores if a >= 7],
        "max generic",
        max(v for _, v, *_ in scores),
    )
    rng = random.Random(20261202)
    s = list(m)
    fixed = Counter()
    family = Counter()
    for _ in range(2000):
        rng.shuffle(s)
        prefix = "".join(
            pair(rules[0] + FILL, a, b) for a, b in zip(s[:12], s[285:297])
        )
        fixed[segment(prefix, TERMS)] += 1
    for _ in range(300):
        rng.shuffle(s)
        family[max(segment(x, TERMS) for *_, x in prefixes(s, rules))] += 1
    print("A2/B independent implementation, archived supplementary RNG", fixed, family)
    # The primary script advances the same PRNG by selecting its A1 subsample.
    primary = random.Random(20261202)
    primary.sample(range(362880), 50000)
    s = list(m)
    a2gen = 0
    for _ in range(2000):
        primary.shuffle(s)
        pref = "".join(pair(rules[0] + FILL, a, b) for a, b in zip(s[:12], s[285:297]))
        a2gen += segment(pref, lex) >= 7
    gen = Counter()
    for _ in range(300):
        primary.shuffle(s)
        gen[max(segment(x, lex) for *_, x in prefixes(s, rules))] += 1
    print(
        "primary generic A2 >=7, B >=7, B >= true 16",
        a2gen,
        sum(n for k, n in gen.items() if k >= 7),
        sum(n for k, n in gen.items() if k >= 16),
    )
    speech, _ = solved_phase()
    assert speech == (RESULTS / "phase32_speech.txt").read_text().strip()
    assert (
        digest(speech)
        == "90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281"
    )
    term_starts = {w[:2] for w in TERMS}
    for title, s in [
        ("speech", "".join(AI[(ord(c) - 65) % 9] for c in speech.upper()[:570])),
        ("cosmic", "".join(AI[b % 9] for b in cosmic)),
    ]:
        more = rules + [ORDER(s), "".join(sorted(AI, key=lambda c: (-s.count(c), c)))]
        scores = [segment(x, TERMS) for *_, x in prefixes(s, more)]
        samples = []
        for _ in range(1000):
            q = "".join(rng.sample(AI, 9)) + FILL
            x = "".join(pair(q, a, b) for a, b in zip(s[:12], s[285:297]))
            samples.append(segment(x, TERMS))
        print("F2 crypto-only fresh square seed", title, max(scores), max(samples))
        full = Counter()
        for perm in permutations(AI):
            q = "".join(perm) + FILL
            first = pair(q, s[0], s[285])
            # All crypto segmentations must begin with a registered term.
            if first not in term_starts:
                full[0] += 1
                continue
            x = first + "".join(pair(q, a, b) for a, b in zip(s[1:12], s[286:297]))
            full[segment(x, TERMS)] += 1
        print("F2 exhaustive full-period crypto-only", title, full)


def feasible(w):
    ev = ORDER(w[::2])
    if "J" in w or set(ev) - set(AI) or len(ev) > 4:
        return False
    odd = ORDER(c for c in w if c in AI and c not in ev)
    for ep in permutations((0, 1, 5, 6), len(ev)):
        for op in permutations([i for i in range(9) if i not in ep], len(odd)):
            loc = dict(zip(ev + odd, ep + op))
            loc.update({c: 9 + FILL.index(c) for c in set(w) - set(AI)})
            if all(
                5 * (loc[e] // 5) + loc[o] // 5 < 9
                and 5 * (loc[e] % 5) + loc[o] % 5 < 9
                for e, o in zip(w[::2], w[1::2])
            ):
                return True
    return False


def header_space(h, m):
    for n in range(5, 9):
        ws = [w for w in WORDS if len(w) == n]
        print("dictionary feasible", n, sum(map(feasible, ws)), len(ws))
    print(
        "terms",
        len(TERMS),
        "long",
        sum(len(t) >= 4 for t in TERMS),
        "feasible",
        sorted(t for t in TERMS if feasible(t)),
    )
    compounds = {
        (a, b)
        for a, b in product(TERMS, repeat=2)
        if len(a + b) >= 7 and feasible(a + b)
    }
    print("feasible two-term >=7", len(compounds), Counter(a for a, b in compounds))
    # Count exact local signatures over all compatible squares and all legal
    # input choices for the last, row-only header letter.
    for header in ["BTCSEED", "DECODED", "CABBAGE"]:
        signatures = Counter()
        nfit = 0
        for perm in permutations(AI):
            q = "".join(perm) + FILL
            if not set(header[::2]) <= {q[0], q[1], q[5], q[6]}:
                continue
            e = [q.index(c) for c in header[::2]]
            o = [q.index(c) for c in header[1::2]]
            pos = [(5 * (i // 5) + j // 5, 5 * (i % 5) + j % 5) for i, j in zip(e, o)]
            if any(max(ab) >= 9 for ab in pos):
                continue
            nfit += 1
            base = "".join(q[i] + q[j] for i, j in pos)
            x, y = divmod(e[-1], 5)
            for a, b in product(
                q[5 * x : min(9, 5 * x + 5)], q[5 * y : min(9, 5 * y + 5)]
            ):
                signatures[base + a + b] += 1
        hist = Counter(signatures.values())
        print(
            "compatible squares and multiplicity per distinct signature",
            header,
            nfit,
            sorted(hist.items()),
        )
        if header == TARGET:
            sig = "".join(a + b for a, b in zip(m[:4], m[285:289]))
            print("actual signature", sig, signatures[sig])


def conditional_mid(h, m):
    # Impose three exact pairs, then accept the required rows of the fourth pair.
    q = ORDER(h) + FILL
    fixed = [0, 1, 2, 285, 286, 287]
    free = [i for i in range(570) if i not in fixed]
    v = np.array([q.index(c) for c in m], dtype="u1")
    rng = np.random.default_rng(430570)
    N = 100000
    used = 0
    hits = Counter()
    while used < N:
        a = np.tile(v, (1000, 1))
        a[:, free] = rng.permuted(a[:, free], axis=1)
        a = a[(a[:, 3] // 5 == v[3] // 5) & (a[:, 288] // 5 == v[288] // 5)][: N - used]
        used += len(a)
        o = 5 * (a[:, :285] % 5) + a[:, 285:] % 5
        ic = (o == q.index("I")).sum(axis=1)
        oc = (o == q.index("O")).sum(axis=1)
        zc = (o == q.index("Z")).sum(axis=1)
        hits["29 total"] += int((ic + oc == 29).sum())
        hits["I13 O16"] += int(((ic == 13) & (oc == 16)).sum())
        hits["Z exactly once"] += int((zc == 1).sum())
    counts = Counter(m)
    prob = 1.0
    rem = 570
    for i in fixed:
        prob *= counts[m[i]] / rem
        counts[m[i]] -= 1
        rem -= 1
    top = sum(counts[c] for c in q[:5])
    print(
        "fixed square literal prefix exact multiset P",
        prob * top * (top - 1) / (rem * (rem - 1)),
    )
    print("MID shuffles given grammar of header, N, counts", N, hits)


def legacy_controls(h, free, marks):
    v = np.array([AI.index(c) + 1 for c in h], dtype="i2")
    counts = Counter(h[i] for i in free)
    starts = list(combinations(range(1, 10), 2))
    starts = [ab for ab in starts if sum(h.count(AI[i - 1]) for i in ab) >= 27]

    # The final character must complete its token, including when it is a lead.
    def token_shape(s, a, b):
        seen = set()
        i = 0
        nt = 0
        while i < len(s):
            w = 2 if s[i] in (a, b) else 1
            if i + w > len(s):
                return False
            seen.add(s[i : i + w])
            nt += 1
            i += w
        return nt == 64 and len(seen) == 16

    def deletion(s):
        for c in b"ACDEFGHI":
            t = s.replace(bytes([c]), b"")[:23]
            if len(t) == 23 and all(
                (v == 66) == (i in PRIME) for i, v in enumerate(t, 1)
            ):
                return True
        return False

    def shapes(s):
        return [
            (AI[a - 1], AI[b - 1]) for a, b in starts if token_shape(s, 64 + a, 64 + b)
        ]

    assert shapes(h.encode()) == [("B", "G")] and deletion(h.encode())
    vals = []
    ordinary = []
    cursor = 0
    for cell in range(1, 85):
        if cell in PRIME:
            mark = marks[sum(p < cell for p in PRIME)] if cell < 83 else "B"
            vals.append(cell if mark == "BE" else -cell)
            cursor += len(mark)
        else:
            ordinary.append((cell - 1, cursor))
            vals.append(int(v[cursor]))
            cursor += 1
    assert cursor == 91
    signed = np.array(vals)
    msg = "".join(chr(65 + n % 26) for n in signed.reshape(7, 12).sum(axis=0))
    assert msg == "HILLFEXMGSGQ"
    _, plain = solved_phase()
    # Existing public difference, used only to score the documented word.
    vic = np.array([ord(c) - 65 for c in plain])
    shift = (v - 1 - vic) % 26
    target = np.array([ord(c) - 65 for c in "YOUWON"])
    assert np.array_equal(shift[21:27], target)
    p = 1.0
    rem = len(free)
    for i in range(21, 27):
        if i in free:
            p *= counts[h[i]] / rem
            counts[h[i]] -= 1
            rem -= 1
    print("YOUWON fixed offset exact", p)
    rng = np.random.default_rng(430064)
    hits = Counter()
    N = 20000
    for _ in range(N // 250):
        a = np.tile(v, (250, 1))
        a[:, free] = rng.permuted(a[:, free], axis=1)
        b = np.tile(signed, (250, 1))
        cells, indices = zip(*ordinary)
        b[:, cells] = a[:, indices]
        sums = b.reshape(250, 7, 12).sum(axis=1) % 26
        hits["HILL prefix"] += int((sums[:, :4] == [7, 8, 11, 11]).all(axis=1).sum())
        hits["dictionary four-letter prefix"] += sum(
            "".join(chr(65 + n) for n in z) in WORDS for z in sums[:, :4]
        )
        residual = (a - 1 - vic) % 26
        hits["YOUWON anywhere"] += int(
            np.any(
                np.all(
                    np.lib.stride_tricks.sliding_window_view(residual, 6, axis=1)
                    == target,
                    axis=2,
                ),
                axis=1,
            ).sum()
        )
        for s in (a + 64).astype("u1").view("S91").ravel():
            raw = bytes(s)
            letters = raw.decode()
            hits["entire alphabet by 17"] += len(set(letters[:17])) == 9
            hits["standard square fixed by 13"] += ORDER(letters[:13] + AI) == ORDER(
                letters
            )
            # Counts paths by raw offset at each logical cell, stopping once three complete.
            active = {0: 1}
            complete = 0
            for cell in range(1, 92):
                nxt = Counter()
                for i, n in active.items():
                    if i == 91:
                        complete += n
                    elif cell not in PRIME:
                        nxt[i + 1] += n
                    elif raw[i] == 66:
                        nxt[i + 1] += n
                        if raw[i : i + 2] == b"BE":
                            nxt[i + 2] += n
                active = nxt
                if complete > 2 or not active:
                    break
            complete += active.get(91, 0) if cell == 91 else 0
            assert complete >= 2
            hits["exactly two parses"] += complete == 2
            hits["any deletion >=9"] += deletion(raw)
            hits["any starting pair 64/16"] += bool(shapes(raw))
    print("legacy matched", N, hits)


if __name__ == "__main__":
    h, m, marks, cosmic = sources()
    slots = grammar(h, marks)
    wins = exhaustive(h, m)
    square_audit(h, m, wins)
    order_law(h, slots, wins)
    order_law(h, slots + [90], wins, include_unrestricted=False)
    controls(h, slots)
    search_controls(h, m, cosmic)
    header_space(h, m)
    conditional_mid(h, m)
    legacy_controls(h, slots, marks)
