#!/usr/bin/env python3
"""ROUND-64 — matrixsumlist grammatical-role battery.

Adjudicates the four possible roles of the page's `matrixsumlist` command by bounded
oracle experiments (user authorization 2026-12-04):

  E1  postfix-on-DBBI, community shapes: the four mod-26 board strings as passwords
      (community derived them as cipher KEYS, never tested as passwords).
  E2  postfix-on-DBBI: 84-cell parse on boards {6x14 (riddle-supported: 83 is prime, so a
      rectangle FORCES the 84-parse; width 14 = "as wide as the first one seen"), 14x6,
      7x12, 12x7} under SOURCE-SUPPORTED value models (b=2/be=25; prime-position values;
      zeroed), row/col sums as decimal lists, mod-26 letters, per-colour splits.
  E3  independent ingredient: the R63 stage-consistent per-colour poster prime lists
      (serial 563/497, per-byte 557/406) as direct passwords — flagged untested by R63 §8.
  E4  infix operator DBBI->FAED: the lists as indices / segment lengths into FAED
      (and speech), extracted letters as passwords.
  E5  prefix-on-FAED: FAED as the matrix (all factor shapes incl. 57x10 = checkerboard
      width), row/col sums as decimal lists (matrixsum.py only eyeballed readable forms).

SELFTESTS (must all pass before candidates are emitted):
  S1 signed model (b=-slot, be=+slot, a..i=1..9) col sums mod 26:
     7x12 == hillfexmgsgq, 6x14 == iudprlgmzctdgg, 14x6 == eurdlu, 12x7 == utfiurm
     (known answers: applelamps 03_OPEN_LEADS.md L101-102)
  S2 per-colour serial poster sums == 563/497, per-byte == 557/406 (R63 §5)
  S3 DBBI parse: exactly two complete parses, 83 and 84 cells; 84 = 16b/7be/61 ordinary.

Output: work/cands_round64.txt (deduped against every existing work/cands*.txt),
plus a printed structural report. Oracle sweep is run separately.
"""
import math, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'work'

# ---------------------------------------------------------------- source objects
joined = (WORK / 'salphaseion-joined.txt').read_text().strip()
i1 = joined.index('abbabbababbaaaab')
DBBI = joined[:i1]
rest = joined[i1 + 104:]
FAED = rest[:rest.index('z')]
assert len(DBBI) == 91 and len(FAED) == 570, (len(DBBI), len(FAED))
A1 = {c: i + 1 for i, c in enumerate('abcdefghi')}

def isprime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))

# ---------------------------------------------------------------- DBBI prime-slot parses (S3)
def dbbi_parses(s):
    out = []
    def rec(pos, cell, toks):
        if pos == len(s):
            out.append(list(toks)); return
        if isprime(cell):
            if s.startswith('be', pos):
                toks.append('be'); rec(pos + 2, cell + 1, toks); toks.pop()
            if s[pos] == 'b':
                toks.append('b'); rec(pos + 1, cell + 1, toks); toks.pop()
        else:
            toks.append(s[pos]); rec(pos + 1, cell + 1, toks); toks.pop()
    rec(0, 1, [])
    return out

parses = dbbi_parses(DBBI)
assert sorted(len(p) for p in parses) == [83, 84], [len(p) for p in parses]
P84 = next(p for p in parses if len(p) == 84)
P83 = next(p for p in parses if len(p) == 83)
pb_slots = [t for i, t in enumerate(P84, 1) if isprime(i)]
nb = pb_slots.count('b'); nbe = pb_slots.count('be')
assert (nb, nbe, 84 - nb - nbe) == (16, 7, 61), (nb, nbe)
print(f'S3 OK: parses 83+84; 84-cell = 16 b / 7 be / 61 ordinary; 83 is prime -> only the '
      f'84-cell parse admits a rectangular board')

