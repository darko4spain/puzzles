#!/usr/bin/env python3
"""Round 72 (Track D) — Challenge the BTCSEED Assumption.

Tests whether FAED's Bifid decode (after the 7-char 'BTCSEED' header + P[7]='D')
is better explained by:
  - Planted-marker models (M0, M1, M2: FAED generated independently, 8 slots
    set/constrained to force 'faed'/'aied' -> 'BTCSEED', then full-period Bifid)
  - Forward constrained-English Bifid models (M3: English unigrams from Alice;
    M4: sequential running English characters from Alice)

All 11 metrics are evaluated strictly on the UNPATCHED BODY (FAED[4:285] + FAED[289:570],
BIFID[8:570]) to prevent header contamination, with Bonferroni and Benjamini-Hochberg
FDR multiple-testing corrections across all 11 pre-specified tests.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAED_PATH = ROOT / "data/testnetbtc/reproduction/results/faed.txt"
BIFID_PATH = ROOT / "data/testnetbtc/reproduction/results/bifid_full.txt"
ALICE_PATH = ROOT / "data/external/alice/alice11.txt"

SQUARE = "DBIFHCEGAKLMNOPQRSTUVWXYZ"
POS = {ch: divmod(i, 5) for i, ch in enumerate(SQUARE)}
GRID = [list(SQUARE[r * 5 : (r + 1) * 5]) for r in range(5)]
ALLOWED = "abcdefghi"
ALLOWED_SET = set(ALLOWED)
EVEN_CLASSES = ("D", "B", "C", "E")
EXP_WEIGHTS = {"a": 1, "b": 1, "c": 1, "d": 2, "e": 2, "f": 2, "g": 3, "h": 3, "i": 3}
COL2_SET = {GRID[r][2] for r in range(5)}  # {I, G, N, S, X}
R1_SET = {"a", "c", "e", "g"}


def bifid_encrypt_full(plaintext: str) -> str:
    rows = [POS[ch][0] for ch in plaintext]
    cols = [POS[ch][1] for ch in plaintext]
    stream = rows + cols
    return "".join(GRID[stream[2 * i]][stream[2 * i + 1]] for i in range(len(plaintext))).lower()


def bifid_decrypt_full(ciphertext: str) -> str:
    n = len(ciphertext)
    stream: list[int] = []
    for ch in ciphertext.upper():
        r, c = POS[ch]
        stream.append(r)
        stream.append(c)
    rows, cols = stream[:n], stream[n:]
    return "".join(GRID[rows[i]][cols[i]] for i in range(n))


def admissible_odd(even_ch: str) -> list[str]:
    er, ec = POS[even_ch]
    out = []
    for ch in SQUARE:
        orow, ocol = POS[ch]
        if GRID[er][orow].lower() in ALLOWED_SET and GRID[ec][ocol].lower() in ALLOWED_SET:
            out.append(ch)
    return out


ADMISSIBLE = {ch: admissible_odd(ch) for ch in EVEN_CLASSES}


def load_alice_corpus() -> tuple[str, dict[str, float], dict[tuple[str, str], float]]:
    lines = ALICE_PATH.read_text(encoding="utf-8", errors="ignore").splitlines()
    body = "\n".join(lines[60:-360])
    clean = "".join("I" if ch == "J" else ch for ch in body.upper() if "A" <= ch <= "Z")
    cnt = Counter(clean)
    tot = len(clean)
    uni = {ch: cnt[ch] / tot for ch in SQUARE}

    bg_cnt = Counter((clean[i], clean[i + 1]) for i in range(tot - 1))
    row_tot = {a: sum(bg_cnt[(a, b)] for b in SQUARE) + 0.5 * 25 for a in SQUARE}
    bg_logp = {
        (a, b): math.log((bg_cnt[(a, b)] + 0.5) / row_tot[a])
        for a in SQUARE
        for b in SQUARE
    }
    return clean, uni, bg_logp


def compute_body_metrics(
    faed: str,
    alice_uni: dict[str, float],
    bg_logp: dict[tuple[str, str], float],
) -> dict[str, float]:
    bif = bifid_decrypt_full(faed)
    h1_body = faed[4:285]
    h2_body = faed[289:570]
    body_faed = h1_body + h2_body  # 562 chars
    odd = bif[9::2]  # 281 chars
    ev = bif[8::2]  # 281 chars

    # 1. IC_odd
    n_odd = len(odd)
    c_odd = Counter(odd)
    ic_odd = sum(v * (v - 1) for v in c_odd.values()) / (n_odd * (n_odd - 1))

    # 2. Pearson r(odd, Alice English 25-letter)
    xs = [alice_uni[k] for k in SQUARE]
    ys = [c_odd[k] for k in SQUARE]
    mx, my = sum(xs) / 25.0, sum(ys) / 25.0
    denom = math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
    r_eng = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / denom if denom > 0 else 0.0

    # 3. Mean odd-bigram log-prob
    odd_bigram_ll = sum(bg_logp[(odd[i], odd[i + 1])] for i in range(n_odd - 1)) / (n_odd - 1)

    # 4. Col-2 fraction in odd channel ({I,G,N,S,X})
    col2_frac = sum(1 for ch in odd if ch in COL2_SET) / n_odd

    # 5. Body chi2 across {a..i}
    c_faed = Counter(body_faed)
    exp_cnt = len(body_faed) / 9.0
    faed_chi2 = sum((c_faed[ch] - exp_cnt) ** 2 / exp_cnt for ch in ALLOWED)

    # 6. Total expansion area (full 570)
    exp_area = float(sum(EXP_WEIGHTS[ch] for ch in faed))

    # 7. z_half on unpatched body halves (281 vs 281)
    h1_r1 = sum(1 for ch in h1_body if ch in R1_SET)
    h2_r1 = sum(1 for ch in h2_body if ch in R1_SET)
    p1, p2 = h1_r1 / 281.0, h2_r1 / 281.0
    pp = (h1_r1 + h2_r1) / 562.0
    se = math.sqrt(pp * (1 - pp) * (2.0 / 281.0)) if 0 < pp < 1 else 1.0
    z_half = (p1 - p2) / se

    # 8. H2_h - H1_h in body
    h_diff = float(sum(1 for ch in h2_body if ch == "h") - sum(1 for ch in h1_body if ch == "h"))

    # 9. Adjacent repeats inside body halves
    adj_rep = float(
        sum(1 for i in range(len(h1_body) - 1) if h1_body[i] == h1_body[i + 1])
        + sum(1 for i in range(len(h2_body) - 1) if h2_body[i] == h2_body[i + 1])
    )

    # 10. Trailing e/g-free run length in body H2
    eg_tail = 0
    for ch in reversed(h2_body):
        if ch in ("e", "g"):
            break
        eg_tail += 1

    # 11. Lag-1 autocorrelation of even channel row-1 bits (P[2k] in {C,E})
    bits = [1.0 if ch in ("C", "E") else 0.0 for ch in ev]
    mb = sum(bits) / len(bits)
    num = sum((bits[i] - mb) * (bits[i + 1] - mb) for i in range(len(bits) - 1))
    den = sum((b - mb) ** 2 for b in bits)
    ev_autocorr = num / den if den > 0 else 0.0

    return {
        "IC_odd": ic_odd,
        "r_eng": r_eng,
        "odd_bg_ll": odd_bigram_ll,
        "col2_frac": col2_frac,
        "faed_chi2": faed_chi2,
        "exp_area": exp_area,
        "z_half": z_half,
        "h_diff": h_diff,
        "adj_rep": adj_rep,
        "eg_tail": float(eg_tail),
        "ev_autocorr": ev_autocorr,
    }


def bh_adjust(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    prev = 1.0
    for rank_rev, idx in enumerate(reversed(order)):
        rank = m - rank_rev
        val = min(prev, pvals[idx] * m / rank)
        adj[idx] = val
        prev = val
    return adj


def main() -> None:
    real_faed = FAED_PATH.read_text().strip()
    alice_clean, alice_uni, bg_logp = load_alice_corpus()
    print(f"Alice corpus length: {len(alice_clean)} chars (25-letter square)")

    obs = compute_body_metrics(real_faed, alice_uni, bg_logp)
    h1_pool = list(real_faed[4:285])
    h2_pool = list(real_faed[289:570])
    body_pool = h1_pool + h2_pool

    rng = random.Random(72072)
    n_rep = 2000

    def sim_m0() -> str:
        s = rng.choices(ALLOWED, k=570)
        s[0:4] = list("faed")
        s[285:289] = list("aied")
        return "".join(s)

    def sim_m1() -> str:
        p = body_pool[:]
        rng.shuffle(p)
        return "faed" + "".join(p[:281]) + "aied" + "".join(p[281:])

    def sim_m2() -> str:
        p1, p2 = h1_pool[:], h2_pool[:]
        rng.shuffle(p1)
        rng.shuffle(p2)
        return "faed" + "".join(p1) + "aied" + "".join(p2)

    def sim_m3() -> str:
        pairs = [("B", "T"), ("C", "S"), ("E", "E"), ("D", "D")]
        for _ in range(281):
            ev = rng.choice(EVEN_CLASSES)
            opts = ADMISSIBLE[ev]
            w = [alice_uni[ch] for ch in opts]
            pairs.append((ev, rng.choices(opts, weights=w, k=1)[0]))
        return bifid_encrypt_full("".join(a + b for a, b in pairs))

    n_alice = len(alice_clean)

    def sim_m4() -> str:
        pairs = [("B", "T"), ("C", "S"), ("E", "E"), ("D", "D")]
        pos = rng.randrange(0, n_alice - 5000)
        for _ in range(281):
            ev = rng.choice(EVEN_CLASSES)
            adm = set(ADMISSIBLE[ev])
            while alice_clean[pos] not in adm:
                pos = (pos + 1) % n_alice
            pairs.append((ev, alice_clean[pos]))
            pos = (pos + 1) % n_alice
        return bifid_encrypt_full("".join(a + b for a, b in pairs))

    models = [
        ("M0: Uniform {a..i} + 8c BTCSEED", 0, sim_m0),
        ("M1: Global FAED multiset + 8c patch", 8, sim_m1),
        ("M2: Half-specific FAED + 8c patch", 16, sim_m2),
        ("M3: Forward Bifid(Alice unigram)", 0, sim_m3),
        ("M4: Forward Bifid(Alice running)", 0, sim_m4),
    ]

    metrics = list(obs.keys())
    print("\nObserved UNPATCHED BODY metrics:")
    for k, v in obs.items():
        print(f"  {k:12s} = {v:.5f}")

    for name, df_fit, gen_fn in models:
        sims = [compute_body_metrics(gen_fn(), alice_uni, bg_logp) for _ in range(n_rep)]
        pvals: list[float] = []
        means: list[float] = []
        sds: list[float] = []
        for k in metrics:
            vals = [s[k] for s in sims]
            mu = sum(vals) / n_rep
            sd = math.sqrt(sum((v - mu) ** 2 for v in vals) / n_rep)
            # two-sided MC p centered at mean
            p_lo = (sum(1 for v in vals if v <= obs[k]) + 1) / (n_rep + 1)
            p_hi = (sum(1 for v in vals if v >= obs[k]) + 1) / (n_rep + 1)
            p_two = min(1.0, 2.0 * min(p_lo, p_hi))
            means.append(mu)
            sds.append(sd)
            pvals.append(p_two)
        qvals = bh_adjust(pvals)
        bonf_rej = sum(1 for p in pvals if p < 0.05 / len(metrics))
        fdr_rej = sum(1 for q in qvals if q < 0.05)

        print(f"\n=== {name} (fitted_params={df_fit}, MC={n_rep}) | Bonf_rej={bonf_rej}/11, FDR_rej={fdr_rej}/11 ===")
        print(f"  {'Metric':12s} | {'Obs':>9s} | {'Mean ± SD':>19s} | {'p_two':>8s} | {'q_BH':>8s} | {'Flag'}")
        print("  " + "-" * 74)
        for k, mu, sd, p, q in zip(metrics, means, sds, pvals, qvals):
            flag = "BONF**" if p < 0.05 / len(metrics) else ("FDR*" if q < 0.05 else "ok")
            print(f"  {k:12s} | {obs[k]:9.4f} | {mu:8.4f} ± {sd:7.4f} | {p:8.5f} | {q:8.5f} | {flag}")


if __name__ == "__main__":
    main()
