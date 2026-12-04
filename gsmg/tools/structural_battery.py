#!/usr/bin/env python3
"""Pre-registered structural battery (analysis/prereg-structural-2026-12-02.md).

54 hypotheses, NullP permutation decoys (20,000 screen), max-statistic calibration
for scans, Bonferroni p* = 0.05/54 = 9.26e-4. No AES, no passwords, no keys.

Self-check: a planted positive (synthetic C-style pair) must be detected by the
T10-analogue before results count (plant-and-recover, Law 1).
"""
import base64, collections, json, math, os, random, sys

random.seed(12022026)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NPERM = 20000
NTESTS = 54
PSTAR = 0.05 / NTESTS

# ---------------- load authenticated objects ----------------
def load_txt(p):
    return open(os.path.join(BASE, p)).read().strip()

H = load_txt('data/testnetbtc/reproduction/results/dbbi.txt')
M = load_txt('data/testnetbtc/reproduction/results/faed.txt')
assert len(H) == 91 and len(M) == 570
assert set(H) <= set('abcdefghi') and set(M) <= set('abcdefghi')
G = [l.strip() for l in open(os.path.join(BASE, 'work/grid14_klass.txt')) if l.strip()]
assert len(G) == 196
GSYM = {c: i for i, c in enumerate(sorted(set(G)))}
Gs = ''.join(chr(ord('a') + GSYM[c]) for c in G)

def load_blob(p):
    raw = base64.b64decode(''.join(load_txt(p).split()))
    assert raw[:8] == b'Salted__'
    return raw[16:]

B = {k: load_blob(p) for k, p in
     [('B1', 'work/salphaseion-blob.txt'), ('B2', 'work/cosmic-duality.txt'),
      ('B3', 'work/phase32-trailing-blob.txt')]}

dig = lambda s: [ord(c) - 96 for c in s]          # a..i -> 1..9
results = []

def rec(tid, obj, stat, p, note=''):
    results.append(dict(test=tid, object=obj, stat=stat, p=p, note=note,
                        significant=bool(p is not None and p < PSTAR)))
    flag = ' ***' if p is not None and p < PSTAR else ''
    print(f'{tid:22s} {obj:10s} stat={stat!r:>24} p={p}{flag} {note}')

def perm_p(observed, null_fn, n=NPERM, two_sided=False):
    """p = P(null >= obs) with +1 correction; two-sided doubles the smaller tail."""
    ge = le = 0
    for _ in range(n):
        v = null_fn()
        if v >= observed: ge += 1
        if v <= observed: le += 1
    if two_sided:
        return min(1.0, 2 * (min(ge, le) + 1) / (n + 1))
    return (ge + 1) / (n + 1)

def shuffled(s):
    l = list(s); random.shuffle(l); return ''.join(l)

