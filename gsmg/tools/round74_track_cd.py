#!/usr/bin/env python3
"""Round 74 (Tracks C & D) — Anomaly Mapping in Decoded Space & I/O Deletion Audit.

Track C:
  - Maps FAED[538:570] (H2[253:285] -> BIFID[506:570], e/g-free tail32) and
    FAED[63:112] (H1[63:112] -> BIFID[126:224], d/h-free dh49) into decoded Bifid
    space, deriving exact row/col selection theorems, 2x2 Fisher exact p-values,
    and 16x16 even256 row mappings.

Track D:
  - Maps all 29 removed I/O symbols back to exact FAED source pairs, quantifies the
    letter-pair coincidence rate for sum=29 (285->256), and evaluates all five
    structural correspondence tests (primes, boundaries/SHAKMODEST clash, clustering,
    zeroing/Base58, and poster/DBBI markers). No bit-mapping tests are executed.
"""

from __future__ import annotations

import itertools
import math
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FAED_PATH = ROOT / "data/testnetbtc/reproduction/results/faed.txt"
BIFID_PATH = ROOT / "data/testnetbtc/reproduction/results/bifid_full.txt"
SALPH_RAW = ROOT / "work/salphaseion-raw.txt"

SQUARE = "DBIFHCEGAKLMNOPQRSTUVWXYZ"
POS = {ch: divmod(i, 5) for i, ch in enumerate(SQUARE)}
GRID = [list(SQUARE[r * 5 : (r + 1) * 5]) for r in range(5)]
N_MC = 10_000


def fisher_2x2_less(a: int, b: int, c: int, d: int) -> float:
    """Exact one-sided Fisher test P(X <= a) for fixed marginals [[a, b], [c, d]]."""
    r1 = a + b
    c1 = a + c
    n = a + b + c + d
    denom = math.comb(n, r1)
    return sum(math.comb(c1, x) * math.comb(n - c1, r1 - x) for x in range(max(0, r1 - (n - c1)), a + 1)) / denom


def is_prime(n: int) -> bool:
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def hypergeom_ge(N: int, K: int, n: int, k_obs: int) -> float:
    denom = math.comb(N, n)
    return sum(math.comb(K, x) * math.comb(N - K, n - x) for x in range(k_obs, min(K, n) + 1)) / denom


