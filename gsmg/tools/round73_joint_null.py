#!/usr/bin/env python3
"""Round 73 (Track B & Track D/E Synthesis) — 10-Pair Marker-Conditioned Joint Null Model.

Conditions on ALL 10 pairs producing BTCSEED (BIFID[0:7]) + SHAKMODEST (BIFID[1:20:2][::-1]):
  FAED[0:10]   = 'faedggeedf'
  FAED[285:295]= 'aiedaehahg'

Builds and tests N=10,000 Monte Carlo replicates across:
  - J1: Global FAED[10:285]+FAED[295:570] shuffle (550 chars, 10 header pairs fixed)
  - J2: Half-specific FAED[10:285] & FAED[295:570] shuffles (275 + 275 chars fixed)
  - J3: Within-selector-class BIFID[20:570] shuffle (preserves all 285 B/C/D/E selectors,
        all 10 header pairs, legal {a..i} support, and exact I/O count=29)

Resolves Round 72 (M2) vs external Exp 072/076 via:
  - Exact reproduction of 16x16 row chi2 (414.9998 / 418.3309 / 350.7997)
  - Deconvolution test: excising FAED[538:570] (eg_tail, pairs 253..284) and
    FAED[63:112] (d/h-free band, pairs 63..111) from after_Z (211)
  - Cross-half lag-0 mutual information & within-half drift on H1[10:285], H2[295:570]
"""

from __future__ import annotations

import math
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FAED_PATH = ROOT / "data/testnetbtc/reproduction/results/faed.txt"
BIFID_PATH = ROOT / "data/testnetbtc/reproduction/results/bifid_full.txt"
ALICE_PATH = ROOT / "data/external/alice/alice11.txt"

SQUARE = "DBIFHCEGAKLMNOPQRSTUVWXYZ"
POS = {ch: divmod(i, 5) for i, ch in enumerate(SQUARE)}
GRID = [list(SQUARE[r * 5 : (r + 1) * 5]) for r in range(5)]
GRID_ARR = np.array([[ord(c) - 65 for c in row] for row in GRID], dtype=np.int32)
POS_ARR = np.zeros((26, 2), dtype=np.int32)
for ch, (r, c) in POS.items():
    POS_ARR[ord(ch) - 65] = (r, c)

ALLOWED = "abcdefghi"
R1_SET = {"a", "c", "e", "g"}
N_MC = 10_000


def bifid_decode_arr(faed_idx: np.ndarray) -> np.ndarray:
    """faed_idx: length-570 int array of ASCII offsets (0..8 for A..I). Returns 570 ASCII offsets."""
    n = len(faed_idx)
    rc = POS_ARR[faed_idx].reshape(-1)
    rows = rc[:n]
    cols = rc[n:]
    return GRID_ARR[rows, cols]


def bifid_encode_arr(pt_idx: np.ndarray) -> np.ndarray:
    """pt_idx: length-570 int array of ASCII offsets. Returns 570 ASCII offsets."""
    n = len(pt_idx)
    rc = POS_ARR[pt_idx]
    stream = np.concatenate([rc[:, 0], rc[:, 1]]).reshape(n, 2)
    return GRID_ARR[stream[:, 0], stream[:, 1]]


def chi2_homogeneity(vals: np.ndarray, groups: np.ndarray, n_cls: int) -> float:
    """Exact Pearson chi-square matching scipy.stats.chi2_contingency(tab, correction=False)[0]."""
    gmax = int(groups.max()) + 1
    tab = np.bincount(groups * n_cls + vals, minlength=gmax * n_cls).reshape(gmax, n_cls)
    tab = tab[tab.sum(1) > 0][:, tab.sum(0) > 0]
    row_s = tab.sum(1, keepdims=True)
    col_s = tab.sum(0, keepdims=True)
    exp = (row_s * col_s) / tab.sum()
    return float(((tab - exp) ** 2 / exp).sum())


def load_alice() -> tuple[np.ndarray, np.ndarray]:
    lines = ALICE_PATH.read_text(encoding="utf-8", errors="ignore").splitlines()[60:-360]
    clean = "".join("I" if c == "J" else c for c in "\n".join(lines).upper() if "A" <= c <= "Z")
    cnt = Counter(clean)
    tot = len(clean)
    uni = np.array([cnt.get(chr(65 + i), 0) / tot for i in range(26)], dtype=np.float64)
    bg = np.full((26, 26), 0.5, dtype=np.float64)
    for i in range(tot - 1):
        bg[ord(clean[i]) - 65, ord(clean[i + 1]) - 65] += 1.0
    # normalize over 25-letter square (exclude J=9)
    valid = [ord(c) - 65 for c in SQUARE]
    bg_logp = np.zeros((26, 26), dtype=np.float64)
    for a in valid:
        s = bg[a, valid].sum()
        for b in valid:
            bg_logp[a, b] = math.log(bg[a, b] / s)
    return uni, bg_logp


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


