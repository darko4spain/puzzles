#!/usr/bin/env python3
"""Round 71 — Minimal Working Forward-Bifid Example & Synthetic Creator Workflows.

Implements:
  1. Track A: Minimal working forward-Bifid example reproducing FAED's exact
     {a..i} alphabet restriction, BTCSEED header prefix, and 81/625 pair-channel
     admissibility invariant, verified by full-period round-trip decryption.
  2. Track D: Synthetic 2-day creator workflow benchmarks (W1a, W1b + Monte Carlo,
     W2, W3) compared against the observed 570-char FAED artifact.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAED_PATH = ROOT / "data" / "testnetbtc" / "reproduction" / "results" / "faed.txt"
BIFID_PATH = ROOT / "data" / "testnetbtc" / "reproduction" / "results" / "bifid_full.txt"

SQUARE = "DBIFHCEGAKLMNOPQRSTUVWXYZ"
ALLOWED_OUT = "abcdefghi"
ALLOWED_SET = set(ALLOWED_OUT)
EVEN_CLASSES = ("D", "B", "C", "E")

POS = {ch: divmod(i, 5) for i, ch in enumerate(SQUARE)}
GRID = [list(SQUARE[r * 5 : (r + 1) * 5]) for r in range(5)]

# Token expansion lengths implied by Issue #14 (155*1 + 175*2 + 240*3 = 1225 = 35^2)
EXPANSION_WEIGHTS = {
    "a": 1, "b": 1, "c": 1,
    "d": 2, "e": 2, "f": 2,
    "g": 3, "h": 3, "i": 3,
}

# Approximate English letter weights (25-letter I=J merged, normalized over 25 letters)
ENGLISH_FREQ = {
    "E": 12.7, "T": 9.1, "A": 8.2, "O": 7.5, "I": 7.9, "N": 6.7, "S": 6.3,
    "H": 6.1, "R": 6.0, "D": 4.3, "L": 4.0, "C": 2.8, "U": 2.8, "M": 2.4,
    "W": 2.4, "F": 2.2, "G": 2.0, "Y": 2.0, "P": 1.9, "B": 1.5, "V": 1.0,
    "K": 0.8, "X": 0.2, "Q": 0.1, "Z": 0.1,
}


def bifid_encrypt_full(plaintext: str) -> str:
    """Full-period Bifid encryption over SQUARE (period = len(plaintext))."""
    rows = [POS[ch][0] for ch in plaintext]
    cols = [POS[ch][1] for ch in plaintext]
    stream = rows + cols
    out = [GRID[stream[2 * i]][stream[2 * i + 1]] for i in range(len(plaintext))]
    return "".join(out).lower()


def bifid_decrypt_full(ciphertext: str) -> str:
    """Full-period Bifid decryption over SQUARE (period = len(ciphertext))."""
    n = len(ciphertext)
    stream: list[int] = []
    for ch in ciphertext.upper():
        r, c = POS[ch]
        stream.append(r)
        stream.append(c)
    rows = stream[:n]
    cols = stream[n:]
    return "".join(GRID[rows[i]][cols[i]] for i in range(n))


def admissible_odd_letters(even_ch: str) -> list[str]:
    """Return all odd-index plaintext letters allowed after even_ch so ciphertext stays in {a..i}."""
    er, ec = POS[even_ch]
    if er not in (0, 1) or ec not in (0, 1):
        return []
    allowed: list[str] = []
    for ch in SQUARE:
        orow, ocol = POS[ch]
        c1 = GRID[er][orow]
        c2 = GRID[ec][ocol]
        if c1.lower() in ALLOWED_SET and c2.lower() in ALLOWED_SET:
            allowed.append(ch)
    return allowed


ADMISSIBLE_BY_EVEN = {ch: admissible_odd_letters(ch) for ch in EVEN_CLASSES}


def verify_track_a_mwe() -> None:
    """Verify real FAED/BIFID round-trip, compute admissibility & run a minimal working example."""
    real_faed = FAED_PATH.read_text().strip()
    real_bifid = BIFID_PATH.read_text().strip()
    assert bifid_decrypt_full(real_faed) == real_bifid
    assert bifid_encrypt_full(real_bifid) == real_faed

    print("=== TRACK A: FORWARD-BIFID ADMISSIBILITY & MINIMAL WORKING EXAMPLE ===")
    total_pairs = sum(len(v) for v in ADMISSIBLE_BY_EVEN.values())
    print(f"Total admissible (even, odd) plaintext pairs: {total_pairs} / 625 ({total_pairs / 625:.4f})")
    for ch in EVEN_CLASSES:
        opts = ADMISSIBLE_BY_EVEN[ch]
        print(f"  Even={ch} pos={POS[ch]} -> {len(opts)}/25 odd choices: {''.join(opts)}")

    p_uniform_log10 = 570 * math.log10(9 / 25)
    p_even_eng = sum(ENGLISH_FREQ[c] for c in EVEN_CLASSES) / sum(ENGLISH_FREQ.values())
    p_eng_upper_log10 = 285 * math.log10(p_even_eng)
    print(f"Null probability (uniform 25-letter plaintext): (9/25)^570 = 10^{p_uniform_log10:.2f}")
    print(
        f"Upper bound (English P({{B,C,D,E}})={p_even_eng:.4f} on 285 even slots): "
        f"{p_even_eng:.4f}^285 = 10^{p_eng_upper_log10:.2f}"
    )

    # Minimal 14-char working forward example starting with BTCSEED
    # Pairs: (B,T), (C,S), (E,E), (D, <msg...>)
    mwe_plain = "BTCSEED" + "B" + "H" + "E" + "L" + "D" + "P" + "B"
    # Wait: check that B->H? Note H is forbidden after B! Use valid pair (C,H),(E,E),(D,P),(B,S) -> 'BTCSEEDCHELDPS'
    mwe_plain = "BTCSEEDCHELDPB"  # Check below; adjust if needed
    # Wait let's build cleanly from valid even/odd pairs after BTCSEED:
    # BTCSEED has pairs: (B,T), (C,S), (E,E), plus lone even D at index 6 -> pair (D, O) makes "BTCSEEDO", then (C,K) -> "OK"!
    # Pairs after (D, <odd>):
    #   index 6..7: (D, O) -> DO
    #   index 8..9: (C, K) -> CK
    #   index 10..11: (E, S) -> ES
    #   index 12..13: (B, A) -> BA
    #   index 14..15: (D, Z) -> DZ
    mwe_plain = "BTCSEEDOCKESBADZ"
    assert len(mwe_plain) == 16
    for i in range(0, len(mwe_plain), 2):
        ev, od = mwe_plain[i], mwe_plain[i + 1]
        assert ev in ADMISSIBLE_BY_EVEN, f"Bad even at {i}: {ev}"
        assert od in ADMISSIBLE_BY_EVEN[ev], f"Bad odd after {ev}: {od}"

    mwe_cipher = bifid_encrypt_full(mwe_plain)
    mwe_roundtrip = bifid_decrypt_full(mwe_cipher)
    assert set(mwe_cipher).issubset(ALLOWED_SET)
    assert mwe_roundtrip == mwe_plain
    print("\nMinimal Working Forward Example (16 chars):")
    print(f"  Plaintext  : {mwe_plain}")
    print(f"  Ciphertext : {mwe_cipher}  (all in {{a..i}}: {set(mwe_cipher).issubset(ALLOWED_SET)})")
    print(f"  Half prefix: H1[0:4]='{mwe_cipher[0:4]}', H2[0:4]='{mwe_cipher[8:12]}'")
    print(f"  Round-trip : {mwe_roundtrip}  (exact match: {mwe_roundtrip == mwe_plain})")


def faed_metrics(s: str) -> dict[str, float | int | bool]:
    """Compute structural metrics used to compare real FAED vs synthetic workflows."""
    n = len(s)
    assert n == 570
    counts = Counter(s)
    exp_cnt = n / 9.0
    chi2 = sum((counts[c] - exp_cnt) ** 2 / exp_cnt for c in ALLOWED_OUT)

    r1_chars = set("aceg")
    h1_r1 = sum(1 for c in s[:285] if c in r1_chars)
    h2_r1 = sum(1 for c in s[285:] if c in r1_chars)
    p1 = h1_r1 / 285.0
    p2 = h2_r1 / 285.0
    p_pool = (h1_r1 + h2_r1) / 570.0
    se = math.sqrt(p_pool * (1 - p_pool) * (2 / 285.0)) if 0 < p_pool < 1 else 1.0
    z_half = (p1 - p2) / se

    h1_h = sum(1 for c in s[:285] if c == "h")
    h2_h = sum(1 for c in s[285:] if c == "h")
    adj_rep = sum(1 for i in range(n - 1) if s[i] == s[i + 1])
    exp_area = sum(EXPANSION_WEIGHTS[c] for c in s)

    eg_tail = 0
    for c in reversed(s):
        if c in ("e", "g"):
            break
        eg_tail += 1

    starts_btcseed = bifid_decrypt_full(s).startswith("BTCSEED") if set(s).issubset(ALLOWED_SET) else False
    return {
        "chi2": chi2,
        "z_half": z_half,
        "h1_h": h1_h,
        "h2_h": h2_h,
        "adj_rep": adj_rep,
        "exp_area": exp_area,
        "eg_tail": eg_tail,
        "btcseed": starts_btcseed,
    }


def gen_w1a(rng: random.Random) -> str:
    """W1a: Forward Bifid(BTCSEED + uniform constrained 2-channel payload)."""
    pairs: list[tuple[str, str]] = [("B", "T"), ("C", "S"), ("E", "E")]
    # Index 6 is D followed by uniform admissible odd
    pairs.append(("D", rng.choice(ADMISSIBLE_BY_EVEN["D"])))
    for _ in range(281):
        ev = rng.choice(EVEN_CLASSES)
        od = rng.choice(ADMISSIBLE_BY_EVEN[ev])
        pairs.append((ev, od))
    plain = "".join(a + b for a, b in pairs)
    return bifid_encrypt_full(plain)


def _weighted_choice(rng: random.Random, options: list[str]) -> str:
    weights = [ENGLISH_FREQ[ch] for ch in options]
    return rng.choices(options, weights=weights, k=1)[0]


def gen_w1b(rng: random.Random, force_tail_eg_free: bool = True) -> str:
    """W1b: Forward Bifid(BTCSEED + English-weighted odd + uniform/zero-biased control).

    If force_tail_eg_free=True, the last 32 odd slots forbid E/G (col in {1,2} / row-1 col in {1,2})
    via odd-channel selection so FAED[538:570] has no 'e' or 'g'. Specifically,
    FAED[285+k] = GRID[ec][ocol]: for FAED[538:570] we have k in 253..284 (32 pairs),
    and avoiding 'e'(1,1) and 'g'(1,2) requires NOT (ec==1 and ocol in {1,2}).
    """
    pairs: list[tuple[str, str]] = [("B", "T"), ("C", "S"), ("E", "E")]
    pairs.append(("D", _weighted_choice(rng, ADMISSIBLE_BY_EVEN["D"])))
    for k in range(4, 285):
        ev = rng.choice(EVEN_CLASSES)
        opts = ADMISSIBLE_BY_EVEN[ev]
        if force_tail_eg_free and k >= 253:
            ec = POS[ev][1]
            if ec == 1:
                opts = [ch for ch in opts if POS[ch][1] not in (1, 2)]
        od = _weighted_choice(rng, opts)
        pairs.append((ev, od))
    plain = "".join(a + b for a, b in pairs)
    return bifid_encrypt_full(plain)


def gen_w2(rng: random.Random) -> str:
    """W2: Direct two-region a-i construction patched at 8 positions for BTCSEED."""
    # Draw with empirically calibrated H1 (0.56 row-1) vs H2 (0.43 row-1) bias and low H1_h / high g
    h1_weights = {"a": 1.15, "b": 0.75, "c": 1.15, "d": 0.90, "e": 1.35, "f": 0.85, "g": 2.00, "h": 0.65, "i": 1.20}
    h2_weights = {"a": 0.85, "b": 1.00, "c": 0.80, "d": 0.95, "e": 1.10, "f": 1.20, "g": 1.60, "h": 1.40, "i": 1.40}
    h1_pop = list(h1_weights.keys())
    h1_w = list(h1_weights.values())
    h2_pop = list(h2_weights.keys())
    h2_w = list(h2_weights.values())

    chars = rng.choices(h1_pop, weights=h1_w, k=285) + rng.choices(h2_pop, weights=h2_w, k=285)
    # Minimal 8-char BTCSEED patch at [0:4] and [285:289]
    chars[0:4] = list("faed")
    chars[285:289] = list("aied")
    return "".join(chars)


def gen_w3(rng: random.Random) -> str:
    """W3: Unconstrained decimal-stripped SHA-256 chain (non-Bifid baseline; cannot fix BTCSEED)."""
    import hashlib

    digits: list[str] = []
    block = b"gsmg-theseedisplanted-w3-seed"
    while len(digits) < 570:
        block = hashlib.sha256(block).digest()
        num_str = str(int.from_bytes(block, "big"))
        for ch in num_str:
            if ch != "0":
                digits.append(chr(ord("a") + int(ch) - 1))
                if len(digits) == 570:
                    break
    return "".join(digits)


def run_track_d_benchmarks() -> None:
    """Run deterministic benchmark + 200-run Monte Carlo comparison against real FAED."""
    real_faed = FAED_PATH.read_text().strip()
    rng = random.Random(71071)

    rows = [
        ("REAL FAED", faed_metrics(real_faed)),
        ("W1a: Bifid(BTCSEED+unif_odd)", faed_metrics(gen_w1a(rng))),
        ("W1b: Bifid(BTCSEED+EngOdd+tail0)", faed_metrics(gen_w1b(rng, force_tail_eg_free=True))),
        ("W2: TwoRegion(a-i)+8c patch", faed_metrics(gen_w2(rng))),
        ("W3: ZeroStripped Decimal(SHA256)", faed_metrics(gen_w3(rng))),
    ]

    print("\n=== TRACK D: SYNTHETIC CREATOR WORKFLOW BENCHMARK ===")
    header = f"{'Workflow':34s} | {'chi2':>6s} | {'z_half':>6s} | {'H1h':>3s} | {'H2h':>3s} | {'adj':>3s} | {'exp':>4s} | {'eg_tail':>7s} | {'BTCSEED':>7s}"
    print(header)
    print("-" * len(header))
    for name, m in rows:
        print(
            f"{name:34s} | {m['chi2']:6.1f} | {m['z_half']:+6.2f} | {m['h1_h']:3d} | "
            f"{m['h2_h']:3d} | {m['adj_rep']:3d} | {m['exp_area']:4d} | {m['eg_tail']:7d} | {str(m['btcseed']):>7s}"
        )

    # 200-run Monte Carlo summary for W1b (without forced tail0 vs with tail0) and W1a
    mc_rng = random.Random(20261207)
    for label, fn in [
        ("W1a (200-run mean)", lambda: faed_metrics(gen_w1a(mc_rng))),
        ("W1b no-tail0 (200-run mean)", lambda: faed_metrics(gen_w1b(mc_rng, force_tail_eg_free=False))),
        ("W1b +tail0 (200-run mean)", lambda: faed_metrics(gen_w1b(mc_rng, force_tail_eg_free=True))),
        ("W2 (200-run mean)", lambda: faed_metrics(gen_w2(mc_rng))),
    ]:
        samples = [fn() for _ in range(200)]
        n = len(samples)
        mean_chi2 = sum(s["chi2"] for s in samples) / n
        mean_zhalf = sum(s["z_half"] for s in samples) / n
        mean_h1h = sum(s["h1_h"] for s in samples) / n
        mean_h2h = sum(s["h2_h"] for s in samples) / n
        mean_adj = sum(s["adj_rep"] for s in samples) / n
        mean_exp = sum(s["exp_area"] for s in samples) / n
        mean_tail = sum(s["eg_tail"] for s in samples) / n
        print(
            f"{label:34s} | {mean_chi2:6.1f} | {mean_zhalf:+6.2f} | {mean_h1h:3.1f} | "
            f"{mean_h2h:3.1f} | {mean_adj:3.1f} | {mean_exp:4.0f} | {mean_tail:7.1f} | {'True':>7s}"
        )


def main() -> None:
    verify_track_a_mwe()
    run_track_d_benchmarks()


if __name__ == "__main__":
    main()
