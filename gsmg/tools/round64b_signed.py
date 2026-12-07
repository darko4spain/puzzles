#!/usr/bin/env python3
"""ROUND-64b — signed arithmetic as the meaning of yellowblueprimes + matrixsumlist.

Builds on Codex's signed prime walk (analysis/prime-balance-and-btcseed.md): URL bytes
get primes 2..89 signed by marker colour (blue +, yellow -); prefix balance 163
self-locates FE; the 83-parse/serial classification is selected by the 563 BTCSEED body.

Codex already password-tested (SKIP SET, regenerated exactly):
  - balance lists for {bare, neutral, FE-blue, FE-yellow} label strings x {'', ',', ' '}
  - balance-indexed extractions into speech/FAED/Bifid (base 0/1, in-range only)
  - UNSIGNED mask row/col sums {BYF, YF, BF, B, Y} x {'', ',', ' '}

NEW here:
  P1 structural: truly SIGNED (+/-) row/col sums + cumulative sums of the poster prime
     matrix (serial & per-byte), signed DBBI-board sums, the per-byte walk, a 192-bit
     URL walk (yinyang = zero crossings?), trajectory readout (balances as positions),
     canonical-constant scan, and exact subset-sum nulls for balance identities.
  P2 oracle: serializations of the signed objects (minus-sign/abs/neg-zeroed/pos-only/
     neg-only), mod-26 letters, trajectory strings, and signed-index extractions into
     FAED / speech / body563 / DBBI.

Selftests: Codex's published balances (163 after 20 bytes; 236,157,74,163 loop; final 66),
totals 66/66 serial and 151 per-byte, and the skip-set regeneration must match
prime_balance.py conventions (B=+1, Y=-1, F=0 for 'neutral').
"""
import math
from itertools import accumulate
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'work'

def isprime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))

def first_primes(n):
    out, k = [], 2
    while len(out) < n:
        if isprime(k): out.append(k)
        k += 1
    return out

def spiral(n=14):
    r = c = 0; dr, dc = 1, 0; seen = set()
    for _ in range(n * n):
        yield r, c; seen.add((r, c))
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n) or (nr, nc) in seen: dr, dc = -dc, dr
        r, c = r + dr, c + dc

# ---------------------------------------------------------------- sources
BLACK, WHITE, BLUE, YELLOW, FE = (0,0,0), (255,255,255), (63,72,204), (255,242,0), (254,254,254)
img = Image.open(ROOT / 'data/repo-full/puzzle.png').convert('RGB'); W = 1047
SP = list(spiral())
grid = {}
for r in range(14):
    for c in range(14):
        grid[r, c] = max(img.crop((75*c, 75*r, min(75*c+75, W), min(75*r+75, W))).getcolors())[1]
URL = b'gsmg.io/theseedisplanted'
BITS = ''.join(f'{b:08b}' for b in URL) + '0000'
mk = [(s, r, c, grid[r, c]) for s, (r, c) in enumerate(SP) if grid[r, c] in (BLUE, YELLOW, FE)]
P25, P24, P192 = first_primes(25), first_primes(24), first_primes(192)

