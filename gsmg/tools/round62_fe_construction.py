#!/usr/bin/env python3
"""ROUND-62 — the off-white (FEFEFE) cell: Gemini's 104/102 audit, the third-class question, physical placement.

Reading + arithmetic only (no passwords, no AES). Self-contained; run with -I:
    .venv/bin/python -I puzzles/gsmg/tools/round62_fe_construction.py [GEMINI_SCRIPT] [summary.json]

GEMINI_SCRIPT defaults to data/external/gemini/gsmg_gemini_geometry_audit.py. It is parsed with `ast` as DATA
(the KLASS literal); none of its code is executed.
"""
import ast, hashlib, json, math, re, sys
from itertools import combinations
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
GEM = Path(sys.argv[1]) if len(sys.argv) > 1 else DATA / 'external/gemini/gsmg_gemini_geometry_audit.py'
OUT = {}

def H(t): print('\n' + '=' * 100 + '\n' + t + '\n' + '=' * 100)
def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
def first_primes(n):
    out, k = [], 2
    while len(out) < n:
        if all(k % d for d in range(2, math.isqrt(k) + 1)): out.append(k)
        k += 1
    return out
P24, P25 = first_primes(24), first_primes(25)

# ------------------------------------------------------------------ canonical poster (same reader as round 61)
def spiral_r61(n=14):                      # Round 61: walk, turn when blocked
    r = c = 0; dr, dc = 1, 0; seen = set()
    for _ in range(n * n):
        yield r, c; seen.add((r, c))
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n) or (nr, nc) in seen: dr, dc = -dc, dr
        r, c = r + dr, c + dc

def spiral_gemini(n=14):                   # Gemini's layer algorithm, re-typed from its source
    top, bottom, left, right = 0, n - 1, 0, n - 1; order = []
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

BLACK, WHITE, BLUE, YELLOW, FE = (0, 0, 0), (255, 255, 255), (63, 72, 204), (255, 242, 0), (254, 254, 254)
NAME = {BLACK: 'black', WHITE: 'white', BLUE: 'blue', YELLOW: 'yellow', FE: 'fefe'}
URL = b'gsmg.io/theseedisplanted'
SP = list(spiral_r61())

p1 = DATA / 'repo-full/puzzle.png'
img = Image.open(p1).convert('RGB'); W = 1047
grid = [[None] * 14 for _ in range(14)]
for r in range(14):
    for c in range(14):
        tile = img.crop((75 * c, 75 * r, min(75 * c + 75, W), min(75 * r + 75, W)))
        cnt, col = max(tile.getcolors())
        grid[r][c] = col
bits = ''.join('1' if grid[r][c] in (BLACK, BLUE) else '0' for r, c in SP)
assert bits == ''.join(f'{b:08b}' for b in URL) + '0000'
canon = [NAME[grid[r][c]] for r in range(14) for c in range(14)]   # row-major, Gemini's layout

# ================================================================== A. 104 / 102
H('A. GEMINI KLASS vs CANONICAL POSTER (cell by cell), then the 104/102 statistic')
tree = ast.parse(GEM.read_text())
klass_src = next(n.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
                 and any(getattr(t, 'id', None) == 'KLASS' for t in n.targets))
