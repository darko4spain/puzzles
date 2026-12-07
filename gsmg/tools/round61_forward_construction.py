"""ROUND-61 — forward-construction reconstruction (poster / speech / DBBI / FAED).

Everything is rebuilt from canonical artifacts; no derived arrays are hardcoded.
  poster   data/repo-full/puzzle.png          (cross-checked vs testnetbtc archive copy)
  speech   work/phase3.2.txt -> AES (known 3.2 password, EVP-SHA256) -> bytes[447:1986]
           -> latin-1 -> cp273 -> Beaufort(thematrixhasyou)          (cross-checked vs archive)
  fields   data/gsmg.io/salphaseion-page.html first <textarea>    -> DBBI | matrixsumlist | FAED
All indices are ZERO-BASED unless a column says "1b".
No passwords, no AES on any candidate, no sweeps.  Run:
  .venv/bin/python -I puzzles/gsmg/tools/round61_forward_construction.py
"""
import base64, hashlib, json, math, random, re, sys
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from PIL import Image
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = Path(__file__).resolve().parents[1]
DATA, WORK = ROOT / 'data', ROOT / 'work'
OUT = {}                                   # machine-readable summary (written at end)
def H(title): print('\n' + '=' * 100 + '\n' + title + '\n' + '=' * 100)
def sha(s): return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()

def primes_upto(n): return [k for k in range(2, n + 1) if all(k % d for d in range(2, math.isqrt(k) + 1))]
def first_primes(n):
    out, k = [], 2
    while len(out) < n:
        if all(k % d for d in range(2, math.isqrt(k) + 1)): out.append(k)
        k += 1
    return out
PR = set(primes_upto(5000))

# ----------------------------------------------------------------------------- inputs
def spiral(n=14):                          # top-left, DOWN first, counter-clockwise inward
    r = c = 0; dr, dc = 1, 0; seen = set()
    for _ in range(n * n):
        yield r, c; seen.add((r, c))
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n) or (nr, nc) in seen: dr, dc = -dc, dr
        r, c = r + dr, c + dc

BLACK, WHITE, BLUE, YELLOW, FE = (0, 0, 0), (255, 255, 255), (63, 72, 204), (255, 242, 0), (254, 254, 254)
URL = b'gsmg.io/theseedisplanted'

def load_poster():
    p1, p2 = DATA / 'repo-full/puzzle.png', DATA / 'testnetbtc/reference/artifacts/images/puzzle.png'
    assert sha(p1.read_bytes()) == sha(p2.read_bytes()), 'poster copies differ'
    img = Image.open(p1).convert("RGB"); W = 1047   # grid area; image is 1048x1556 (caption below)
    cells = []                             # (spiral_idx, row, col, colour)
    for s, (r, c) in enumerate(spiral()):
        tile = img.crop((75 * c, 75 * r, min(75 * c + 75, W), min(75 * r + 75, W)))
        cnt, col = max(tile.getcolors())
        if col not in (WHITE, BLACK): assert cnt == tile.width * tile.height
        cells.append((s, r, c, col))
    bits = ''.join('1' if col in (BLACK, BLUE) else '0' for _, _, _, col in cells)
    assert bits == ''.join(f'{b:08b}' for b in URL) + '0000', 'spiral does not decode URL'
    return cells, sha(p1.read_bytes())

def evp(pw, salt, n=48):
    d, prev = b'', b''
    while len(d) < n: prev = hashlib.sha256(prev + pw + salt).digest(); d += prev
    return d[:32], d[32:48]

