#!/usr/bin/env python3
"""Round 74 (Track B) — Pre-Registered Antiparallel Geometry Test (H1 vs reversed H2).

Pre-registered hypothesis:
  Does aligning H1 = FAED[0:285] against H2_rev = FAED[285:570][::-1] reveal
  structural coupling beyond ordinary forward alignment (H1 vs H2) and beyond
  strictly calibrated null models?

Pre-registered rejection criterion (alpha_Bonf = 0.05 / 5 = 0.01):
  If reverse alignment fails p < 0.01 under N_zone OR fails to exceed forward
  alignment on any of the five statistics, reject the antiparallel fold mechanism
  without post-hoc rescue transforms.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FAED_PATH = ROOT / "data/testnetbtc/reproduction/results/faed.txt"

SQUARE = "DBIFHCEGAKLMNOPQRSTUVWXYZ"
POS = {ch: divmod(i, 5) for i, ch in enumerate(SQUARE)}
# 0..8 -> a..i in alphabetical order
ROW_MAP = np.array([POS[chr(65 + i)][0] for i in range(9)], dtype=np.int32)
COL_MAP = np.array([POS[chr(65 + i)][1] for i in range(9)], dtype=np.int32)
N_MC = 10_000


def max_true_run(mask: np.ndarray) -> int:
    best = cur = 0
    for b in mask:
        if b:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


def pair_mi(a: np.ndarray, b: np.ndarray) -> float:
    tab = np.bincount(a * 9 + b, minlength=81).reshape(9, 9).astype(np.float64)
    p_xy = tab / tab.sum()
    p_x = p_xy.sum(1, keepdims=True)
    p_y = p_xy.sum(0, keepdims=True)
    nz = p_xy > 0
    return float((p_xy[nz] * np.log2(p_xy[nz] / (p_x * p_y)[nz])).sum())


def eval_alignment(a: np.ndarray, b: np.ndarray) -> dict[str, float]:
    ra, rb = ROW_MAP[a], ROW_MAP[b]
    ca, cb = COL_MAP[a], COL_MAP[b]
    eq = (a == b)
    row_comp = (ra + rb) == 1
    col_comp = (ca + cb) == 4
    sq_comp = row_comp & col_comp
    ai_comp = (a + b) == 8  # a(0)+i(8)=8, b(1)+h(7)=8, etc.
    return {
        "exact_eq": float(eq.sum()),
        "row_comp": float(row_comp.sum()),
        "col_comp": float(col_comp.sum()),
        "sq_comp": float(sq_comp.sum()),
        "ai_sum8": float(ai_comp.sum()),
        "max_row_run": float(max_true_run(row_comp)),
        "max_sum8_run": float(max_true_run(ai_comp)),
        "MI_bits": pair_mi(a, b),
    }


def bh_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    prev = 1.0
    for rev_r, idx in enumerate(reversed(order)):
        val = min(prev, pvals[idx] * m / (m - rev_r))
        adj[idx] = val
        prev = val
    return adj


def main() -> None:
    faed = FAED_PATH.read_text().strip()
    arr = np.array([ord(c) - 97 for c in faed], dtype=np.int32)
    h1 = arr[:285]
    h2 = arr[285:]

    obs_rev_285 = eval_alignment(h1, h2[::-1])
    obs_fwd_285 = eval_alignment(h1, h2)
    # Also evaluate strict interior excluding both 10-char headers:
    # H1[10:285] (275) vs H2[10:285][::-1] (275)
    obs_rev_275 = eval_alignment(h1[10:], h2[10:][::-1])
    obs_fwd_275 = eval_alignment(h1[10:], h2[10:])

    print("=== TRACK B: ANTIPARALLEL (H1 vs H2_rev) vs FORWARD (H1 vs H2) ===")
    metrics = list(obs_rev_285.keys())
    print(f"{'Metric':14s} | {'Rev285':>8s} {'Fwd285':>8s} | {'Rev275':>8s} {'Fwd275':>8s}")
    print("-" * 55)
    for k in metrics:
        print(f"{k:14s} | {obs_rev_285[k]:8.4f} {obs_fwd_285[k]:8.4f} | {obs_rev_275[k]:8.4f} {obs_fwd_275[k]:8.4f}")

    # Partition indices for N_half and N_zone inside H1[10:285] and H2[10:285]
    rng = np.random.default_rng(74074)
    # In H1 (len 285): header [0:10], dh49 [63:112], rest [10:63] + [112:285]
    h1_rest_idx = np.array(list(range(10, 63)) + list(range(112, 285)), dtype=np.int32)
    h1_dh_idx = np.arange(63, 112, dtype=np.int32)
    # In H2 (len 285): header [0:10], tail32 [253:285], rest [10:253]
    h2_rest_idx = np.arange(10, 253, dtype=np.int32)
    h2_tail_idx = np.arange(253, 285, dtype=np.int32)

    def sim_nhalf() -> tuple[np.ndarray, np.ndarray]:
        a, b = h1.copy(), h2.copy()
        a[10:] = rng.permutation(a[10:])
        b[10:] = rng.permutation(b[10:])
        return a, b

    def sim_nzone() -> tuple[np.ndarray, np.ndarray]:
        a, b = h1.copy(), h2.copy()
        a[h1_dh_idx] = rng.permutation(a[h1_dh_idx])
        a[h1_rest_idx] = rng.permutation(a[h1_rest_idx])
        b[h2_tail_idx] = rng.permutation(b[h2_tail_idx])
        b[h2_rest_idx] = rng.permutation(b[h2_rest_idx])
        return a, b

    for nname, nfn in [("N_half (headers fixed, half bags)", sim_nhalf), ("N_zone (headers + dh49 + tail32 preserved)", sim_nzone)]:
        rev285_mc = {k: [] for k in metrics}
        rev275_mc = {k: [] for k in metrics}
        for _ in range(N_MC):
            a_s, b_s = nfn()
            st285 = eval_alignment(a_s, b_s[::-1])
            st275 = eval_alignment(a_s[10:], b_s[10:][::-1])
            for k in metrics:
                rev285_mc[k].append(st285[k])
                rev275_mc[k].append(st275[k])

        print(f"\n=== {nname}, MC={N_MC} (Evaluating Rev285 & Rev275) ===")
        p285 = [float((np.sum(np.array(rev285_mc[k]) >= obs_rev_285[k]) + 1) / (N_MC + 1)) for k in metrics]
        p275 = [float((np.sum(np.array(rev275_mc[k]) >= obs_rev_275[k]) + 1) / (N_MC + 1)) for k in metrics]
        q285, q275 = bh_adjust(p285), bh_adjust(p275)
        print(f"  {'Metric':14s} | {'Rev285':>7s} {'Null285±SD':>17s} {'p285':>7s} {'q285':>7s} | {'Rev275':>7s} {'p275':>7s} {'q275':>7s}")
        print("  " + "-" * 86)
        for i, k in enumerate(metrics):
            a285 = np.array(rev285_mc[k])
            print(
                f"  {k:14s} | {obs_rev_285[k]:7.3f} {a285.mean():8.3f}±{a285.std():7.3f} {p285[i]:7.4f} {q285[i]:7.4f} | "
                f"{obs_rev_275[k]:7.3f} {p275[i]:7.4f} {q275[i]:7.4f}"
            )


if __name__ == "__main__":
    main()