def eval_row_cuts(payload_ascii: np.ndarray, extra_masks: dict[str, np.ndarray]) -> dict[str, float]:
    """Extract even256 (excluding I=8 and O=14) and compute exact 16-row chi2 on cuts."""
    keep_mask = (payload_ascii != 8) & (payload_ascii != 14)
    kept_vals = payload_ascii[keep_mask]
    # Re-index kept letters compactly 0..22
    uniq = np.unique(kept_vals)
    remap = np.full(26, -1, dtype=np.int32)
    remap[uniq] = np.arange(len(uniq))
    v_all = remap[kept_vals]
    pairs_kept = np.flatnonzero(keep_mask)
    orig_rows = np.arange(len(kept_vals)) // 16 if len(kept_vals) == 256 else (np.arange(len(kept_vals)) // 16)
    res: dict[str, float] = {}
    # Note: for J1/J2, len(kept_vals) may differ slightly from 256; map each kept pos i to i // 16!
    for label, pair_pred in extra_masks.items():
        sel = pair_pred[pairs_kept]
        res[label] = chi2_homogeneity(v_all[sel], orig_rows[sel], len(uniq))
    return res


def eg_tail_len(faed_idx: np.ndarray) -> int:
    """Trailing run without 'e' (4) or 'g' (6) at end of FAED."""
    c = 0
    for v in faed_idx[::-1]:
        if v == 4 or v == 6:
            break
        c += 1
    return c


def cross_half_mi(h1: np.ndarray, h2: np.ndarray) -> float:
    """Empirical lag-0 mutual information (bits) between FAED[10:285] and FAED[295:570]."""
    tab = np.bincount(h1 * 9 + h2, minlength=81).reshape(9, 9).astype(np.float64)
    n = tab.sum()
    p_xy = tab / n
    p_x = p_xy.sum(1, keepdims=True)
    p_y = p_xy.sum(0, keepdims=True)
    nz = p_xy > 0
    return float((p_xy[nz] * np.log2(p_xy[nz] / (p_x * p_y)[nz])).sum())