# ---------------------------------------------------------------- board machinery
def values(tokens, model):
    """model: 'signed' b=-slot be=+slot; 'b2'  b=2 be=25; 'prime' prime cell = its own
    (prime) slot number; 'zero' b/be = 0. Ordinary cells a..i = 1..9."""
    vals = []
    for i, t in enumerate(tokens, 1):
        if isprime(i):
            assert t in ('b', 'be')
            v = {'signed': -i if t == 'b' else i, 'b2': 2 if t == 'b' else 25,
                 'prime': i, 'zero': 0}[model]
        else:
            v = A1[t]
        vals.append(v)
    return vals

def board(vals, rows, cols):
    assert rows * cols == len(vals)
    return [vals[r * cols:(r + 1) * cols] for r in range(rows)]

def colsums(M): return [sum(c) for c in zip(*M)]
def rowsums(M): return [sum(r) for r in M]
def mod26(sums): return ''.join(chr(97 + (s % 26)) for s in sums)

# S1: known answers from applelamps 03_OPEN_LEADS.md
sv = values(P84, 'signed')
KA = {(7, 12): 'hillfexmgsgq', (6, 14): 'iudprlgmzctdgg', (14, 6): 'eurdlu', (12, 7): 'utfiurm'}
for (r, c), want in KA.items():
    got = mod26(colsums(board(sv, r, c)))
    assert got == want, (r, c, got, want)
print('S1 OK: signed-model col sums reproduce all four community strings '
      '(hillfexmgsgq / iudprlgmzctdgg / eurdlu / utfiurm)')

# ---------------------------------------------------------------- poster per-colour prime matrices (S2)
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

BLACK, WHITE, BLUE, YELLOW, FE = (0,0,0), (255,255,255), (63,72,204), (255,242,0), (254,254,254)
img = Image.open(ROOT / 'data/repo-full/puzzle.png').convert('RGB'); W = 1047
SP = list(spiral())
grid = {}
for r in range(14):
    for c in range(14):
        grid[r, c] = max(img.crop((75*c, 75*r, min(75*c+75, W), min(75*r+75, W))).getcolors())[1]
mk = [(s, r, c, grid[r, c]) for s, (r, c) in enumerate(SP) if grid[r, c] in (BLUE, YELLOW, FE)]
P25, P24 = first_primes(25), first_primes(24)

def pcmat(markers, primes, isblue):
    B = [[0]*14 for _ in range(14)]; Y = [[0]*14 for _ in range(14)]
    for p, (s, r, c, k) in zip(primes, markers):
        (B if isblue(k) else Y)[r][c] = p
    return B, Y