joined = (WORK / 'salphaseion-joined.txt').read_text().strip()
i1 = joined.index('abbabbababbaaaab')
DBBI = joined[:i1]; rest = joined[i1+104:]; FAED = rest[:rest.index('z')]
SPEECH = (ROOT / 'data/testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
BIFID = (ROOT / 'data/testnetbtc/reproduction/results/bifid_full.txt').read_text().strip().lower()
BODY = BIFID[7:]
assert len(DBBI) == 91 and len(FAED) == 570 and len(SPEECH) == 1539 and len(BODY) == 563
A1 = {c: i+1 for i, c in enumerate('abcdefghi')}

# label strings (Codex conventions)
labels25 = ''.join({BLUE: 'B', YELLOW: 'Y', FE: 'F'}[k] for s, r, c, k in mk)   # 25 chars
assert labels25.count('F') == 1 and len(labels25) == 25
# per-byte: 24 bytes; byte colour = blue iff any of its special cells is blue-channel blue
by_byte = {}
for s, r, c, k in mk: by_byte.setdefault(s // 8, []).append((s, r, c, k))
labels24 = ''.join('B' if any(k in (BLUE, FE) for *_, k in by_byte[b]) else 'Y' for b in range(24))

def balances(colors, primes):
    return list(accumulate(p * {'B': 1, 'Y': -1, 'F': 0}[c] for p, c in zip(primes, colors)))

# ---------------------------------------------------------------- P1 structural
print('== P1: walks ==')
W25 = balances(labels25.replace('F', 'B'), P25)
assert W25[19] == 163 and W25[20:] == [236, 157, 74, 163, 66], W25
W24 = balances(labels24, P24)
assert W24[19] == 163 and W24[-1] == 151, W24
print(f'serial walk (FE=B): {W25}')
print(f'per-byte walk     : {W24}')

# signed poster matrices
def signed_mat(markers, primes, lab):
    M = [[0]*14 for _ in range(14)]
    for p, (s, r, c, k), L in zip(primes, markers, lab):
        M[r][c] = p if L == 'B' else -p
    return M
MS = signed_mat(mk, P25, labels25.replace('F', 'B'))
# per-byte: weight on the byte's regular marker cell
pbcells = [next(x for x in by_byte[b] if x[0] % 8 == 7) for b in range(24)]
MP = signed_mat(pbcells, P24, labels24)
def rc(M): return [sum(M[r]) for r in range(14)], [sum(M[r][c] for r in range(14)) for c in range(14)]
SR, SC = rc(MS); PR, PC = rc(MP)
assert sum(SR) == sum(SC) == 66 and sum(PR) == sum(PC) == 151
print(f'serial signed rows {SR}\nserial signed cols {SC}')
print(f'perbyte signed rows {PR}\nperbyte signed cols {PC}')
print(f'serial row cumsums {list(accumulate(SR))}\nserial col cumsums {list(accumulate(SC))}')

# DBBI 84-parse signed boards (b=+prime / be=-prime, and the community polarity)
def dbbi_parses(s):
    out = []
    def rec(pos, cell, toks):
        if pos == len(s): out.append(list(toks)); return
        if isprime(cell):
            if s.startswith('be', pos): toks.append('be'); rec(pos+2, cell+1, toks); toks.pop()
            if s[pos] == 'b': toks.append('b'); rec(pos+1, cell+1, toks); toks.pop()
        else:
            toks.append(s[pos]); rec(pos+1, cell+1, toks); toks.pop()
    rec(0, 1, [])
    return out
P84 = next(p for p in dbbi_parses(DBBI) if len(p) == 84)
def dbbi_signed(bsign):
    return [ (i if P84[i-1] == ('b' if bsign > 0 else 'be') else -i) * 1 if isprime(i)
             else A1[P84[i-1]] for i in range(1, 85) ]
DS_bplus = dbbi_signed(+1)   # b=+slot, be=-slot
DS_bminus = dbbi_signed(-1)  # community polarity: b=-slot, be=+slot
def board(vals, r, c): return [vals[i*c:(i+1)*c] for i in range(r)]
def rcb(M): return [sum(r) for r in M], [sum(c) for c in zip(*M)]
D1r, D1c = rcb(board(DS_bplus, 6, 14)); D2r, D2c = rcb(board(DS_bminus, 6, 14))
print(f'DBBI 6x14 signed (b=+) rows {D1r} cols {D1c}  total {sum(D1r)}')
print(f'DBBI 6x14 signed (b=-) rows {D2r} cols {D2c}  total {sum(D2r)}')

# 192-bit URL walk: yinyang = zero crossings?
WB = list(accumulate((1 if BITS[i] == '1' else -1) * P192[i] for i in range(192)))
zc = [i for i in range(1, 192) if (WB[i-1] > 0) != (WB[i] > 0) or WB[i] == 0]
zeros = [i for i, v in enumerate(WB) if v == 0]
print(f'\n192-bit URL walk: final {WB[-1]}, exact zeros at {zeros}, sign changes at {zc[:20]}{"..." if len(zc)>20 else ""} ({len(zc)} total)')

# trajectory readout: balances as spiral positions
CCH = {BLACK: 'k', WHITE: 'w', BLUE: 'b', YELLOW: 'y', FE: 'f'}
def traj(walk):
    cols, bits = [], []
    for v in walk:
        s = v % 196
        cols.append(CCH[grid[SP[s]]])
        bits.append(BITS[s] if s < 192 else '0')
    return ''.join(cols), ''.join(bits)
t25c, t25b = traj(W25); t24c, t24b = traj(W24)
print(f'serial trajectory colours : {t25c}  bits {t25b}')
print(f'perbyte trajectory colours: {t24c}  bits {t24b}')

# canonical-constant scan
CONST = {13, 16, 23, 7, 17, 66, 73, 74, 86, 91, 104, 151, 163, 169, 183, 191, 240,
         285, 317, 400, 406, 422, 474, 479, 484, 490, 497, 557, 563, 570, 874, 963, 1060, 1225}
produced = {}
for name, vals in (('SR', SR), ('SC', SC), ('PR', PR), ('PC', PC),
                   ('SRcum', list(accumulate(SR))), ('SCcum', list(accumulate(SC))),
                   ('PRcum', list(accumulate(PR))), ('PCcum', list(accumulate(PC))),
                   ('W25', W25), ('W24', W24), ('D1r', D1r), ('D1c', D1c),
                   ('D2r', D2r), ('D2c', D2c)):
    for i, v in enumerate(vals):
        if v in CONST or -v in CONST or abs(v) in CONST:
            produced.setdefault(abs(v), []).append(f'{name}[{i}]={v}')
print('\ncanonical-constant hits:')
for k in sorted(produced): print(f'  {k}: {produced[k]}')

# exact subset-sum nulls
def count_subsets(primes, r, target):
    # number of r-subsets of primes summing to target (DP over items)
    dp = [[0]*(target+1) for _ in range(r+1)]
    dp[0][0] = 1
    for p in primes:
        for j in range(min(r, len(primes)), 0, -1):
            for t in range(target, p-1, -1):
                dp[j][t] += dp[j-1][t-p]
    return dp[r][target]
P23 = first_primes(23)
n74 = count_subsets(P23, 8, 400)        # 83-parse: 8 negatives summing 400 -> balance 74
n66 = count_subsets(P25, 9, 497)        # serial 25: 9 negatives summing 497 -> balance 66
print(f'\nnull: 83-parse balance 74: {n74}/{math.comb(23,8)} = {n74/math.comb(23,8):.4%}')
print(f'null: serial total 66    : {n66}/{math.comb(25,9)} = {n66/math.comb(25,9):.4%}')

# ---------------------------------------------------------------- Codex skip set
skip = set()
bare = labels25.replace('F', '')
for rep, primes in ((bare, P24), (labels25, P25),
                    (labels25.replace('F', 'B'), P25), (labels25.replace('F', 'Y'), P25)):
    vals = balances(rep, primes)
    for sep in ('', ',', ' '):
        skip.add(sep.join(map(str, vals)))
    for anchor, source in ((1539-1060, SPEECH), (0, SPEECH), (0, FAED), (0, BIFID)):
        for base in (0, 1):
            idx = [anchor + v - base for v in vals]
            if all(0 <= i < len(source) for i in idx):
                skip.add(''.join(source[i] for i in idx))
cell_coords = SP
for sel in ('BYF', 'YF', 'BF', 'B', 'Y'):
    chosen = [(SP[s], p) for (s, r, c, k), p in zip(mk, P25)
              if {BLUE: 'B', YELLOW: 'Y', FE: 'F'}[k] in sel]
    rows = [sum(p for pos, p in chosen if pos[0] == j) for j in range(14)]
    cols = [sum(p for pos, p in chosen if pos[1] == j) for j in range(14)]
    for L in (rows, cols):
        for sep in ('', ',', ' '):
            skip.add(sep.join(map(str, L)))
print(f'\nCodex skip set regenerated: {len(skip)} strings')

# ---------------------------------------------------------------- P2 candidates
cands = []
def add(x):
    if x and 1 <= len(x) <= 4096 and x not in skip:
        cands.append(x)

def forms(L):
    for lst in (L, L[::-1]):
        add(''.join(map(str, lst)))        # with minus signs
        add(','.join(map(str, lst)))
        add(' '.join(map(str, lst)))
    add(''.join(str(abs(v)) for v in L))
    add(''.join(str(max(v, 0)) for v in L))          # negatives zeroed
    add(''.join(str(v) for v in L if v > 0))         # positives only
    add(''.join(str(-v) for v in L if v < 0))        # negatives only (abs)
    add(''.join(chr(97 + (v % 26)) for v in L))      # mod26 (python mod handles negatives)
    add(''.join(chr(97 + (abs(v) % 26)) for v in L))

LISTS = {'SR': SR, 'SC': SC, 'PR': PR, 'PC': PC, 'W25': W25, 'W24': W24,
         'D1r': D1r, 'D1c': D1c, 'D2r': D2r, 'D2c': D2c,
         'SRcum': list(accumulate(SR)), 'SCcum': list(accumulate(SC)),
         'W25negated': [-v for v in W25], 'SRnegated': [-v for v in SR], 'SCnegated': [-v for v in SC]}
for L in LISTS.values():
    forms(L)
add(t25c); add(t25b); add(t24c); add(t24b)
add(t25c.replace('f', '')); add(''.join(sorted(set(t25c))))
for s in ('66', '151', '240', '74', '400', '163236157741636 6'.replace(' ', ''),
          '23615774163', '16366', '66163', '563497', '570563'):
    add(s)
# signed-index extractions (abs, mod length)
for name, L in LISTS.items():
    av = [abs(v) for v in L if v != 0]
    for base in (0, 1):
        for src, n in ((FAED, 570), (SPEECH, 1539), (BODY, 563), (DBBI, 91)):
            add(''.join(src[(v - base) % n] for v in av))

seen_prior = set()
for f in WORK.glob('cands*.txt'):
    seen_prior.update(x.rstrip('\n') for x in f.read_text().splitlines())
uniq, out = set(), []
for x in cands:
    if x not in uniq and x not in seen_prior:
        uniq.add(x); out.append(x)
(WORK / 'cands_round64b.txt').write_text('\n'.join(out) + '\n')
print(f'candidates: {len(cands)} generated -> {len(out)} new (deduped vs prior + Codex set)')