def main() -> None:
    faed_str = FAED_PATH.read_text().strip()
    bifid_str = BIFID_PATH.read_text().strip()
    faed_idx = np.array([ord(c.upper()) - 65 for c in faed_str], dtype=np.int32)
    bifid_idx = bifid_decode_arr(faed_idx)
    assert "".join(chr(65 + v) for v in bifid_idx) == bifid_str

    alice_uni, alice_bg = load_alice()
    sq_idx = np.array([ord(c) - 65 for c in SQUARE], dtype=np.int32)

    pairs = np.arange(285)
    cuts = {
        "full256": pairs >= 0,
        "after_SHA": pairs >= 10,
        "after_Z": pairs >= 49,
        "afterZ_noTail": (pairs >= 49) & (pairs < 253),  # excises FAED[538:570]
        "afterZ_noTail_noDH": (pairs >= 49) & (pairs < 253) & ~((pairs >= 63) & (pairs < 112)),
    }

    # Check exact reproduction of external Exp 072 numbers
    obs_cuts = eval_row_cuts(bifid_idx[1::2], cuts)
    print("=== EXACT REPRODUCTION & DECONVOLUTION (even256 16x16 row chi2) ===")
    for k, v in obs_cuts.items():
        print(f"  {k:20s}: {v:.10f}")

    # Body metrics strictly on BIFID[20:570] (275 pairs after 10-pair BTCSEED+SHAKMODEST marker)
    def body_stats(f_arr: np.ndarray, b_arr: np.ndarray) -> dict[str, float]:
        row_res = eval_row_cuts(b_arr[1::2], cuts)
        pay275 = b_arr[21::2]
        cnt = np.bincount(pay275, minlength=26)
        n = len(pay275)
        ic_275 = float((cnt * (cnt - 1)).sum() / (n * (n - 1)))
        bg_275 = float(alice_bg[pay275[:-1], pay275[1:]].mean())
        xs = alice_uni[sq_idx]
        ys = cnt[sq_idx].astype(np.float64)
        r_275 = float(np.corrcoef(xs, ys)[0, 1])

        h1b, h2b = f_arr[10:285], f_arr[295:570]
        r1_h1 = int(np.isin(h1b, [0, 2, 4, 6]).sum())
        r1_h2 = int(np.isin(h2b, [0, 2, 4, 6]).sum())
        p1, p2 = r1_h1 / 275.0, r1_h2 / 275.0
        pp = (r1_h1 + r1_h2) / 550.0
        z_h = (p1 - p2) / math.sqrt(pp * (1 - pp) * 2 / 275.0)

        # Within-half early vs late chi2 (pairs 10..146 vs 147..284 -> 137 vs 138 chars each)
        h1_half_chi2 = chi2_homogeneity(h1b, (np.arange(275) >= 137).astype(np.int32), 9)
        h2_half_chi2 = chi2_homogeneity(h2b, (np.arange(275) >= 137).astype(np.int32), 9)

        mi_h1h2 = cross_half_mi(h1b, h2b)
        eg_t = float(eg_tail_len(f_arr))

        out = dict(row_res)
        out.update({
            "IC_275": ic_275,
            "r_eng275": r_275,
            "bg_ll275": bg_275,
            "z_half275": z_h,
            "H1_drift": h1_half_chi2,
            "H2_drift": h2_half_chi2,
            "MI_H1H2": mi_h1h2,
            "eg_tail": eg_t,
        })
        return out

    obs = body_stats(faed_idx, bifid_idx)
    print("\nObserved 275-pair body metrics:")
    for k, v in obs.items():
        print(f"  {k:20s} = {v:.6f}")

    # Precompute index structures for J1, J2, J3
    rng = np.random.default_rng(20261207)
    h1_body = faed_idx[10:285].copy()
    h2_body = faed_idx[295:570].copy()
    joint_body = np.concatenate([h1_body, h2_body])

    sel_all = bifid_idx[0::2].copy()
    pay_all = bifid_idx[1::2].copy()
    # Positions >= 10 grouped by selector value
    sel_classes = [np.flatnonzero((sel_all == c) & (pairs >= 10)) for c in (1, 2, 3, 4)]

    def gen_j1() -> tuple[np.ndarray, np.ndarray]:
        p = rng.permutation(joint_body)
        f = faed_idx.copy()
        f[10:285] = p[:275]
        f[295:570] = p[275:]
        return f, bifid_decode_arr(f)

    def gen_j2() -> tuple[np.ndarray, np.ndarray]:
        f = faed_idx.copy()
        f[10:285] = rng.permutation(h1_body)
        f[295:570] = rng.permutation(h2_body)
        return f, bifid_decode_arr(f)

    def gen_j3() -> tuple[np.ndarray, np.ndarray]:
        b = bifid_idx.copy()
        p_new = pay_all.copy()
        for pos_idx in sel_classes:
            p_new[pos_idx] = rng.permutation(p_new[pos_idx])
        b[1::2] = p_new
        f = bifid_encode_arr(b)
        return f, b

    models = [
        ("J1: Global bag + 10-pair markers", gen_j1),
        ("J2: Half bags + 10-pair markers", gen_j2),
        ("J3: Selector-class conditional + 10-pair markers", gen_j3),
    ]
    metric_names = list(obs.keys())
    one_sided_hi = {"full256", "after_SHA", "after_Z", "afterZ_noTail", "afterZ_noTail_noDH", "H1_drift", "H2_drift", "MI_H1H2", "eg_tail"}

    for mname, gfn in models:
        sims: dict[str, list[float]] = {k: [] for k in metric_names}
        for _ in range(N_MC):
            f_s, b_s = gfn()
            st = body_stats(f_s, b_s)
            for k in metric_names:
                sims[k].append(st[k])

        pvals: list[float] = []
        means: list[float] = []
        sds: list[float] = []
        for k in metric_names:
            arr = np.array(sims[k], dtype=np.float64)
            mu, sd = float(arr.mean()), float(arr.std())
            if k in one_sided_hi:
                p = float((np.sum(arr >= obs[k]) + 1) / (N_MC + 1))
            else:
                p_lo = (np.sum(arr <= obs[k]) + 1) / (N_MC + 1)
                p_hi = (np.sum(arr >= obs[k]) + 1) / (N_MC + 1)
                p = min(1.0, 2.0 * float(min(p_lo, p_hi)))
            means.append(mu)
            sds.append(sd)
            pvals.append(p)
        qvals = bh_adjust(pvals)
        bonf = 0.05 / len(metric_names)
        print(f"\n=== {mname} (MC={N_MC}, alpha_Bonf={bonf:.5f}) ===")
        print(f"  {'Metric':18s} | {'Obs':>9s} | {'Mean ± SD':>19s} | {'p_val':>8s} | {'q_BH':>8s} | Flag")
        print("  " + "-" * 78)
        for k, mu, sd, p, q in zip(metric_names, means, sds, pvals, qvals):
            flag = "BONF**" if p < bonf else ("FDR*" if q < 0.05 else "ok")
            print(f"  {k:18s} | {obs[k]:9.4f} | {mu:8.4f} ± {sd:7.4f} | {p:8.5f} | {q:8.5f} | {flag}")


if __name__ == "__main__":
    main()