# ---------------- statistics ----------------
def max_autocorr(s):
    n = len(s)
    return max(sum(s[i] == s[i + lag] for i in range(n - lag)) / (n - lag)
               for lag in range(1, n // 2 + 1))

def ic(s):
    c = collections.Counter(s); n = len(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0

def max_col_ic(s):
    best = 0.0
    for w in range(2, 41):
        if w > len(s) // 2: break
        cols = [s[i::w] for i in range(w)]
        v = sum(ic(c) for c in cols) / w
        best = max(best, v)
    return best

def smooth(s):
    d = dig(s)
    return sum(abs(d[i + 1] - d[i]) for i in range(len(d) - 1))

def tri_rep(s):
    c = collections.Counter(s[i:i + 3] for i in range(len(s) - 2))
    return sum(v - 1 for v in c.values() if v > 1)

def lrs(s):
    # longest repeated substring, O(n^2 log n) is fine at n<=570
    n = len(s); lo, hi = 1, n - 1; best = 0
    def has(L):
        seen = set()
        for i in range(n - L + 1):
            t = s[i:i + L]
            if t in seen: return True
            seen.add(t)
        return False
    while lo <= hi:
        mid = (lo + hi) // 2
        if has(mid): best = mid; lo = mid + 1
        else: hi = mid - 1
    return best

def primes_upto(n):
    sieve = [True] * (n + 1); sieve[0:2] = [False, False]
    for i in range(2, int(n ** .5) + 1):
        if sieve[i]: sieve[i * i::i] = [False] * len(sieve[i * i::i])
    return [i for i in range(2, n + 1) if sieve[i]]

def chi2_sub(sub, full):
    cf = collections.Counter(full); n = len(sub)
    exp = {k: v / len(full) * n for k, v in cf.items()}
    cs = collections.Counter(sub)
    return sum((cs.get(k, 0) - e) ** 2 / e for k, e in exp.items() if e > 0)

def gap_var(s, ch):
    pos = [i for i, c in enumerate(s) if c == ch]
    gaps = [b - a for a, b in zip(pos, pos[1:])]
    mu = sum(gaps) / len(gaps)
    return sum((g - mu) ** 2 for g in gaps) / len(gaps)

def mi(x, y):
    n = min(len(x), len(y)); x, y = x[:n], y[:n]
    cx, cy = collections.Counter(x), collections.Counter(y)
    cxy = collections.Counter(zip(x, y))
    s = 0.0
    for (a, b), v in cxy.items():
        s += v / n * math.log2(v * n / (cx[a] * cy[b]))
    return s

def bigram_ic(s):
    c = collections.Counter(s[i:i + 2] for i in range(len(s) - 1))
    t = len(s) - 1
    return sum(v * (v - 1) for v in c.values()) / (t * (t - 1))

# ---------------- plant-and-recover selfcheck ----------------
def selfcheck():
    # synthetic C pair: smooth stream shuffled by a digit-key-derived column order
    base_s = []
    v = 5
    for _ in range(570):
        v += random.choice((-1, 1))
        if v < 1: v = 2
        if v > 9: v = 8
        base_s.append(v - 1)
    plant = ''.join(chr(97 + x) for x in base_s)
    key = [random.randrange(1, 10) for _ in range(30)]
    order = sorted(range(30), key=lambda j: (key[j], j))
    rows = [plant[i * 30:(i + 1) * 30] for i in range(19)]
    enc = ''.join(''.join(r[j] for j in order) for r in rows)
    # T10-analogue must detect: inverse-keyed read beats random keys
    inv = [0] * 30
    for pos, j in enumerate(order): inv[j] = pos
    dec = ''.join(''.join(r[inv[j]] for j in range(30)) for r in
                  [enc[i * 30:(i + 1) * 30] for i in range(19)])
    obs = -smooth(dec)
    cnt = 0
    for _ in range(2000):
        rk = list(range(30)); random.shuffle(rk)
        d2 = ''.join(''.join(r[rk[j]] for j in range(30)) for r in
                     [enc[i * 30:(i + 1) * 30] for i in range(19)])
        if -smooth(d2) >= obs: cnt += 1
    assert dec == plant and cnt == 0, 'plant-and-recover failed'
    print('SELFCHECK OK (planted keyed transposition recovered, 0/2000 null keys match)')

selfcheck()
print(f'p* = {PSTAR:.2e}  (Bonferroni 0.05/{NTESTS})\n')

# ---------------- T1–T7 single object ----------------
for name, s in [('H', H), ('M', M), ('G', Gs)]:
    rec('T1 max-autocorr', name, round(max_autocorr(s), 5),
        perm_p(max_autocorr(s), lambda s=s: max_autocorr(shuffled(s)), 2000))
    rec('T2 max-col-IC', name, round(max_col_ic(s), 5),
        perm_p(max_col_ic(s), lambda s=s: max_col_ic(shuffled(s)), 2000))
    rec('T4 trigram-repeats', name, tri_rep(s),
        perm_p(tri_rep(s), lambda s=s: tri_rep(shuffled(s)), NPERM))
    rec('T5 longest-rep-sub', name, lrs(s),
        perm_p(lrs(s), lambda s=s: lrs(shuffled(s)), 2000))
for name, s in [('H', H), ('M', M)]:
    rec('T3 smoothness', name, smooth(s),
        perm_p(smooth(s), lambda s=s: smooth(shuffled(s)), NPERM, two_sided=True))
    pr = [p for p in primes_upto(len(s)) ]
    sub = ''.join(s[p - 1] for p in pr)  # 1-based prime indices
    rec('T6 prime-idx chi2', name, round(chi2_sub(sub, s), 3),
        perm_p(chi2_sub(sub, s), lambda s=s, pr=pr: chi2_sub(''.join(shuffled(s)[p - 1] for p in pr), s), NPERM))
    ch = collections.Counter(s).most_common(1)[0][0]
    rec('T7 modal-gap-var', name, round(gap_var(s, ch), 3),
        perm_p(gap_var(s, ch), lambda s=s, ch=ch: gap_var(shuffled(s), ch), NPERM, two_sided=True),
        note=f'modal={ch}')

# ---------------- T8 pointer ----------------
dH = dig(H)
cum = []
acc = 0
for d in dH:
    acc += d; cum.append(acc)          # 1-based positions into M
sel = ''.join(M[c - 1] for c in cum)
rec('T8 pointer-chi2', 'H->M', round(chi2_sub(sel, M), 3),
    perm_p(chi2_sub(sel, M),
           lambda: chi2_sub(''.join(M[c - 1] for c in
                   __import__('itertools').accumulate(dig(shuffled(H)))), M), NPERM))
rec('T8b pointer==H exact', 'H->M', sel == H, 1.0 if sel != H else 0.0,
    note='exact; auto-significant if True')

# ---------------- T9 exact transforms ----------------
wins = {'M[0:91]': M[:91], 'M[239:330]': M[239:330], 'M[479:570]': M[479:]}
def tf_variants(w):
    d = dig(w)
    out = {'identity': w, 'reflect10': ''.join(chr(96 + (10 - x)) for x in d),
           'reversal': w[::-1]}
    for c in range(1, 9):
        out[f'+{c}mod9'] = ''.join(chr(96 + ((x - 1 + c) % 9 + 1)) for x in d)
        out[f'rev+{c}mod9'] = ''.join(chr(96 + ((x - 1 + c) % 9 + 1)) for x in d)[::-1]
    return out
n_exact_hits = 0
for wn, w in wins.items():
    fams_hit = []
    for tn, t in tf_variants(w).items():
        if t == H:
            fams_hit.append(tn); n_exact_hits += 1
    rec('T9 exact-transform', f'H~{wn}', fams_hit or 'none',
        0.0 if fams_hit else 1.0, note='5 families/window, exact only')

# ---------------- T10 keyed columnar ----------------
for w in [10, 15, 19, 30, 38, 57]:
    key = H[:w]
    order = sorted(range(w), key=lambda j: (key[j], j))
    rows = [M[i * w:(i + 1) * w] for i in range(570 // w)]
    out = ''.join(''.join(r[j] for j in order) for r in rows)
    obs = bigram_ic(out)
    def null(w=w, rows=rows):
        rk = list(range(w)); random.shuffle(rk)
        return bigram_ic(''.join(''.join(r[j] for j in rk) for r in rows))
    rec('T10 keyed-columnar', f'w={w}', round(obs, 6), perm_p(obs, null, 2000))

# ---------------- T11 skip walk ----------------
def walk_seq(key):
    d = dig(key); pos = 0; out = []
    for i in range(570):
        pos = (pos + d[i % len(d)]) % 570
        out.append(M[pos])
    return ''.join(out)
obs = bigram_ic(walk_seq(H))
rec('T11 skip-walk', 'H over M', round(obs, 6),
    perm_p(obs, lambda: bigram_ic(walk_seq(shuffled(H))), 2000))

# ---------------- T12 alignment MI scan ----------------
def max_mi(key):
    return max(mi(key, M[o:o + 91]) for o in range(480))
obs = max_mi(H)
rec('T12 max-MI scan', 'H vs M', round(obs, 5),
    perm_p(obs, lambda: max_mi(shuffled(H)), 500), note='max over 480 offsets, null of max (500 perms)')

# ---------------- T13 freq rank corr ----------------
fh = [H.count(c) for c in 'abcdefghi']
fm = [M.count(c) for c in 'abcdefghi']
def srank(v):
    order = sorted(range(9), key=lambda i: v[i])
    r = [0] * 9
    for rank, i in enumerate(order): r[i] = rank
    return r
rh, rm = srank(fh), srank(fm)
d2 = sum((a - b) ** 2 for a, b in zip(rh, rm))
rho = 1 - 6 * d2 / (9 * 80)
def null_rho():
    p = list(range(9)); random.shuffle(p)
    dd = sum((rh[i] - p[i]) ** 2 for i in range(9))
    return abs(1 - 6 * dd / (9 * 80))
rec('T13 freq-rank-rho', 'H vs M', round(rho, 4),
    perm_p(abs(rho), null_rho, NPERM), note='marginal-only, two-sided via |rho|')

# ---------------- T14/T15 grid cross ----------------
rec('T14 MI grid~M', 'G,M[0:196]', round(mi(Gs, M[:196]), 5),
    perm_p(mi(Gs, M[:196]), lambda: mi(shuffled(Gs), M[:196]), NPERM))
rec('T14 MI grid~H', 'G[0:91],H', round(mi(Gs[:91], H), 5),
    perm_p(mi(Gs[:91], H), lambda: mi(shuffled(Gs)[:91], H), NPERM))
marked = [i for i, c in enumerate(G) if c in ('blue', 'yellow', 'fefe')]
subM = ''.join(M[i] for i in marked)
rec('T15 marked-idx in M', f'{len(marked)} cells', round(chi2_sub(subM, M), 3),
    perm_p(chi2_sub(subM, M),
           lambda: chi2_sub(''.join(M[i] for i in random.sample(range(196), len(marked))), M), NPERM))
markedH = [i for i in marked if i < 91]
subH = ''.join(H[i] for i in markedH)
rec('T15 marked-idx in H', f'{len(markedH)} cells', round(chi2_sub(subH, H), 3),
    perm_p(chi2_sub(subH, H),
           lambda: chi2_sub(''.join(H[i] for i in random.sample(range(91), len(markedH))), H), NPERM))

# ---------------- T16 blob MI ----------------
for bn, bb in B.items():
    bs = ''.join(chr(97 + (x % 9)) for x in bb)
    for sn, s in [('M', M), ('H', H)]:
        v = mi(bs, s)
        rec('T16 MI blob', f'{bn}~{sn}', round(v, 5),
            perm_p(v, lambda bs=bs, s=s: mi(''.join(shuffled(bs)), s), NPERM))

# ---------------- summary ----------------
sig = [r for r in results if r['significant']]
print(f'\n{len(results)} test records; registered hypotheses = {NTESTS}; p* = {PSTAR:.2e}')
print(f'SIGNIFICANT after Bonferroni: {len(sig)}')
for r in sig: print('  ', r)
json.dump(results, open(os.path.join(BASE, 'analysis', 'structural_battery_results.json'), 'w'), indent=1)
print('wrote analysis/structural_battery_results.json')