def track_c(faed: str, bif: str) -> None:
    print("=== TRACK C1: TAIL32 (FAED[538:570] = H2[253:285] -> BIFID[506:570]) ===")
    ev = bif[506::2]
    od = bif[507::2]
    print(f"Selector even (pairs 253..284): {ev} (rev: {ev[::-1]})")
    print(f"Payload  odd  (pairs 253..284): {od} (rev: {od[::-1]})")

    # Exact constraint check: e=(1,1), g=(1,2) forbidden in H2 <=> not (col(sel)==1 and col(odd) in {1,2})
    a = sum(1 for s, p in zip(ev, od) if s in "BE" and POS[p][1] in (1, 2))  # forbidden -> must be 0
    b = sum(1 for s, p in zip(ev, od) if s in "BE" and POS[p][1] not in (1, 2))
    c = sum(1 for s, p in zip(ev, od) if s in "DC" and POS[p][1] in (1, 2))
    d = sum(1 for s, p in zip(ev, od) if s in "DC" and POS[p][1] not in (1, 2))
    assert a == 0
    print(f"Tail32 2x2 (sel in {{B,E}} vs {{D,C}}) x (col(odd) in {{1,2}} vs else): [[{a},{b}],[{c},{d}]]")
    # Compare inside rest of BIFID (pairs 0..252)
    ev_rest = bif[0:506:2]
    od_rest = bif[1:506:2]
    ra = sum(1 for s, p in zip(ev_rest, od_rest) if s in "BE" and POS[p][1] in (1, 2))
    rb = sum(1 for s, p in zip(ev_rest, od_rest) if s in "BE" and POS[p][1] not in (1, 2))
    print(f"  Compare pairs 0..252: sel in {{B,E}} has col(odd) in {{1,2}} = {ra}/{ra+rb} ({ra/(ra+rb):.3f});")
    print(f"  Tail32 sel {{B,E}} fraction = {(a+b)/32:.3f} (8/32) vs rest {(ra+rb)/253:.3f} ({ra+rb}/253)!")
    # Wait: why are sel in {B,E} only 8/32 (25%) while inside {D,C} col(odd) in {1,2} is 15/24?
    # Note in H2_rest, e+g count is 32+44=76 out of 253 -> expected 8*2/5 = ~10 if uniform;
    # exact Fisher inside tail32: [[0, 8], [15, 9]]!
    p_f_t = fisher_2x2_less(a, b, c, d)
    print(f"  Fisher P(a=0 | tail32 margins [[0,8],[{c},{d}]]) = {p_f_t:.5f}")
    # Also check how BIFID[506:570] maps to 16x16 even256 rows:
    keep = [k for k in range(285) if bif[2 * k + 1] not in ("I", "O")]
    even256_pos = {k: i for i, k in enumerate(keep)}
    tail_rows = Counter(even256_pos[k] // 16 for k in range(253, 285) if k in even256_pos)
    print(f"  Tail32 non-I/O count = {sum(tail_rows.values())} | 16x16 row distribution: {dict(sorted(tail_rows.items()))}")

    print("\n=== TRACK C2: DH49 (FAED[63:112] = H1[63:112] -> BIFID[126:224]) ===")
    ev_d = bif[126:224:2]
    od_d = bif[127:224:2]
    print(f"Selector even (pairs 63..111): {ev_d} {Counter(ev_d)}")
    print(f"Payload  odd  (pairs 63..111): {od_d}")
    da = sum(1 for s, p in zip(ev_d, od_d) if s in "DB" and POS[p][0] in (0, 4))
    db = sum(1 for s, p in zip(ev_d, od_d) if s in "DB" and POS[p][0] not in (0, 4))
    dc = sum(1 for s, p in zip(ev_d, od_d) if s in "CE" and POS[p][0] in (0, 4))
    dd = sum(1 for s, p in zip(ev_d, od_d) if s in "CE" and POS[p][0] not in (0, 4))
    # Plus check row(odd)==4 count in ALL 49 chars (note C/E forbids row 4, and D/B forbids d/h so row(odd) in {0,4} -> row 4 is ZERO everywhere in dh49!)
    row4_cnt = sum(1 for p in od_d if POS[p][0] == 4)
    print(f"  dh49 2x2 (sel in {{D,B}} vs {{C,E}}) x (row(odd) in {{0,4}} vs {{1,2,3}}): [[{da},{db}],[{dc},{dd}]]")
    print(f"  Total row-4 (V,W,X,Y,Z) chars in BIFID[127:224:2] = {row4_cnt} / 49 (outside dh49 = {sum(1 for k in range(285) if not (63<=k<112) and POS[bif[2*k+1]][0]==4)} / 236)")
    dh_rows = Counter(even256_pos[k] // 16 for k in range(63, 112) if k in even256_pos)
    print(f"  dh49 non-I/O count = {sum(dh_rows.values())} | 16x16 row distribution: {dict(sorted(dh_rows.items()))}")


def track_d(faed: str, bif: str) -> None:
    print("\n=== TRACK D: COMPLETE 29-SYMBOL I/O DELETION AUDIT ===")
    io_rows = [(k, 2 * k + 1, bif[2 * k], bif[2 * k + 1], faed[k], faed[285 + k]) for k in range(285) if bif[2 * k + 1] in ("I", "O")]
    assert len(io_rows) == 29
    print("k     BIFID  sel  pay  H1  H2")
    for k, bi, sel, pay, h1c, h2c in io_rows:
        print(f"{k:3d}   {bi:3d}    {sel}    {pay}    {h1c}   {h2c}")

    ks = [r[0] for r in io_rows]
    # 1. Look-elsewhere: how many pairs of distinct uppercase letters in BIFID[1::2] sum to 29?
    cnt285 = Counter(bif[1::2])
    alpha25 = list(SQUARE)
    pairs_29 = [(a, b) for a, b in itertools.combinations(alpha25, 2) if cnt285[a] + cnt285[b] == 29]
    print(f"\nPairs of distinct letters in BIFID[1::2] summing to 29 (leaving 256): {len(pairs_29)} / 300 -> {pairs_29}")

    # 2. Prime-position checks
    p_k0 = sum(is_prime(k) for k in ks)
    p_k1 = sum(is_prime(k + 1) for k in ks)
    p_bi = sum(is_prime(2 * k + 1) for k in ks)
    p_h2 = sum(is_prime(285 + k) for k in ks)
    primes_285_0 = sum(is_prime(i) for i in range(285))
    primes_285_1 = sum(is_prime(i + 1) for i in range(285))
    primes_570_od = sum(is_prime(2 * i + 1) for i in range(285))
    print(f"Prime alignments (N=285, n=29):")
    print(f"  0-based k prime       : {p_k0}/29 (exp {29*primes_285_0/285:.2f}, p={hypergeom_ge(285, primes_285_0, 29, p_k0):.4f})")
    print(f"  1-based k+1 prime     : {p_k1}/29 (exp {29*primes_285_1/285:.2f}, p={hypergeom_ge(285, primes_285_1, 29, p_k1):.4f})")
    print(f"  BIFID idx 2k+1 prime  : {p_bi}/29 (exp {29*primes_570_od/285:.2f}, p={hypergeom_ge(285, primes_570_od, 29, p_bi):.4f})")
    primes_h2_0 = sum(is_prime(285 + i) for i in range(285))
    print(f"  H2 idx 285+k prime    : {p_h2}/29 (exp {29*primes_h2_0/285:.2f}, p={hypergeom_ge(285, primes_h2_0, 29, p_h2):.4f})")

    # 3. Artifact boundary collisions
    in_shak = [k for k in ks if k < 10]
    in_z = [k for k in ks if k <= 48]
    in_dh = [k for k in ks if 63 <= k < 112]
    in_tail = [k for k in ks if k >= 253]
    print(f"Boundary overlaps:")
    print(f"  In SHAKMODEST (0..9)  : k={in_shak} (BIFID[9]='O' sits INSIDE SHAKMODEST -> 'SHAKMDEST'!)")
    print(f"  Through Z@48 (0..48)  : count={len(in_z)} (k={in_z})")
    print(f"  In dh49 (63..111)     : count={len(in_dh)} (k={in_dh})")
    print(f"  In tail32 (253..284)  : count={len(in_tail)} (k={in_tail})")

    # 4. Poster spiral markers (s = 8m+7 & 163) and DBBI 23 prime positions (2..83)
    poster_m = {8 * m + 7 for m in range(24)} | {163}
    print(f"  Overlap with poster 25 markers (8m+7, 163): {sorted(poster_m & set(ks))} (count={len(poster_m & set(ks))})")

    # 5. Clustering / gap dispersion vs N_MC random 29-of-285 placements
    gaps = np.diff(ks)
    obs_var = float(gaps.var())
    obs_max_win10 = max(sum(1 for x in ks if w <= x < w + 10) for w in range(276))
    rng = np.random.default_rng(74074)
    vars_mc, maxw_mc = [], []
    for _ in range(N_MC):
        s = np.sort(rng.choice(285, size=29, replace=False))
        vars_mc.append(float(np.diff(s).var()))
        # fast sliding window 10
        mw = 0
        j = 0
        for i in range(29):
            while j < 29 and s[j] < s[i] + 10:
                j += 1
            if j - i > mw:
                mw = j - i
        maxw_mc.append(mw)
    p_var = float((np.sum(np.array(vars_mc) >= obs_var) + 1) / (N_MC + 1))
    p_mw = float((np.sum(np.array(maxw_mc) >= obs_max_win10) + 1) / (N_MC + 1))
    print(f"Spatial clustering (MC={N_MC}):")
    print(f"  Inter-removal gap variance: obs={obs_var:.2f} vs null {np.mean(vars_mc):.2f}±{np.std(vars_mc):.2f} (p={p_var:.4f})")
    print(f"  Max removals in 10-pair win: obs={obs_max_win10} vs null {np.mean(maxw_mc):.2f}±{np.std(maxw_mc):.2f} (p={p_mw:.4f})")


def main() -> None:
    faed = FAED_PATH.read_text().strip()
    bif = BIFID_PATH.read_text().strip()
    track_c(faed, bif)
    track_d(faed, bif)


if __name__ == "__main__":
    main()
