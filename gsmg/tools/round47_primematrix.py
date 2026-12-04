#!/usr/bin/env python3
"""ROUND-47 — constructive prime-matrix execution on FAED.
Prereg: analysis/notes-primematrix-round47-2026-12-03.md. Stops at numerical intermediates."""
import collections, hashlib, os, random
random.seed(20261204)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MID = open(os.path.join(BASE, 'data/testnetbtc/reproduction/results/faed.txt')).read().strip()
assert hashlib.sha256(MID.encode()).hexdigest().startswith('066191b4')
D = [ord(c) - 96 for c in MID]                     # a..i -> 1..9 (o=0 convention; no o present)
LENS = [11, 23, 29, 47, 61, 67, 73, 79, 83, 97]
assert sum(LENS) == 570 and all(all(l % q for q in range(2, int(l**.5)+1)) for l in LENS)
B = [0]
for l in LENS: B.append(B[-1] + l)
PINNED = [0, 1, 2, 3, 285, 286, 287, 288]

def readings(d):
    rows = [d[B[i]:B[i+1]] for i in range(10)]
    r1a = [sum(r) for r in rows]                                   # row sums
    r1b = [sum(r[c] for r in rows if c < len(r)) for c in range(97)]   # left-aligned cols
    r1c = [sum(r[len(r)-97+c] for r in rows if len(r)-97+c >= 0) for c in range(97)]
    r2a = [d[k] + d[285+k] for k in range(285)]                    # 2x285 column sums
    r2b = [sum(d[:285]), sum(d[285:])]                             # half row sums
    r3d = [r1a[i+1] - r1a[i] for i in range(9)]                    # rowsum diffs
    return rows, r1a, r1b, r1c, r2a, r2b, r3d

rows, r1a, r1b, r1c, r2a, r2b, r3d = readings(D)
print('R1 ragged prime-matrix (rows=blocks):')
print('  row sums r1a =', r1a, ' total', sum(r1a))
print('  r1a primes?  =', [all(x % q for q in range(2, int(x**.5)+1)) and x > 1 for x in r1a])
print('  col sums L-aligned: first 15 =', r1b[:15], ' total', sum(r1b))
print('  col sums R-aligned: last 15  =', r1c[-15:], ' total', sum(r1c))
print('R2 half matrix 2x285: row sums =', r2b, ' (sum', sum(r2b), ')')
c2 = collections.Counter(r2a)
print('  col-sum histogram (2..18):', [c2.get(v, 0) for v in range(2, 19)])
print('R3 rowsum diffs =', r3d)

# ---------------- prediction test ----------------
T = {7, 15, 16, 23, 25, 60, 73, 83, 84, 91, 169, 479, 484, 490, 497, 963, 1060, 1225}
def match_count(r1a, r1b, r1c, r2a, r2b, r3d):
    m = 0
    for lst in (r1a, r1b, r1c, r2b, r3d):
        m += sum(1 for v in lst if v in T)
    m += sum(1 for v in set(r2a) if v in T)        # r2a values range 2..18: set to avoid mass-count
    for tot in (sum(r1a), sum(r2b)):
        if tot in T: m += 1
    return m
def detail(r1a, r1b, r1c, r2a, r2b, r3d):
    out = {}
    out['r1a'] = [v for v in r1a if v in T]
    out['r1b'] = [v for v in r1b if v in T]
    out['r1c'] = [v for v in r1c if v in T]
    out['r2b'] = [v for v in r2b if v in T]
    out['r3d'] = [v for v in r3d if v in T]
    out['r2a-vals'] = sorted(set(r2a) & T)
    return out
M_real = match_count(r1a, r1b, r1c, r2a, r2b, r3d)
print('\nPrediction test: frozen target hits M_real =', M_real, detail(r1a, r1b, r1c, r2a, r2b, r3d))

free_idx = [i for i in range(570) if i not in PINNED]
free_letters = [D[i] for i in free_idx]
ge = 0; dist = collections.Counter()
for _ in range(2000):
    random.shuffle(free_letters)
    d = D[:]
    for i, v in zip(free_idx, free_letters): d[i] = v
    _, a, b, c, e, f, g = readings(d)
    m = match_count(a, b, c, e, f, g)
    dist[m] += 1
    if m >= M_real: ge += 1
print('Controls (2000 shuffles, 8 pinned fixed, histogram preserved): '
      'M dist =', dict(sorted(dist.items())), ' P(M>=%d) = %.4f' % (M_real, ge / 2000))

# ---------------- zeroing audit (textual, decided in prereg) ----------------
print('\nZeroing audit: creator instructions on record: C-25 "zeroed out" (another-door thread);'
      '\n  primes "required to proceed"; soup o=0; Roses "Yellow has a number and so does Blue";'
      '\n  label yellowblueprimes. None names FAED values/positions to zero: the colour/parity'
      '\n  machinery specifies the PARTITION (zero-class blocks), not elements within FAED.'
      '\n  => ZEROING: UNRESOLVED (no rule applied, per prereg).')
print('DONE')
