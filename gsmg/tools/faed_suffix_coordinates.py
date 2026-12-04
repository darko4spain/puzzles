"""Reproduce the fixed E/G terminal-gap test and its two source-model comparisons."""

import re
from collections import Counter, deque
from fractions import Fraction
from hashlib import sha256
from math import comb, prod
from pathlib import Path

import numpy as np


DATA = Path(__file__).resolve().parents[1] / "data"
RESULTS = DATA / "testnetbtc/reproduction/results"
PIN = "0c5d984f90e9baefc09f1d3888e62acbd101f9b0194887e2ae88fc6c9967745e"


def fractionate(text, square):
    coords = [divmod(square.index(c), 5) for c in text]
    return [r for r, _ in coords], [c for _, c in coords]


def reconstruct():
    html = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    box = re.search(r"<textarea[^>]*>(.*?)</textarea>", html, re.S)[1]
    tokens = "".join(box.split())
    prefix = re.match(r"[a-i]+?(?=[ab]{104})", tokens)[0].upper()
    field = tokens[len(prefix) + 104:].split("z", 1)[0].upper()
    square = "".join(dict.fromkeys(prefix + "ABCDEFGHIKLMNOPQRSTUVWXYZ"))
    assert square[:9] == "DBIFHCEGA" and len(field) == 570
    decoded = (RESULTS / "bifid_full.txt").read_text().strip()
    assert sha256(decoded.encode()).hexdigest() == PIN
    rows, cols = fractionate(decoded, square)
    digits = rows + cols
    rebuilt = "".join(square[5*r+c] for r, c in zip(digits[::2], digits[1::2]))
    assert field == rebuilt
    return field, decoded, square


def gap_probability(region, width):
    """Exact probability of at least one E/G-free window of the specified width.

    Fix the B/E and I/G position sets and each set's observed lower-row count.
    Count allocations avoiding the gap. A new lower-row mark can extend only a
    path whose last mark was at most width positions ago. The fictitious first
    mark is at position zero. Other columns cannot carry either missing letter.
    """
    e, g = region.count("E"), region.count("G")
    total = comb(e + region.count("B"), e) * comb(g + region.count("I"), g)
    active = np.zeros((e + 1, g + 1), dtype=object)
    active[0, 0] = 1
    recent = deque([active.copy()])
    for symbol in region:
        ending = np.zeros_like(active)
        if symbol in "BE":
            ending[1:, :] = active[:-1, :]
        elif symbol in "IG":
            ending[:, 1:] = active[:, :-1]
        active += ending
        recent.append(ending)
        if len(recent) > width:
            active -= recent.popleft()
    return Fraction(total - active[e, g], total)


def compare_models(baseline, suffix):
    base = Counter(baseline)
    fold = Counter(baseline.translate(str.maketrans("EG", "BI")))
    allowed = {c: n for c, n in base.items() if c not in "EG"}
    counts = Counter(suffix)
    expected_fold = len(suffix) * (fold["B"] + fold["I"]) / len(baseline)
    expected_restricted = len(suffix) * (allowed["B"] + allowed["I"]) / sum(allowed.values())
    likelihood_ratio = prod(
        ((fold[c] / len(baseline)) / (allowed[c] / sum(allowed.values()))) ** n
        for c, n in counts.items()
    )
    print("baseline length, expected B/I (fold, restrict), likelihood fold/restrict",
          len(baseline), expected_fold, expected_restricted, likelihood_ratio)


def earlier_controls():
    raw = (DATA / "repo-full/phase3-assets/phase3.2.txt").read_bytes()
    field = raw.split(b"\r\n\r\n")[2]
    # CP273 agrees with CP1141 for the characters used in this field.
    letters = field.decode("latin1").encode("cp273")
    assert set(letters) == set(range(0x61, 0x7B))
    key = b"thematrixhasyou"
    speech = "".join(chr((key[i % len(key)] - b) % 26 + 97)
                     for i, b in enumerate(letters))
    assert speech == (RESULTS / "phase32_speech.txt").read_text().strip()
    print("Phase 3.2 high-nibble counts", Counter(v >> 4 for v in letters))
    print("Phase 3.2 high nibbles supported for each low nibble",
          {hex(lo): sorted({v >> 4 for v in letters if v % 16 == lo}) for lo in range(16)})
    html = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    text = "".join(re.search(r"<textarea[^>]*>(.*?)</textarea>", html, re.S)[1].split())
    for field in text.split("z", 3)[1:3]:
        n = int(field.translate(str.maketrans("abcdefghio", "1234567890")))
        print("SalPhaseIon decimal zero control", field.count("o"),
              n.to_bytes((n.bit_length() + 7) // 8, "big").decode())


if __name__ == "__main__":
    field, decoded, square = reconstruct()
    suffix = field[-32:]
    print("Raw uppercase FAED digest", sha256(field.encode()).hexdigest())
    print("Suffix", suffix, Counter(suffix))
    print("Top E/G-free gaps (length, one-based start, inclusive end)",
          sorted([(len(m[0]), m.start()+1, m.end()) for m in re.finditer("[^EG]+", field)],
                 key=lambda item: -item[0])[:5])
    for label, region in [("preceding 65", field[-97:-32]), ("suffix", suffix)]:
        print(label, [(a+b, region.count(a), region.count(b)) for a, b in
                      ("DC", "BE", "IG", "FA")], "H", region.count("H"))
    for order in ["DBIFHCEGA", "ECGAHBDIF"]:
        print(order, {s: divmod(order.index(s), 5) for s in "BEIG"})
    # Each second-half FAED symbol supplies the column of two decoded letters.
    terminal_pairs = list(zip(decoded[-64::2], decoded[-63::2]))
    for targets in ["BI", "CDFA", "H"]:
        pairs = [(a, b) for c, (a, b) in zip(suffix, terminal_pairs) if c in targets]
        print(targets, "odd letters", Counter(a for a, b in pairs))
    # Check every possible one-site reversal of the alleged fold without
    # constructing speculative messages. Inverse pairs differ at the odd
    # letter's column only, and the even letter's coordinates stay identical.
    for c, (odd, even) in zip(suffix, terminal_pairs):
        if c in "BI":
            r, col = divmod(square.index(c), 5)
            assert r == 0 and square[5 + col] == {"B": "E", "I": "G"}[c]
            assert square.index(odd) % 5 == r and square.index(even) % 5 == col
            assert square[square.index(odd) + 1] == {"D": "B", "C": "E"}[odd]
    for size in (285, 97):
        print("Exact scan, fixed E/G pair and width 32, region", size,
              float(gap_probability(field[-size:], 32)))
    for base in (field[-97:-32], field[285:-32]):
        compare_models(base, suffix)
    earlier_controls()