KLASS = klass_src.func.value.value.split() if isinstance(klass_src, ast.Call) else None
assert KLASS and len(KLASS) == 196
diff = [(i, i // 14, i % 14, KLASS[i], canon[i]) for i in range(196) if KLASS[i] != canon[i]]
print(f'Gemini KLASS: 196 cells, sha256(space-joined) {sha(" ".join(KLASS))[:16]}; canonical (PNG) {sha(" ".join(canon))[:16]}')
print(f'cell-by-cell disagreements (row-major): {len(diff)}', diff[:5])
sg = spiral_gemini()
print('spiral orders identical (Gemini layer algorithm vs Round-61 walk):', sg == SP)
mk_g = [(i, r, c, KLASS[r * 14 + c]) for i, (r, c) in enumerate(sg) if KLASS[r * 14 + c] in ('blue', 'yellow', 'fefe')]
mk_c = [(s, r, c, NAME[grid[r][c]]) for s, (r, c) in enumerate(SP) if grid[r][c] in (BLUE, YELLOW, FE)]
print('marker lists identical (spiral idx, row, col, class):', mk_g == mk_c, '| count', len(mk_c))
print('orientation: row 0 = top of PNG, col 0 = left; spiral starts (0,0) and goes DOWN first in both')

def stats(markers, primes):
    rows = [sum(p for p, (s, r, c, k) in zip(primes, markers) if r == j) for j in range(14)]
    cols = [sum(p for p, (s, r, c, k) in zip(primes, markers) if c == j) for j in range(14)]
    zrows = [sum(p for p, (s, r, c, k) in zip(primes, markers) if r == j and k != 'blue') for j in range(14)]
    return rows, cols, zrows
rows25, cols25, zrows25 = stats(mk_c, P25)
fe = next(x for x in mk_c if x[3] == 'fefe'); fs, fr, fc = fe[:3]
row7 = [(p, s, r, c, k) for p, (s, r, c, k) in zip(P25, mk_c) if r == fr]
print(f'\nprime-weighted ROW sums (25 markers, primes in spiral order): {rows25}')
print(f'row {fr} markers (prime, s, r, c, class): {row7}')
print(f'row {fr} sum = {rows25[fr]};  zero-class (yellow+FE) row sum = {zrows25[fr]};  FE row-major index 14*{fr}+{fc} = {14 * fr + fc}')
print(f'prime-weighted COLUMN sums: {cols25}')
mk24 = [x for x in mk_c if x[3] != 'fefe']
rows24, cols24, zrows24 = stats(mk24, P24)
print(f'24-marker (no FE) row sums: {rows24}   column sums: {cols24}')
print('\nROOT CAUSE of the Round-61 "not reproduced": no data disagreement. Round 61 summed marker COORDINATES')
y_rows = sum(r for s, r, c, k in mk_c if k == 'yellow')
print(f'  (e.g. its "zero-class row sum" = sum of row indices of the 9 yellow markers + FE row = {y_rows}+{fr} = {y_rows + fr}),')
print('  whereas the claim is the sum of the PRIMES carried by the markers lying in FE\'s row. Round 61 lines 129-201 are wrong.')
OUT['A'] = dict(cell_diffs=len(diff), spiral_same=sg == SP, markers_same=mk_g == mk_c, rows25=rows25, cols25=cols25,
                row7=rows25[fr], zrow7=zrows25[fr], rm=14 * fr + fc, rows24=rows24, cols24=cols24)

# ---- corrected counterfactual / look-elsewhere with the RIGHT statistic
H('A2. CORRECTED COUNTERFACTUALS: move FE to every white non-marker cell, recompute primes and sums')
reg = [x for x in mk_c if x[3] != 'fefe']
cand = [(s, r, c) for s, (r, c) in enumerate(SP) if grid[r][c] in (WHITE, FE)]
def place(s0, r0, c0):
    m = sorted(reg + [(s0, r0, c0, 'fefe')])
    Z = sum(p for p, x in zip(P25, m) if x[3] != 'blue')
    R = sum(p for p, x in zip(P25, m) if x[1] == r0)
    ZR = sum(p for p, x in zip(P25, m) if x[1] == r0 and x[3] != 'blue')
    C = sum(p for p, x in zip(P25, m) if x[2] == c0)
    ZC = sum(p for p, x in zip(P25, m) if x[2] == c0 and x[3] != 'blue')
    BR = R - ZR; BC = C - ZC
    slot = 1 + sum(1 for x in reg if x[0] < s0)
    return dict(s=s0, r=r0, c=c0, slot=slot, byte=s0 // 8, bit=s0 % 8, Z=Z, R=R, ZR=ZR, C=C, ZC=ZC, BR=BR, BC=BC,
                rm=14 * r0 + c0, cm=14 * c0 + r0, odd=s0 % 2 == 1)
T = [place(*x) for x in cand]
N = len(T)
z570 = [t for t in T if t['Z'] == 570]
c_zr = [t for t in T if t['ZR'] == t['rm']]
c_r104 = [t for t in T if t['R'] == 104]
print(f'candidate cells (white or FE, i.e. URL 0-bit, not an LSB marker): {N}')
print(f'  Z = 570:            {len(z570):3d}  {[t["s"] for t in z570]}')
print(f'  ZR == row-major:    {len(c_zr):3d}  {[(t["s"], t["r"], t["c"], t["ZR"]) for t in c_zr]}')
print(f'  R  == 104:          {len(c_r104):3d}  {[(t["s"], t["r"], t["c"]) for t in c_r104]}')
print(f'  all three:          {[t["s"] for t in T if t["Z"] == 570 and t["ZR"] == t["rm"] and t["R"] == 104]}')
for t in z570: print(f'    570-cell s={t["s"]:3d} ({t["r"]},{t["c"]}) R={t["R"]:3d} ZR={t["ZR"]:3d} rm={t["rm"]:3d}')
# declared calibration family (NOT new conventions for FE: a null for how often a cell matches SOME sibling relation)
FAM = {f'{st}=={ix}': (st, ix) for st in ('R', 'ZR', 'BR', 'C', 'ZC', 'BC') for ix in ('rm', 'cm')}
def fam_hits(t): return [k for k, (st, ix) in FAM.items() if t[st] == t[ix]]
fe_t = next(t for t in T if t['s'] == fs)
others = [t for t in T if t['s'] != fs]
frac_any = sum(1 for t in others if fam_hits(t)) / len(others)
print(f'\ncalibration family: {{R,ZR,BR,C,ZC,BC}} x {{row-major, col-major}} = {len(FAM)} self-index relations')
print(f'  FE satisfies {fam_hits(fe_t)};  other cells satisfying >= 1: {sum(1 for t in others if fam_hits(t))}/{len(others)} = {frac_any:.3f}')
print(f'  exact-relation base rate P(ZR == rm) over all {N} cells: {len(c_zr)}/{N} = {len(c_zr) / N:.4f}')
SAL = {29, 63, 91, 104, 169, 195, 285, 479, 570}
r_sal = [t for t in T if t['R'] in SAL]
print(f'  P(FE-row prime sum lands on a salient page number {sorted(SAL)}): {len(r_sal)}/{N} = {len(r_sal) / N:.3f}')
FAM2 = {f'{st}=={ix}{b}': (st, ix, b) for st in ('R', 'ZR', 'BR', 'C', 'ZC', 'BC') for ix in ('rm', 'cm') for b in (0, 1)}
def fam2_hits(t): return [k for k, (st, ix, b) in FAM2.items() if t[st] == t[ix] + b]
print(f'  with 0b/1b indices ("First or zero", creator #4105): {len(FAM2)} relations; FE satisfies {fam2_hits(fe_t)}; '
      f'other cells >= 1: {sum(1 for t in others if fam2_hits(t))}/{len(others)} = {sum(1 for t in others if fam2_hits(t)) / len(others):.3f}')
joint = [t['s'] for t in T if fam2_hits(t) and (t['R'] in SAL or t['C'] in SAL)]
print(f'  joint: cells meeting >= 1 of the 24 self-index relations AND whose row or column prime sum is salient: {joint} ({len(joint)}/{N})')
OUT['A2'] = dict(N=N, z570=[t['s'] for t in z570], zr_eq_rm=[t['s'] for t in c_zr], r104=[t['s'] for t in c_r104],
                 fam_fe=fam_hits(fe_t), fam_frac_other=frac_any, rsal_frac=len(r_sal) / N)

# ================================================================== B. third class
H('B. THE OFF-WHITE CELL AS A THIRD CLASS: physical projections')
px = Image.open(p1).convert('RGB').crop((0, 0, W, W))
census = {}
for cnt, col in px.getcolors(1 << 24): census[col] = cnt
print('grid-area pixel colours (count):', {NAME.get(k, k): v for k, v in sorted(census.items(), key=lambda kv: -kv[1])})
fe_tile = img.crop((75 * fc, 75 * fr, 75 * fc + 75, 75 * fr + 75)).getcolors()
print(f'FE tile ({fr},{fc}) colours: {fe_tile}  -> exactly uniform; FE colour occurs nowhere else: {census.get(FE) == 75 * 75}')
def lum(c): return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
PROJ = {'dark (luma<128)': lambda c: int(lum(c) < 128), 'R<128': lambda c: int(c[0] < 128),
        'G<128': lambda c: int(c[1] < 128), 'B>=128': lambda c: int(c[2] >= 128)}
print('\nprojection table (1/0) for the five palette colours:')
print('  ' + ' ' * 16 + ''.join(f'{NAME[c]:>8s}' for c in (BLACK, WHITE, BLUE, YELLOW, FE)))
for k, f in PROJ.items(): print(f'  {k:16s}' + ''.join(f'{f(c):8d}' for c in (BLACK, WHITE, BLUE, YELLOW, FE)))
# DBBI b/be sequences from the page itself (Round-61 prime-slot grammar), and the projection-induced marker sequences
page = (DATA / 'gsmg.io/salphaseion-page.html').read_text()
soup = ''.join(re.findall(r'<textarea\b[^>]*>(.*?)</textarea>', page, re.S)[0].split())
MSL = ''.join(f'{n:08b}' for n in b'matrixsumlist').translate(str.maketrans('01', 'ab'))
DBBI = soup.split(MSL)[0]; assert len(DBBI) == 91
PR = set(first_primes(60))
def parses(field):
    out = []
    def rec(o, cell, toks):
        if o == len(field): out.append(toks); return
        if cell in PR:
            for t in ('b', 'be'):
                if field.startswith(t, o): rec(o + len(t), cell + 1, toks + [t])
        else: rec(o + 1, cell + 1, toks + [None])
    rec(0, 1, []); return [''.join('Y' if t == 'be' else 'B' for t in tk if t) for tk in out]
dseqs = parses(DBBI)
print('DBBI parses (B=b, Y=be):', dseqs)
for k, f in PROJ.items():
    url_ok = ''.join(str(f(grid[r][c])) if grid[r][c] not in (WHITE, BLACK) else ('1' if grid[r][c] == BLACK else '0')
                     for r, c in SP) == bits
    blue_side = f(BLUE)
    seq = ''.join('B' if f(grid[r][c]) == blue_side else 'Y' for s, r, c, _ in mk_c)[:23]
    ones = sum(p for p, x in zip(P25, mk_c) if f(grid[x[1]][x[2]]) == blue_side)
    print(f'  {k:16s}: URL bits on markers ok {url_ok}; 25-marker serial seq[:23] {seq} matches a DBBI parse: '
          f'{seq in dseqs};  prime split blue-side/other = {ones}/{1060 - ones}')
# per-byte readings: one letter per URL byte from the markers inside it (byte 20 holds FE and its yellow LSB)
for k, f in PROJ.items():
    side = f(BLUE)
    per_or = ''.join('B' if any(f(grid[r][c]) == side for s, r, c, _ in mk_c if s // 8 == b) else 'Y' for b in range(23))
    per_lsb = ''.join('B' if f(grid[SP[8 * b + 7][0]][SP[8 * b + 7][1]]) == side else 'Y' for b in range(23))
    print(f'  {k:16s} per-byte (any marker blue-side) {per_or} parse? {per_or in dseqs};  per-byte (LSB only) {per_lsb} parse? {per_lsb in dseqs}')
print('\n  => FE is the only marker on which the projections disagree: luma/R/G group it with yellow (the 570/490 split,')
print('     and the phase-1 bit 0); the blue channel alone groups it with blue (the DBBI "b"). On the 24 regular markers')
print('     every projection returns the URL LSB.')
three = {k: sum(p for p, x in zip(P25, mk_c) if x[3] == k) for k in ('yellow', 'fefe', 'blue')}
print(f'  three-class sums: {three} (two-class views: zero {three["yellow"] + three["fefe"]}/blue {three["blue"]} or '
      f'yellow {three["yellow"]}/non-yellow {three["fefe"] + three["blue"]})')
OUT['B'] = dict(fe_unique=census.get(FE) == 75 * 75, three=three)

# ---- dependency of 570 under construction order (correction to Round 61 section 2)
H('B2. HOW MUCH IS 570 = len(FAED) WORTH?  depends on construction order')
odd_cells = [t for t in T if t['odd']]
rows_ = [('poster-first, FE uniform over all 0-bit cells', T),
         ('poster-first, FE uniform over parity-consistent (odd s) 0-bit cells', odd_cells),
         ('DBBI-first serial (FE must make slot 20|21)', [t for t in T if t['slot'] in (20, 21)]),
         ('DBBI-first per-byte (FE must sit in byte 20)', [t for t in T if t['byte'] == 20])]
for name, S in rows_:
    k = sum(1 for t in S if t['Z'] == 570)
    print(f'  {name:72s} {k:2d}/{len(S):3d} = {k / len(S):.3f}  -> {-math.log2(k / len(S)):.2f} bits')
OUT['B2'] = {name: [sum(1 for t in S if t['Z'] == 570), len(S)] for name, S in rows_}

# ================================================================== C. physical placement
H('C. PHYSICAL BIT PLACEMENT: which construction constraints select s = 163?')
for k in (19, 20, 21, 22):
    b = f'{URL[k]:08b}'
    cells = [(8 * k + j, j, b[j], SP[8 * k + j]) for j in range(8)]
    print(f'  byte {k} {chr(URL[k])!r} 0x{URL[k]:02x} {b} (LSB->{"blue" if URL[k] & 1 else "yellow"}): '
          + ' '.join(f's{s}:b{j}={v}{"*" if (j % 2 and v == "0" and j != 7) else ""}' for s, j, v, _ in cells))
print('  (* = odd-index zero bit, i.e. a white cell on the markers\' checkerboard class)')
CONS = {
    'white': lambda t: True,
    'odd s (marker lattice)': lambda t: t['odd'],
    'slot 20|21 (DBBI serial)': lambda t: t['slot'] in (20, 21),
    'byte 20 (DBBI per-byte)': lambda t: t['byte'] == 20,
    'yellow byte <= 22 (speech 23/16/7 via per-byte)': lambda t: t['byte'] <= 22 and not URL[t['byte']] & 1,
    'Z = 570': lambda t: t['Z'] == 570,
    'ZR == row-major': lambda t: t['ZR'] == t['rm'],
    'R == 104': lambda t: t['R'] == 104,
}
print(f'\n  single constraints (cells out of {N}):')
for k, f in CONS.items():
    S = [t['s'] for t in T if f(t)]
    print(f'    {k:48s} {len(S):3d}  {S if len(S) <= 12 else ""}')
print('\n  minimal constraint sets (excluding the Gemini row relations) that leave exactly {163}:')
base = [k for k in CONS if k not in ('white', 'ZR == row-major', 'R == 104')]
uniq = []
for n in range(1, len(base) + 1):
    for combo in combinations(base, n):
        S = [t['s'] for t in T if all(CONS[k](t) for k in combo)]
        if S == [fs] and not any(set(u) <= set(combo) for u in uniq):
            uniq.append(combo); print('    ' + ' + '.join(combo))
alt = {k: [t['s'] for t in T if CONS['odd s (marker lattice)'](t) and CONS[k](t)] for k in ('Z = 570', 'yellow byte <= 22 (speech 23/16/7 via per-byte)', 'slot 20|21 (DBBI serial)')}
print('  lattice + one constraint:', alt)
OUT['C'] = dict(minimal_sets=[list(u) for u in uniq], lattice_plus=alt)

if len(sys.argv) > 2: Path(sys.argv[2]).write_text(json.dumps(OUT, indent=1))