def load_speech():
    blob = base64.b64decode(''.join((WORK / 'phase3.2.txt').read_text().split()))
    assert blob[:8] == b'Salted__'
    key, iv = evp(b'250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c', blob[8:16])
    pt = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor().update(blob[16:])
    pt = pt[:-pt[-1]]
    letters = pt[447:1986].decode('latin-1').encode('cp273')
    assert all(97 <= b <= 122 for b in letters)
    k = 'thematrixhasyou'
    sp = ''.join(chr((ord(k[i % 15]) - b) % 26 + 97) for i, b in enumerate(letters))
    arch = (DATA / 'testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
    return sp, sp == arch, sha(pt)

def load_fields():
    page = (DATA / 'gsmg.io/salphaseion-page.html').read_text()
    areas = re.findall(r'<textarea\b[^>]*>(.*?)</textarea>', page, re.S)
    soup = ''.join(areas[0].split())
    div = ''.join(f'{n:08b}' for n in b'matrixsumlist').translate(str.maketrans('01', 'ab'))
    assert soup.count(div) == 1
    dbbi, rest = soup.split(div)
    faed = rest.split('z', 1)[0]
    cosmic = ''.join(areas[1].split()) if len(areas) > 1 else None
    return soup, dbbi, div, faed, cosmic

cells, poster_sha = load_poster()
speech, speech_matches_archive, p32_sha = load_speech()
soup, DBBI, MSL, FAED, COSMIC = load_fields()

H('0. CANONICAL INPUTS')
print('poster sha256', poster_sha[:16], '| spiral decodes', URL.decode(), '+ 0000  OK')
print('speech len', len(speech), 'sha256', sha(speech)[:16], '| equals archived phase32_speech.txt:', speech_matches_archive)
print('DBBI', len(DBBI), 'sha', sha(DBBI)[:16], '| matrixsumlist field', len(MSL), 'letters (a=0,b=1, MSB-first, 13 bytes)')
print('FAED', len(FAED), 'sha', sha(FAED)[:16], '(ledger: 066191b4aafc114f)')
assert len(speech) == 1539 and len(DBBI) == 91 and len(FAED) == 570 and sha(FAED).startswith('066191b4aafc114f')
OUT['inputs'] = dict(poster=poster_sha, speech=sha(speech), dbbi=sha(DBBI), faed=sha(FAED))

# ----------------------------------------------------------------------------- 1. poster audit
H('1. POSTER AUDIT (zero-based spiral index s, row r, col c)')
specials = [(s, r, c, col) for s, r, c, col in cells if col not in (BLACK, WHITE)]
markers24 = [x for x in specials if x[3] in (BLUE, YELLOW)]
assert [x[0] for x in markers24] == list(range(7, 192, 8)), 'markers not at 8k+7'
lsb_ok = all((URL[k] & 1) == (1 if x[3] == BLUE else 0) for k, x in enumerate(markers24))
print('24 coloured markers at s = 8k+7 (final bit of URL byte k):', True, '| colour == URL-byte LSB (blue=1):', lsb_ok)
fe = [x for x in specials if x[3] == FE]; assert len(fe) == 1; fe = fe[0]
fs, fr, fc, _ = fe
print(f'FEFEFE: s={fs} (byte {fs // 8} {chr(URL[fs // 8])!r}, bit {fs % 8} = {f"{URL[fs // 8]:08b}"[fs % 8]}), '
      f'(row,col)=({fr},{fc}), row-major idx {14 * fr + fc}, col-major idx {14 * fc + fr}; '
      f'marker ordinal among 25 = {specials.index(fe) + 1} (1b)')
P24, P25 = first_primes(24), first_primes(25)
cls24 = ['B' if x[3] == BLUE else 'Y' for x in markers24]
y24 = sum(p for p, k in zip(P24, cls24) if k == 'Y'); b24 = sum(P24) - y24
sched = ['B' if x[3] == BLUE else ('Y' if x[3] == YELLOW else 'F') for x in specials]
z25 = sum(p for p, k in zip(P25, sched) if k in 'YF'); b25 = sum(P25) - z25
fe_prime = P25[sched.index('F')]
print(f'24 primes: yellow {y24}  blue {b24}  total {sum(P24)}  (blue forced = {sum(P24)} - yellow)')
print(f'25 primes (serial, F as zero-class): zero(Y+F) {z25}  blue {b25}  total {sum(P25)}  F gets prime {fe_prime}')
shiftY = sum(P25[i + 1] - P24[i] for i in range(20, 24) if cls24[i] == 'Y')
shiftB = sum(P25[i + 1] - P24[i] for i in range(20, 24) if cls24[i] == 'B')
print(f'decomposition of the change: zero +{z25 - y24} = F prime {fe_prime} + yellow shift {shiftY};  blue +{b25 - b24} = shift {shiftB}')
OUT['poster'] = dict(fe=[fs, fr, fc], y24=y24, b24=b24, z25=z25, b25=b25)

# row / column sums under every simple convention
def coord_sums(sel):
    return {f'{ax}{base}': sum((x[1] if ax == 'row' else x[2]) + base for x in sel) for ax in ('row', 'col') for base in (0, 1)}
groups = {'zero25(Y+F)': [x for x in specials if x[3] in (YELLOW, FE)], 'yellow9': [x for x in specials if x[3] == YELLOW],
          'blue15': [x for x in specials if x[3] == BLUE], 'all25': specials, 'all24': markers24}
print('\nrow/col sums of marker coordinates (base 0 / 1):')
hits104, hits102 = [], []
for g, sel in groups.items():
    cs = coord_sums(sel); print(f'  {g:12s}', cs)
    hits104 += [f'{g}:{k}' for k, v in cs.items() if v == 104]; hits102 += [f'{g}:{k}' for k, v in cs.items() if v == 102]
print('conventions giving 104:', hits104, '| giving 102:', hits102)
OUT['rowsums'] = dict(hits104=hits104, hits102=hits102)
# wider family: 6 marker groups x 14 per-marker features (geometric, spiral-linear, URL byte/bit, ordinal, ring)
ordn = {x[0]: i + 1 for i, x in enumerate(specials)}
FEAT = {'r0': lambda x: x[1], 'r1': lambda x: x[1] + 1, 'c0': lambda x: x[2], 'c1': lambda x: x[2] + 1,
        'rflip': lambda x: 13 - x[1], 'cflip': lambda x: 13 - x[2], 's//14': lambda x: x[0] // 14, 's%14': lambda x: x[0] % 14,
        'byte': lambda x: x[0] // 8, 'byte1': lambda x: x[0] // 8 + 1, 'bit': lambda x: x[0] % 8,
        'ord//5': lambda x: (ordn[x[0]] - 1) // 5, 'ord%5': lambda x: (ordn[x[0]] - 1) % 5,
        'ring': lambda x: min(x[1], x[2], 13 - x[1], 13 - x[2])}
GRP = {'zero': (YELLOW, FE), 'yellow': (YELLOW,), 'blue': (BLUE,), 'blue+F': (BLUE, FE), 'all25': (BLUE, YELLOW, FE), 'all24': (BLUE, YELLOW)}
wide = {v: [f'{g}:{f}' for g, cols in GRP.items() for f, fn in FEAT.items() if sum(fn(x) for x in specials if x[3] in cols) == v]
        for v in (104, 102)}
print(f'wider family ({len(GRP) * len(FEAT)} conventions): =104 {wide[104]}  =102 {wide[102]}')
OUT['rowsums_wide'] = wide
# [R62 correction] The two families above sum marker COORDINATES; that is not the claimed statistic. The claim sums the
# PRIMES carried by the markers lying in FE's row (see tools/round62_fe_construction.py).
prow = [sum(p for p, x in zip(P25, specials) if x[1] == j) for j in range(14)]
pzrow = sum(p for p, x in zip(P25, specials) if x[1] == fr and x[3] != BLUE)
print(f'[R62 correction] prime-weighted row sums (25 markers): {prow}; row {fr} = {prow[fr]}; zero-class part {pzrow} '
      f'vs FE row-major {14 * fr + fc}  -> 104/102 REPRODUCE; the coordinate families above are the Round-61 error')
OUT['rowsums_prime'] = dict(rows=prow, row7=prow[fr], zrow7=pzrow)
# an unrelated poster 91, as a calibration of how cheap '91' is
zbits = ''.join(f'{b:08b}' for b in URL).count('0')
print(f'calibration: URL zero-bit count = {zbits} (= len DBBI), one-bits = {192 - zbits}; unrelated to the +91 FE increase')

# ---- counterfactual insertions (ChatGPT claims)
H('1b. COUNTERFACTUAL INSERTIONS')
def zero_sum_slot(k1):                     # new zero-class marker becomes ordinal k1 (1b) of 25
    seq = cls24[:k1 - 1] + ['F'] + cls24[k1 - 1:]
    return sum(p for p, k in zip(P25, seq) if k in 'YF')
slot = {k: zero_sum_slot(k) for k in range(1, 26)}
print('zero-class sum by insertion slot (1b):', slot)
print('slots giving 570:', [k for k, v in slot.items() if v == 570])
yellow_rows0 = sum(x[1] for x in markers24 if x[3] == YELLOW)
cand = [(s, r, c) for s, r, c, col in cells if col in (WHITE, FE)]   # URL 0-bit, non-marker cells
rows = []
for s, r, c in cand:
    k1 = sum(1 for x in markers24 if x[0] < s) + 1
    z = slot[k1]; zr = yellow_rows0 + r
    rows.append((s, r, c, k1, z, zr, 14 * r + c))
c570 = [x for x in rows if x[4] == 570]
print(f'candidate (white or FE) cells: {len(cand)};  giving zero-sum 570: {len(c570)} ->',
      [(s, r, c) for s, r, c, *_ in c570])
both = [x for x in c570 if x[5] == x[6]]
print('of these, zero-class row sum (0b) == own row-major index (0b):', [(x[0], x[1], x[2], x[5]) for x in both])
allrow = [x for x in rows if x[5] == x[6]]
print('ALL candidate cells satisfying the row-sum==row-major condition alone:', [(x[0], x[1], x[2]) for x in allrow])
OUT['counterfactual'] = dict(slots570=[k for k, v in slot.items() if v == 570], cells570=len(c570),
                             cells570_rowcond=[x[:3] for x in both], rowcond_any=[x[:3] for x in allrow])

# look-elsewhere: how many index conventions could have "matched" FE, and how often a random cell matches one
def fe_index_family(r, c):
    return {'rm0': 14 * r + c, 'rm1': 14 * r + c + 1, 'cm0': 14 * c + r, 'cm1': 14 * c + r + 1}
def row_stat_family(extra):                # extra = inserted cell (s,r,c)
    out = {}
    for gname, base_sel in (('zero', [x for x in markers24 if x[3] == YELLOW]), ('blue', [x for x in markers24 if x[3] == BLUE]),
                            ('all', markers24)):
        sel = base_sel + ([extra] if gname in ('zero', 'all') else [])
        for ax in (1, 2):
            for b in (0, 1):
                out[f'{gname}-{"row" if ax == 1 else "col"}{b}'] = sum(x[ax] + b for x in sel)
    return out
def n_matches(s, r, c):
    stats, idx = row_stat_family((s, r, c, None)), fe_index_family(r, c)
    return sum(1 for v in stats.values() for w in idx.values() if v == w)
fe_m = n_matches(fs, fr, fc)
null_m = [n_matches(s, r, c) for s, r, c in cand if (s, r, c) != (fs, fr, fc)]
frac = sum(1 for m in null_m if m >= 1) / len(null_m)
print(f'\nLook-elsewhere: 12 coordinate-sum conventions x 4 index conventions = 48 equalities.')
print(f'  FE satisfies {fe_m};  fraction of OTHER candidate cells satisfying >=1: {frac:.3f} ({sum(1 for m in null_m if m >= 1)}/{len(null_m)})')
OUT['lookelsewhere_rowsum'] = dict(fe=fe_m, frac_other=frac)

# salient-number look-elsewhere for the 570 coincidence
SALIENT = {29, 63, 91, 104, 169, 195, 285, 479, 570, 765, 1225, 1238, 1539, 3079}
hit = [x for x in rows if x[4] in SALIENT or (1060 - x[4]) in SALIENT]
print(f'  cells whose zero-sum or blue-sum lands on a salient page/speech number {sorted(SALIENT)}: '
      f'{len(hit)}/{len(rows)} = {len(hit) / len(rows):.3f}; values hit: {sorted(Counter((x[4], 1060 - x[4]) for x in hit).items())}')
OUT['lookelsewhere_570'] = len(hit) / len(rows)

H('2. DEPENDENCY — is 570 = len(FAED) independent of the poster->DBBI link?')
# DBBI only sees the colour sequence. Any FE slot giving DBBI's first-23 serial sequence is DBBI-compatible.
dbbi_seq = None
def serial_first23(k1):
    seq = cls24[:k1 - 1] + ['F'] + cls24[k1 - 1:]
    return ''.join('Y' if x == 'Y' else 'B' for x in seq)[:23]
compat_slots = [k for k in range(1, 26) if serial_first23(k) == serial_first23(21)]
compat_cells = [x for x in rows if x[3] in compat_slots]
p570 = sum(1 for x in compat_cells if x[4] == 570) / len(compat_cells)
byte_cells = [x for x in rows if x[0] // 8 == fs // 8]          # per-byte reading: FE must sit inside byte 20
print(f'DBBI-compatible slots (serial): {compat_slots}; white cells there: {[x[0] for x in compat_cells]} '
      f'zero25 values {[x[4] for x in compat_cells]}')
print(f'P(zero25 = 570 | serial DBBI-compatible, uniform cell) = {p570:.3f}  -> {-math.log2(p570):.2f} bits')
print(f'per-byte reading: FE confined to byte 20 zero bits {[x[0] for x in byte_cells]} -> zero25 {[x[4] for x in byte_cells]} (forced)')
print('FE classification required by each claimed match:  DBBI 83-cell 23/23 -> FE counts as "b" (blue-like);'
      '  570 partition -> FE counts as zero-class (yellow-like).')
print(f'  check: FE as blue in the 25-prime partition gives zero = {sum(p for p, k in zip(P25, sched) if k == "Y")}, '
      f'blue = {sum(p for p, k in zip(P25, sched) if k in "BF")};  FE as "be" in DBBI breaks marker 21 (DBBI has "b").')
OUT['dependency'] = dict(compat_slots=compat_slots, p570_given_dbbi=p570)

# ----------------------------------------------------------------------------- speech audit
H('1c. SPEECH AUDIT')
pk = [m.start() for m in re.finditer('privatekey', speech)]
print('len', len(speech), '| privatekey at', pk, '| first primes tiling from 479:',
      [speech[479:481], speech[481:484], speech[484:489]])
blocks, off = [], 479
for i, (p, k) in enumerate(zip(P25, sched)):
    blocks.append(dict(ord1=i + 1, prime=p, cls=k, s=specials[i][0], r=specials[i][1], c=specials[i][2], a=off, b=off + p)); off += p
print('25 prime blocks tile speech[479:%d] (len %d) exactly:' % (off, len(speech)), off == len(speech))
feb = [b for b in blocks if b['cls'] == 'F'][0]
print(f"F block speech[{feb['a']}:{feb['b']}] = {speech[feb['a']:feb['b']]}")
for w in ('youyou', 'mequite', 'fourty', 'yourselfself', 'ciaobellao'):
    print(f'  quirk {w!r} at', [m.start() for m in re.finditer(w, speech)])
OUT['speech'] = dict(privatekey=pk, tiling_end=off, fe_block=[feb['a'], feb['b']])

# ----------------------------------------------------------------------------- 3. FAED Bifid
H('3. FAED BIFID — plaintext M and both segmentations')
ALPHA = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
Q = ''.join(dict.fromkeys(DBBI.upper() + ALPHA))
print('square (keyword = DBBI first occurrences):', ' '.join(Q[i:i + 5] for i in range(0, 25, 5)))
pos = {ch: divmod(i, 5) for i, ch in enumerate(Q)}
def bifid_decode(ct):
    seq = [v for ch in ct for v in pos[ch]]; n = len(ct)
    return ''.join(Q[5 * seq[j] + seq[n + j]] for j in range(n))
def bifid_encode(pt):
    seq = [pos[ch][0] for ch in pt] + [pos[ch][1] for ch in pt]
    return ''.join(Q[5 * seq[2 * k] + seq[2 * k + 1]] for k in range(len(pt)))
M = bifid_decode(FAED.upper())
rt = bifid_encode(M) == FAED.upper()
print('M[:40] =', M[:40], '| sha256', sha(M)[:16], '(ledger 0c5d984f90e9baef) | round trip M->FAED exact:', rt)
assert M.startswith('BTCSEED') and rt and sha(M).startswith('0c5d984f90e9baef')
# coordinate law, verified exhaustively: FAED[k] = Q[row(M2k), row(M2k+1)], FAED[285+k] = Q[col(M2k), col(M2k+1)]
law = all(FAED.upper()[k] == Q[5 * pos[M[2 * k]][0] + pos[M[2 * k + 1]][0]] and
          FAED.upper()[285 + k] == Q[5 * pos[M[2 * k]][1] + pos[M[2 * k + 1]][1]] for k in range(285))
print('coordinate law (ciphertext half 1 = plaintext ROWS, half 2 = plaintext COLS) holds for all 285 k:', law)
even, odd = M[0::2], M[1::2]
print('even-index stream alphabet', ''.join(sorted(set(even))), '| odd-index stream alphabet size', len(set(odd)))
io_pos = [i for i in range(1, 570, 2) if M[i] in 'IO']
print(f"I/O in odd stream: I={sum(M[i] == 'I' for i in io_pos)} O={sum(M[i] == 'O' for i in io_pos)}; "
      f"I/O in even stream: {sum(1 for i in range(0, 570, 2) if M[i] in 'IO')}; total I in M {M.count('I')}, O {M.count('O')}")

zero_blocks = [b for b in blocks if b['cls'] in 'YF']
bounds = [0]
for b in zero_blocks: bounds.append(bounds[-1] + b['prime'])
print('zero-class primes', [b['prime'] for b in zero_blocks], '-> boundaries', bounds)
gem_odd, gem_even, table = [], [], []
for j, (b, x0, x1) in enumerate(zip(zero_blocks, bounds, bounds[1:])):
    od = [i for i in range(x0, x1) if i % 2 == 1]; ev = [i for i in range(x0, x1) if i % 2 == 0]
    rem = [(i, M[i]) for i in od if M[i] in 'IO']
    gem_odd.append(len(od) - len(rem)); gem_even.append(len(ev) - sum(1 for i in ev if M[i] in 'IO'))
    row = dict(block=j, marker_ord1=b['ord1'], spiral=b['s'], rc=(b['r'], b['c']), colour={'Y': 'yellow', 'F': 'FEFEFE'}[b['cls']],
               prime=b['prime'], speech_span=(b['a'], b['b']), speech=speech[b['a']:b['b']], M_span=(x0, x1), M=M[x0:x1],
               FAED_ct_domain=FAED[x0:x1], ct_rows_window=(x0 // 2, (x1 + 1) // 2), ct_cols_window=(285 + x0 // 2, 285 + (x1 + 1) // 2),
               even_stream=''.join(M[i] for i in ev), odd_stream=''.join(M[i] for i in od), removed=rem,
               n_even=len(ev), n_odd=len(od), n_odd_after_IO=len(od) - len(rem))
    table.append(row)
print('per-block odd-stream counts after removing I/O :', gem_odd, 'sum', sum(gem_odd))
print('per-block even-stream counts after removing I/O:', gem_even, 'sum', sum(gem_even))
GEM = [4, 12, 11, 23, 28, 33, 32, 37, 34, 42]
print("Gemini's reported lengths                       :", GEM, 'sum', sum(GEM), '-> matches odd stream:', gem_odd == GEM)
OUT['bifid'] = dict(gemini_lengths_reproduced=gem_odd == GEM, io_odd=len(io_pos), law=law)

print('\nFOUR-OBJECT ALIGNMENT TABLE (plaintext-domain segmentation; global parity preserved)')
for t in table:
    print(f"\n[block {t['block']}] marker #{t['marker_ord1']} s={t['spiral']} rc={t['rc']} {t['colour']} p={t['prime']}  "
          f"speech{t['speech_span']}  M{t['M_span']}  ct-rows FAED[{t['ct_rows_window'][0]}:{t['ct_rows_window'][1]}] "
          f"ct-cols FAED[{t['ct_cols_window'][0]}:{t['ct_cols_window'][1]}]")
    print('   speech :', t['speech'])
    print('   M      :', t['M'])
    print('   FAED   :', t['FAED_ct_domain'], '(ciphertext-domain slice, Round-10 reading)')
    print(f"   even({t['n_even']}) :", t['even_stream'])
    print(f"   odd({t['n_odd']})  :", t['odd_stream'], '| removed', t['removed'], '| kept', t['n_odd_after_IO'])

# ----------------------------------------------------------------------------- pre-registered structural tests
H('6. PRE-REGISTERED STRUCTURAL TESTS (fixed before scoring; seeds fixed)')
def mi(x, y):
    n = len(x); jx, cx, cy = Counter(zip(x, y)), Counter(x), Counter(y)
    return sum(v / n * math.log2(v * n / (cx[a] * cy[b])) for (a, b), v in jx.items())
zero_speech = ''.join(speech[b['a']:b['b']] for b in zero_blocks)
assert len(zero_speech) == 570
def mi_suite(zs):
    return dict(M=mi(zs, M), M_even=mi(zs[0::2], even), M_odd=mi(zs[1::2], odd), FAED=mi(zs, FAED))
obs = mi_suite(zero_speech)
# null A: circular shifts of the partner sequence
shiftnull = {k: [] for k in obs}
for sh in range(1, 570):
    zs = zero_speech[sh:] + zero_speech[:sh]
    for k, v in mi_suite(zs).items(): shiftnull[k].append(v)
# null B: arbitrary 10-of-25 prime subsets summing to 570 (other poster colourings)
subsets = [cmb for cmb in combinations(range(25), 10) if sum(P25[i] for i in cmb) == 570]
actual = tuple(i for i, k in enumerate(sched) if k in 'YF')
rng = random.Random(61); sample = rng.sample([s for s in subsets if s != actual], min(2000, len(subsets) - 1))
partnull = {k: [] for k in obs}
for cmb in sample:
    zs = ''.join(speech[blocks[i]['a']:blocks[i]['b']] for i in cmb)
    for k, v in mi_suite(zs).items(): partnull[k].append(v)
print(f'10-of-25 prime subsets with sum 570: {len(subsets)} (actual poster subset is one); sampled {len(sample)} others')
print(f"{'pairing':8s} {'obs MI':>8s} {'shift p':>8s} {'partition p':>12s}")
mi_res = {}
for k in obs:
    p1 = (1 + sum(v >= obs[k] for v in shiftnull[k])) / (1 + len(shiftnull[k]))
    p2 = (1 + sum(v >= obs[k] for v in partnull[k])) / (1 + len(partnull[k]))
    mi_res[k] = (obs[k], p1, p2); print(f'{k:8s} {obs[k]:8.4f} {p1:8.4f} {p2:12.4f}')
OUT['mi'] = mi_res

# functional-dependence check: could M (or its odd stream) be a fixed function of the paired speech letter?
def conflicts(x, y):
    d = {}
    for a, b in zip(x, y): d.setdefault(a, Counter())[b] += 1
    return sum(sum(c.values()) - max(c.values()) for c in d.values())
print('letter-function conflicts (0 = M is a fixed function of speech letter): M', conflicts(zero_speech, M),
      '| odd', conflicts(zero_speech[1::2], odd), '| even', conflicts(zero_speech[0::2], even))

# I/O placement
oddpos = list(range(1, 570, 2)); n_pr = sum(1 for i in oddpos if i in PR); k_pr = sum(1 for i in io_pos if i in PR)
def hyper_sf(k, N, K, n):
    return sum(math.comb(K, j) * math.comb(N - K, n - j) for j in range(k, min(K, n) + 1)) / math.comb(N, n)
print(f'I/O at prime global index: {k_pr}/{len(io_pos)} (prime odd slots {n_pr}/285, expected {len(io_pos) * n_pr / 285:.2f}); '
      f'one-sided hypergeometric p = {hyper_sf(k_pr, 285, n_pr, len(io_pos)):.4f}')
def chi_blocks(bnds):
    tot_odd = sum(1 for i in oddpos); exp_rate = len(io_pos) / tot_odd; chi = 0
    for x0, x1 in zip(bnds, bnds[1:]):
        n = sum(1 for i in range(x0, x1) if i % 2); o = sum(1 for i in io_pos if x0 <= i < x1); e = n * exp_rate
        chi += (o - e) ** 2 / e if e else 0
    return chi
chi_obs = chi_blocks(bounds); lens = [b['prime'] for b in zero_blocks]; cn = []
for _ in range(5000):
    L = lens[:]; rng.shuffle(L); bb = [0]
    for l in L: bb.append(bb[-1] + l)
    cn.append(chi_blocks(bb))
print(f'I/O density across the 10 blocks: chi2 = {chi_obs:.3f}; permuted-order null p = {(1 + sum(v >= chi_obs for v in cn)) / 5001:.4f}')
OUT['io'] = dict(prime_p=hyper_sf(k_pr, 285, n_pr, len(io_pos)), chi_p=(1 + sum(v >= chi_obs for v in cn)) / 5001)

# ----------------------------------------------------------------------------- 4. DBBI
H('4. DBBI FROM FIRST PRINCIPLES')
def parses(field):
    out = []
    def rec(o, cell, toks):
        if o == len(field): out.append((cell - 1, toks)); return
        if cell in PR:
            for t in ('b', 'be'):
                if field.startswith(t, o): rec(o + len(t), cell + 1, toks + [(cell, o, t)])
        else: rec(o + 1, cell + 1, toks + [(cell, o, field[o])])
    rec(0, 1, []); return out
ps = parses(DBBI)
for cells_n, toks in ps:
    mk = [t for t in toks if t[0] in PR]; ordn = ''.join(t[2] for t in toks if t[0] not in PR)
    seq = ''.join('Y' if t[2] == 'be' else 'B' for t in mk)
    print(f'parse ends at logical cell {cells_n}: {len(mk)} markers ({seq.count("B")} b / {seq.count("Y")} be) seq {seq}; '
          f'{len(ordn)} ordinary letters')
    print('   marker raw offsets      :', [t[1] for t in mk])
    print('   raw offsets in 7x13 (r,c):', [divmod(t[1], 13) for t in mk])
    print('   ordinary payload        :', ordn)
serial = ''.join('Y' if k == 'Y' else 'B' for k in sched)
perbyte = ''.join('B' if (i == fs // 8 or k == 'B') else 'Y' for i, k in enumerate(cls24))
print('poster serial schedule (F as B):', serial, '| per-byte schedule (F flips its byte):', perbyte)
for cells_n, toks in ps:
    seq = ''.join('Y' if t[2] == 'be' else 'B' for t in toks if t[0] in PR)
    print(f'  parse {cells_n}: agrees with serial[:23] {sum(a == b for a, b in zip(seq, serial))}/23, per-byte[:23] '
          f'{sum(a == b for a, b in zip(seq, perbyte))}/23; per-byte first-23 split {perbyte[:23].count("B")}B/{perbyte[:23].count("Y")}Y')
bits = MSL.translate(str.maketrans('ab', '01'))
print('matrixsumlist field:', len(MSL), 'letters =', len(MSL) // 8, 'bytes ->', bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)))

# ----------------------------------------------------------------------------- 5. speech construction (film diff)
H('5. SPEECH CONSTRUCTION — where the film text was edited, and what the alignments need')
# Film-vs-speech word edits were identified by AppleLamps (architect_substitution_audit.json, SequenceMatcher on the
# springfieldspringfield transcript). Here each pre-479 edit is located by a UNIQUE context string and reverted, so
# the film-faithful prefix length is computed, not assumed.
REVERT = [('programmingofthispuzzle', 'programmingofthematrix'), ('effortsihavebeen', 'effortsivebeen'),
          ('burdentosedulouslyavoidit', 'burdenassiduouslyavoided'), ('hereyouyouhavent', 'hereyouhavent'),
          ('questionmequite', 'questionquite')]
bridge = speech.index('pleaseifyoufindaway')
film_part = speech[:bridge]
for new, old in REVERT:
    assert film_part.count(new) == 1, new
    print(f'  edit @{speech.index(new):4d}: {old!r:28s} -> {new!r:28s} delta {len(new) - len(old):+d}')
    film_part = film_part.replace(new, old)
print(f'  creator bridge speech[{bridge}:479] = {speech[bridge:479]!r} ({479 - bridge} letters)')
print(f'  479 = film-faithful prefix {len(film_part)} + edits {bridge - len(film_part)} + bridge {479 - bridge}')
print('  speaker-tag reading: only kept Neo line + Architect reply ->', speech[335:380])
tail_free = len(speech) - 479
print(f'  tail after 479 is creator-authored except re-used film sentences; its length {tail_free} = sum(first 25 primes) {sum(P25)}')
print(f"  end-of-speech quirks: 'yourselfself'@{speech.index('yourselfself')} (+4 if 'self' doubled), trailing 'o' of 'ciaobellao'@1538 (+1)")
# look-elsewhere for E2: how many lengths T in a window are pair-sums of poster-derived numbers known BEFORE the speech?
V = sorted({sum(first_primes(n)) for n in range(20, 27)} | {y24, b24, z25, b25, sum(p for p, k in zip(P25, sched) if k == 'Y'), fe_prime,
            z25 - y24, 86, 101, 91, 24, 25, 15, 9})
reach = {a + b for a in V for b in V} | set(V)
win = range(1300, 1801)
f = sum(1 for T in win if T in reach) / len(win)
print(f'  look-elsewhere: vocabulary of {len(V)} poster numbers {V}')
print(f'  fraction of lengths T in [1300,1800] expressible as v or v1+v2: {f:.3f}  (1539 expressible: {1539 in reach})')
OUT['e2_lookelsewhere'] = f

# ----------------------------------------------------------------------------- cosmic duality bytes
H('8. COSMIC DUALITY canonical bytes')
held = ''.join((WORK / 'cosmic-duality.txt').read_text().split())
raw = base64.b64decode(held)
print('work/cosmic-duality.txt == page textarea #2:', held == COSMIC, '| decoded', len(raw), 'bytes, Salted__ header:',
      raw[:8] == b'Salted__', '| body % 16 =', (len(raw) - 16) % 16, '| sha256(b64)', sha(held)[:16])
OUT['cosmic'] = dict(match_page=held == COSMIC, nbytes=len(raw), sha=sha(held))

# ----------------------------------------------------------------------------- provenance (exports read as data)
H('7. PROVENANCE — creator account user9815232 in the raw Telegram export')
exp = DATA / 'downloads/applelamps-puzle/transcripts/puzzle-telegram-transcript.json'
if exp.exists():
    msgs = {m['id']: m for m in json.loads(exp.read_text())['messages']}
    def txt(m):
        t = m.get('text'); return ''.join(x if isinstance(x, str) else x.get('text', '') for x in t) if isinstance(t, list) else (t or '')
    import datetime as dt
    def ts(u): return dt.datetime.fromtimestamp(int(u), dt.timezone.utc).strftime('%Y-%m-%d %H:%M') if u else '-'
    for i in (1710, 5952, 5960, 5966, 6497, 8000, 8330, 8446, 9599, 39224, 66961, 66962):
        m = msgs.get(i)
        if not m: continue
        print(f"#{i} {ts(m['date_unixtime'])} from_id={m.get('from_id')} edited={ts(m.get('edited_unixtime'))} reply_to={m.get('reply_to_message_id')}")
        print('    ', txt(m)[:230].replace('\n', ' / '))
    b = ''.join(ch for ch in txt(msgs[8446]) if ch in '01')
    dec = ''.join(chr(int(b[k:k + 8][::-1], 2)) for k in range(0, len(b) - 7, 8))
    print('#8446 bit-reversed bytes ->', dec)
    q = msgs.get(7682)
    print('pre-edit corroboration of #6497: solver copy #7682 (2021-05-20) identical text:', txt(q) == txt(msgs[6497]) if q else None)

json.dump(OUT, open(Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/dev/null'), 'w'), indent=1, default=str)