# serial classification (FE = blue), 25 primes
Bs, Ys = pcmat(mk, P25, lambda k: k in (BLUE, FE))
assert sum(map(sum, Bs)) == 563 and sum(map(sum, Ys)) == 497
# per-byte classification, 24 primes: byte b blue iff any of its 3 markers... (R63: per byte,
# 24 primes, any blue-channel marker). Markers sit at s=8k+7 (one per byte) except FE at s163
# (byte 20, bit 3). Per-byte: byte index b in 0..23, marker = the s=8b+7 cell; byte 20 ALSO
# holds FE. Colour of byte = blue if any of its special cells is blue-channel-blue.
by_byte = {}
for s, r, c, k in mk:
    by_byte.setdefault(s // 8, []).append((s, r, c, k))
pb_markers = []
for b in range(24):
    cells = by_byte[b]
    blue = any(k in (BLUE, FE) for s, r, c, k in cells)
    # weight goes on the byte's regular marker cell (s = 8b+7)
    reg = next(x for x in cells if x[0] % 8 == 7)
    pb_markers.append((reg[0], reg[1], reg[2], BLUE if blue else YELLOW))
Bp, Yp = pcmat(pb_markers, P24, lambda k: k == BLUE)
assert sum(map(sum, Bp)) == 557 and sum(map(sum, Yp)) == 406, (sum(map(sum, Bp)), sum(map(sum, Yp)))
print('S2 OK: per-colour poster sums reproduce 563/497 (serial) and 557/406 (per byte)')

def rc(M): return [sum(M[r]) for r in range(14)], [sum(M[r][c] for r in range(14)) for c in range(14)]
Bs_r, Bs_c = rc(Bs); Ys_r, Ys_c = rc(Ys)
Bp_r, Bp_c = rc(Bp); Yp_r, Yp_c = rc(Yp)

# ---------------------------------------------------------------- candidate generation
cands = []
def add(x):
    if x and 1 <= len(x) <= 4096:
        cands.append(x)

def serials(lst, tag, zdrop=True):
    for L in (lst, lst[::-1]):
        add(''.join(map(str, L)))
        add(','.join(map(str, L)))
        add(' '.join(map(str, L)))
    if zdrop and 0 in lst:
        nz = [x for x in lst if x != 0]
        add(''.join(map(str, nz)))
        add(''.join(map(str, nz[::-1])))

# --- E1: the four community strings + source-accounting variants, fwd/rev/upper
for s in ('hillfexmgsgq', 'iudprlgmzctdgg', 'eurdlu', 'utfiurm',
          'xillfexmgsgq', 'hillfexmgsgl', 'fexmgsgq', 'fexmgsgle'):
    add(s); add(s[::-1]); add(s.upper())

# --- E2: source-supported value models on the four shapes
shapes = [(6, 14), (14, 6), (7, 12), (12, 7)]
for model in ('b2', 'prime', 'zero', 'signed'):
    vals = values(P84, model)
    for (r, c) in shapes:
        M = board(vals, r, c)
        cs, rs = colsums(M), rowsums(M)
        serials(cs, f'{model}{r}x{c}c'); serials(rs, f'{model}{r}x{c}r')
        add(mod26(cs)); add(mod26(cs)[::-1]); add(mod26(rs)); add(mod26(rs)[::-1])
        add(''.join(map(str, cs)) + ''.join(map(str, rs)))
        add(''.join(map(str, rs)) + ''.join(map(str, cs)))
# per-colour split on the colour-meaningful model (prime values): b-cells vs be-cells
pv = values(P84, 'prime')
for (r, c) in shapes:
    M = board(pv, r, c)
    kinds = board(['P' + t if isprime(i) else 'o' for i, t in enumerate(P84, 1)], r, c)
    def csum(sel):
        return [sum(v for v, t in zip(col_v, col_t) if sel(t)) for col_v, col_t in
                zip(zip(*M), zip(*kinds))]
    def rsum(sel):
        return [sum(v for v, t in zip(row_v, row_t) if sel(t)) for row_v, row_t in zip(M, kinds)]
    bc, yc = csum(lambda t: t == 'Pb'), csum(lambda t: t == 'Pbe')
    br, yr = rsum(lambda t: t == 'Pb'), rsum(lambda t: t == 'Pbe')
    for L in (bc, yc, br, yr):
        add(''.join(map(str, L)))
    add(''.join(map(str, bc)) + ''.join(map(str, yc)))
    add(''.join(map(str, yc)) + ''.join(map(str, bc)))
# b/be prime-slot sums (board-independent scalars)
bsum = sum(i for i, t in enumerate(P84, 1) if isprime(i) and t == 'b')
besum = sum(i for i, t in enumerate(P84, 1) if isprime(i) and t == 'be')
print(f'DBBI 84-parse prime-slot sums: b (blue) = {bsum}, be (yellow) = {besum}, total = {bsum+besum}')
for x in (bsum, besum):
    add(str(x))
add(f'{bsum}{besum}'); add(f'{besum}{bsum}')

# --- E3: poster per-colour prime lists as direct passwords
for name, L in (('Bs_r', Bs_r), ('Bs_c', Bs_c), ('Ys_r', Ys_r), ('Ys_c', Ys_c),
                ('Bp_r', Bp_r), ('Bp_c', Bp_c), ('Yp_r', Yp_r), ('Yp_c', Yp_c)):
    serials(L, name)
    add(mod26(L)); add(mod26([x for x in L if x]))
for a, b in ((Bs_r, Ys_r), (Ys_r, Bs_r), (Bs_c, Ys_c), (Ys_c, Bs_c),
             (Bp_r, Yp_r), (Yp_r, Bp_r), (Bp_c, Yp_c), (Yp_c, Bp_c)):
    add(''.join(map(str, a)) + ''.join(map(str, b)))
for s in ('563497', '497563', '557406', '406557', '563', '497', '557', '406',
          '563 497', '497 563', '557 406', '406 557'):
    add(s)

# --- E4: lists as indices into FAED / DBBI / speech (infix-operator reading)
speech_f = ROOT / 'data/testnetbtc/reproduction/results/phase32_speech.txt'
SPEECH = speech_f.read_text().strip() if speech_f.exists() else ''
def cum(L):
    out, t = [], 0
    for x in L:
        t += x; out.append(t)
    return out
idx_lists = {
    'p6x14c': colsums(board(pv, 6, 14)), 'p6x14r': rowsums(board(pv, 6, 14)),
    'Bs_r': Bs_r, 'Bs_c': Bs_c, 'Ys_r': Ys_r, 'Ys_c': Ys_c,
    'Bp_r': Bp_r, 'Bp_c': Bp_c, 'Yp_r': Yp_r, 'Yp_c': Yp_c,
    'BsYs_c': Bs_c + Ys_c, 'BsYs_r': Bs_r + Ys_r,
}
for name, L in idx_lists.items():
    for lst in (L, cum(L)):
        nz = [x for x in lst if x > 0]
        if not nz: continue
        for base in (0, 1):
            add(''.join(FAED[(v - base) % 570] for v in nz))
            add(''.join(DBBI[(v - base) % 91] for v in nz))
            if SPEECH:
                add(''.join(SPEECH[(v - base) % len(SPEECH)] for v in nz))
# segment-length partition of FAED: initials at boundaries
for name, L in idx_lists.items():
    nz = [x for x in L if x > 0]
    if sum(nz) <= 570 and len(nz) >= 3:
        pos, out = 0, []
        for x in nz:
            out.append(FAED[pos]); pos += x
        add(''.join(out))

# --- E5: FAED as the matrix (prefix reading); all factor shapes, decimal sum lists
fd = [A1[c] for c in FAED]
for r in range(2, 571):
    if 570 % r: continue
    c = 570 // r
    M = [fd[i*c:(i+1)*c] for i in range(r)]
    cs, rs = colsums(M), rowsums(M)
    for L in (cs, rs):
        add(''.join(map(str, L)))
        add(','.join(map(str, L)))
        add(''.join(map(str, L[::-1])))
    add(mod26(cs)); add(mod26(rs))

# ---------------------------------------------------------------- dedupe and write
seen_prior = set()
for f in WORK.glob('cands*.txt'):
    if f.name == 'cands_round64.txt': continue
    seen_prior.update(x.rstrip('\n') for x in f.read_text().splitlines())
uniq, out = set(), []
for x in cands:
    if x not in uniq and x not in seen_prior:
        uniq.add(x); out.append(x)
(WORK / 'cands_round64.txt').write_text('\n'.join(out) + '\n')
print(f'candidates: {len(cands)} generated, {len(cands)-len(out)} deduped '
      f'(prior files + internal), {len(out)} written to work/cands_round64.txt')

# structural report: the 6x14 board under the prime model, for the record
M = board(pv, 6, 14)
print('\n6x14 board, prime-value model (prime cells = own slot number, ordinary a..i = 1..9):')
for row in M: print('  ' + ' '.join(f'{v:3d}' for v in row))
print('col sums:', colsums(M)); print('row sums:', rowsums(M))
print('col sums mod 26:', mod26(colsums(M)), ' row sums mod 26:', mod26(rowsums(M)))
M2 = board(values(P84, 'b2'), 6, 14)
print('\n6x14 b=2/be=25 model: col sums', colsums(M2), 'mod26', mod26(colsums(M2)))
print('                      row sums', rowsums(M2), 'mod26', mod26(rowsums(M2)))
