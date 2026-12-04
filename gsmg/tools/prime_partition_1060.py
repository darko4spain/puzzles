"""Round-10 verification (ChatGPT, 2026-12-01): 25-prime poster partition.

Claims: first 25 primes on the 25 marked cells (spiral order) give blue 490 /
yellow 497 / FE 73, total 1060 = 1539-479; zero-class (yellow+FE under the URL
binary classification) sum = 570 = len(FAED); FAED splits into 10 prime blocks
[11,23,29,47,61,67,73,79,83,97] with digit sums [53,...,512]; payload60's 25
bytes are NOT speech-block sums (mod-256 families); NO letter->9-class
substitution maps the selected speech blocks onto FAED even with free
within-block transposition (subset-sum exclusion, re-verified exactly here).
"""
from pathlib import Path
from itertools import combinations
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
FAED = soup[195:765]
speech = (ROOT / 'data/testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
print('speech len:', len(speech), ' speech[479:489]:', speech[479:489])

klass = (ROOT / 'work/grid14_klass.txt').read_text().split()

def spiral(n=14):
    top, bottom, left, right = 0, n - 1, 0, n - 1
    order = []
    while top <= bottom and left <= right:
        for r in range(top, bottom + 1): order.append((r, left))
        left += 1
        for c in range(left, right + 1): order.append((bottom, c))
        bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1): order.append((r, right))
            right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1): order.append((top, c))
            top += 1
    return order

order = [r * 14 + c for r, c in spiral()]
schedule = [klass[cell] for cell in order if klass[cell] in ('blue', 'yellow', 'fefe')]
assert len(schedule) == 25

def primes(n):
    out, k = [], 2
    while len(out) < n:
        if all(k % d for d in range(2, int(k ** 0.5) + 1)):
            out.append(k)
        k += 1
    return out

P25 = primes(25)
sums = {'blue': 0, 'yellow': 0, 'fefe': 0}
for col, p in zip(schedule, P25):
    sums[col] += p
print('colour prime sums:', sums, 'total', sum(sums.values()))
print('1539-479 =', 1539 - 479, '  yellow+fefe =', sums['yellow'] + sums['fefe'],
      '  len(FAED) =', len(FAED))

# blocks of speech[479:] with lengths P25, classified by schedule colour
blocks, off = [], 479
for col, p in zip(schedule, P25):
    blocks.append((col, p, off, off + p))
    off += p
print('tiling ends at', off, '(speech len', len(speech), ')')

zero_blocks = [b for b in blocks if b[0] in ('yellow', 'fefe')]
zlens = [b[1] for b in zero_blocks]
print('zero-class block lengths:', zlens, 'sum', sum(zlens))
bounds = [0]
for L in zlens:
    bounds.append(bounds[-1] + L)
print('FAED boundaries:', bounds)
dsums = [sum(ord(c) - 96 for c in FAED[bounds[i]:bounds[i+1]]) for i in range(10)]
print('FAED block digit sums:', dsums, 'total', sum(dsums))

# FE block details
fe = [b for b in blocks if b[0] == 'fefe'][0]
zi = zero_blocks.index(fe)
print('FE: speech[%d:%d] -> FAED[%d:%d] (contains FAED midpoint 285: %s)'
      % (fe[2], fe[3], bounds[zi], bounds[zi+1], bounds[zi] <= 285 < bounds[zi+1]))
print('FE speech block:', speech[fe[2]:fe[3]])
print('\nzero-class speech blocks:')
for k, b in enumerate(zero_blocks):
    print(f'  [{k}] p={b[1]:3d} speech[{b[2]}:{b[3]}]: {speech[b[2]:b[3]]}')
blue_blocks = [b for b in blocks if b[0] == 'blue']
print('\nblue speech object (490):')
blue_obj = ''.join(speech[b[2]:b[3]] for b in blue_blocks)
print(blue_obj)
zero_obj = ''.join(speech[b[2]:b[3]] for b in zero_blocks)

# payload60 -> 25 bytes; compare to speech-block sums mod 256
payload60 = 'difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea'
digits = ''.join(str(ord(c) - 96) for c in payload60)
n = int(digits)
by = n.to_bytes((n.bit_length() + 7) // 8, 'big')
print('\npayload60 int -> %d bytes: %s' % (len(by), by.hex()))
for tag, val in (('a1z26', lambda c: ord(c) - 96), ('a0z25', lambda c: ord(c) - 97),
                 ('ascii', ord), ('ASCII', lambda c: ord(c.upper()))):
    s = [sum(val(c) for c in speech[b[2]:b[3]]) % 256 for b in blocks]
    match = sum(1 for x, y in zip(s, by) if x == y)
    print(f'  {tag} block sums mod 256: {match}/25 match bytes')

# ---- exact re-verification of the 9-class subset-sum exclusion ----
# For each FAED class letter c: does ANY subset of the speech alphabet have,
# in each of the 10 zero-blocks, a letter-count total equal to FAED block c-count?
sp_blocks = [speech[b[2]:b[3]] for b in zero_blocks]
fa_blocks = [FAED[bounds[i]:bounds[i+1]] for i in range(10)]
alpha = sorted(set(''.join(sp_blocks)))
print('\nspeech-zero-blocks alphabet (%d): %s' % (len(alpha), ''.join(alpha)))
vecs = {L: tuple(blk.count(L) for blk in sp_blocks) for L in alpha}
half1, half2 = alpha[:len(alpha)//2], alpha[len(alpha)//2:]

def all_subset_sums(letters):
    table = {}
    for r in range(len(letters) + 1):
        for comb in combinations(letters, r):
            v = tuple(sum(x) for x in zip(*(vecs[L] for L in comb))) if comb else (0,)*10
            table.setdefault(v, comb)
    return table

T1 = all_subset_sums(half1)
T2 = all_subset_sums(half2)
print('MITM halves: %d x %d distinct vectors' % (len(T1), len(T2)))
for cls in 'abcdefghi':
    target = tuple(blk.count(cls) for blk in fa_blocks)
    found = None
    for v1, c1 in T1.items():
        need = tuple(t - a for t, a in zip(target, v1))
        if min(need) < 0:
            continue
        if need in T2:
            found = c1 + T2[need]
            break
    print(f'class {cls}: target {target} -> ' +
          (f'COMPATIBLE subset {found}' if found else 'no compatible subset (claim holds)'))
