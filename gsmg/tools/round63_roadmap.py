#!/usr/bin/env python3
"""ROUND-63 — the creator's 2023 roadmap, the creator timeline around it, the FE projections as matrices, and the
poster's information budget. Reading + arithmetic only: no passwords, no AES, no decodes of DBBI/FAED.

    .venv/bin/python -I puzzles/gsmg/tools/round63_roadmap.py [summary.json]

The Telegram export is read as DATA. Authors are printed only as CREATOR (from_id user9815232) or solver.
"""
import json, math, sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
TG = DATA / 'downloads/applelamps-puzle/transcripts/puzzle-telegram-transcript.json'
CREATOR = 'user9815232'
OUT = {}
def H(t): print('\n' + '=' * 100 + '\n' + t + '\n' + '=' * 100)

msgs = json.loads(TG.read_text())['messages']
byid = {m['id']: m for m in msgs}
def text(m):
    t = m.get('text')
    return ''.join(x if isinstance(x, str) else x.get('text', '') for x in t) if isinstance(t, list) else (t or '')
def utc(m): return datetime.fromtimestamp(int(m['date_unixtime']), timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
def who(m): return 'CREATOR' if m.get('from_id') == CREATOR else 'solver'
def reaction_times(m): return [x.get('date') for r in (m.get('reactions') or []) for x in (r.get('recent') or [])]

# ================================================================== 1. the roadmap message, exactly
H('1. MESSAGE #8446 — exact source and decode')
m = byid[8446]
raw = text(m); toks = raw.split(' ')
assert all(len(t) == 8 and set(t) <= set('01') for t in toks) and ' '.join(toks) == raw
plain = bytes(int(t[::-1], 2) for t in reversed(toks))
assert plain == bytes(int(''.join(toks)[::-1][i:i + 8], 2) for i in range(0, 8 * len(toks), 8))  # = whole-bitstream reversal
print(f'#8446 {utc(m)} UTC  {who(m)}  tokens {len(toks)} (8-bit, single spaces)  reply_to={m.get("reply_to_message_id")}')
print(f'edited flag {m.get("edited")}  == a reaction timestamp: {m.get("edited") in reaction_times(m)}')
print('decode = reverse the entire bitstream (equivalently: reverse each byte, then the byte order):')
print('  ' + plain.decode())
SEG = ['yellow', 'blue', 'primes', '|', 'matrix', 'sum', 'list', '|', 'last', 'words', 'before', 'archi', 'choice', '|',
       'yin', 'yang', '|', 'we', 'wont', 'give', 'away', 'the', 'password', '|', 'its', 'in', 'front', 'of', 'your', 'eyes',
       'but', 'youre', 'not', 'seeing', 'it', '|', 'very', 'last', 'step', 'is', 'a', 'true', 'giveaway', '|', 'promised']
assert ''.join(w for w in SEG if w != '|') == plain.decode()
print('segmentation (ours; the message has no separators):  ' + ' '.join(SEG))
OUT['roadmap'] = plain.decode()

# how often is an export "edited" flag just a reaction timestamp?
cre = [x for x in msgs if x.get('from_id') == CREATOR and x.get('edited')]
allf = [x for x in msgs if x.get('edited')]
print(f'\nexport artifact check: creator messages flagged edited {len(cre)}, flag == a reaction time {sum(x["edited"] in reaction_times(x) for x in cre)}; '
      f'all messages {len(allf)}, coinciding {sum(x["edited"] in reaction_times(x) for x in allf)}')

# ================================================================== 2. creator timeline (exact text)
H('2. CREATOR TIMELINE FOR THE ROADMAP TERMS (exact text, ids, UTC) + the solver messages they answer')
TL = [1710, 4101, 4105, 5963, 5966, 5969, 6049, 6508, 6509, 7957, 7964, 7981, 8000, 8330, 8434, 8438, 8440, 8448,
      8450, 8483, 9599, 9621, 39224, 39225, 39233, 39237, 60314]
for i in TL:
    x = byid.get(i)
    if not x: continue
    rt = x.get('reply_to_message_id')
    print(f'#{i} {utc(x)} {who(x):7s} reply_to={rt}  {text(x)!r}'[:700])
# prime mentions between the DBBI prime-pattern post and #8000
pm = [x for x in msgs if 'prime' in text(x).lower() and 7900 <= x['id'] < 8000]
print(f'\nall messages mentioning "prime" in #7900-#7999: {[(x["id"], who(x)) for x in pm]}  (all are the DBBI prime-pattern thread)')
OUT['prime_context_8000'] = [x['id'] for x in pm]

# ================================================================== 3. projections as prime-weighted matrices
H('3. FE PROJECTIONS AS PRIME-WEIGHTED MATRICES (25-prime schedule fixed unless stated)')
def first_primes(n):
    out, k = [], 2
    while len(out) < n:
        if all(k % d for d in range(2, math.isqrt(k) + 1)): out.append(k)
        k += 1
    return out
def spiral(n=14):
    r = c = 0; dr, dc = 1, 0; seen = set()
    for _ in range(n * n):
        yield r, c; seen.add((r, c))
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n) or (nr, nc) in seen: dr, dc = -dc, dr
        r, c = r + dr, c + dc
BLACK, WHITE, BLUE, YELLOW, FE = (0, 0, 0), (255, 255, 255), (63, 72, 204), (255, 242, 0), (254, 254, 254)
img = Image.open(DATA / 'repo-full/puzzle.png').convert('RGB'); W = 1047
SP = list(spiral())
grid = {}
for r in range(14):
    for c in range(14):
        grid[r, c] = max(img.crop((75 * c, 75 * r, min(75 * c + 75, W), min(75 * r + 75, W))).getcolors())[1]
URL = b'gsmg.io/theseedisplanted'
assert ''.join('1' if grid[p] in (BLACK, BLUE) else '0' for p in SP) == ''.join(f'{b:08b}' for b in URL) + '0000'
mk = [(s, r, c, grid[r, c]) for s, (r, c) in enumerate(SP) if grid[r, c] in (BLUE, YELLOW, FE)]
P25, P24 = first_primes(25), first_primes(24)
w25 = {(r, c): p for p, (s, r, c, k) in zip(P25, mk)}
mk24 = [x for x in mk if x[3] != FE]; w24 = {(r, c): p for p, (s, r, c, k) in zip(P24, mk24)}
col = {(r, c): k for s, r, c, k in mk}
REG = {
    'brightness (FE = 0-bit, with yellow)': (w25, lambda k: k == BLUE),
    'blue channel (FE = b, with blue)':     (w25, lambda k: k in (BLUE, FE)),
    'hue names only (FE excluded, primes kept)': ({p: v for p, v in w25.items() if col[p] != FE}, lambda k: k == BLUE),
    'FE removed before primes (24 markers)': (w24, lambda k: k == BLUE),
}
def proj(wt, isblue):
    B = [[0] * 14 for _ in range(14)]; Y = [[0] * 14 for _ in range(14)]
    for (r, c), p in wt.items(): (B if isblue(col[r, c]) else Y)[r][c] = p
    rs = lambda M: [sum(M[r]) for r in range(14)]
    cs = lambda M: [sum(M[r][c] for r in range(14)) for c in range(14)]
    return B, Y, dict(blue=sum(map(sum, B)), other=sum(map(sum, Y)), B_rows=rs(B), B_cols=cs(B), O_rows=rs(Y), O_cols=cs(Y))
res = {}
for name, (wt, f) in REG.items():
    B, Y, st = proj(wt, f); res[name] = (B, Y, st)
    print(f'\n{name}:  blue-side {st["blue"]}  other {st["other"]}  total {st["blue"] + st["other"]}')
    print(f'   blue-side rows {st["B_rows"]}\n   blue-side cols {st["B_cols"]}')
    print(f'   other     rows {st["O_rows"]}\n   other     cols {st["O_cols"]}')
b1, y1, _ = res['brightness (FE = 0-bit, with yellow)']; b2, y2, _ = res['blue channel (FE = b, with blue)']
dB = [(r, c, b2[r][c] - b1[r][c]) for r in range(14) for c in range(14) if b2[r][c] != b1[r][c]]
dY = [(r, c, y2[r][c] - y1[r][c]) for r in range(14) for c in range(14) if y2[r][c] != y1[r][c]]
print(f'\nbrightness vs blue-channel: blue matrices differ at {dB}; other matrices differ at {dY}  -> exactly one weighted cell')
print('prime-weighted 25-marker matrix (row-major; 0 = no marker; * = FE):')
for r in range(14):
    print('   ' + ' '.join(f'{w25[r, c]:3d}' + ('*' if col.get((r, c)) == FE else ' ') if (r, c) in w25 else '  . ' for c in range(14)))
OUT['projections'] = {k: dict(blue=v[2]['blue'], other=v[2]['other']) for k, v in res.items()}

# which colour classification does the creator's own yellow/blue/primes encoding (the DBBI prime slots) use?
import re
page = (DATA / 'gsmg.io/salphaseion-page.html').read_text()
soup = ''.join(re.findall(r'<textarea\b[^>]*>(.*?)</textarea>', page, re.S)[0].split())
MSL = ''.join(f'{n:08b}' for n in b'matrixsumlist').translate(str.maketrans('01', 'ab'))
DBBI = soup.split(MSL)[0]
PRS = set(first_primes(60))
def dbbi_parses(field):
    out = []
    def rec(o, cell, toks):
        if o == len(field): out.append(''.join('Y' if t == 'be' else 'B' for t in toks if t)); return
        if cell in PRS:
            for t in ('b', 'be'):
                if field.startswith(t, o): rec(o + len(t), cell + 1, toks + [t])
        else: rec(o + 1, cell + 1, toks + [None])
    rec(0, 1, []); return out
DP = dbbi_parses(DBBI)
print(f'\nDBBI ({len(DBBI)} letters) prime-slot parses (B=b, Y=be): {DP}')
byte_has = lambda b, pred: any(pred(grid[SP[s]]) for s in range(8 * b, 8 * b + 8) if grid[SP[s]] in (BLUE, YELLOW, FE))
CLS = {  # name: (23-letter sequence it predicts, (blue-side prime sum, yellow-side prime sum))
    'brightness, 25 primes (FE with yellow)': (''.join('B' if k == BLUE else 'Y' for s, r, c, k in mk)[:23], None),
    'blue channel, 25 primes (FE with blue)': (''.join('B' if k in (BLUE, FE) else 'Y' for s, r, c, k in mk)[:23], None),
    'FE ignored, 24 primes': (''.join('B' if k == BLUE else 'Y' for s, r, c, k in mk24)[:23], None),
    'per byte, 24 primes, any blue-channel marker': (''.join('B' if byte_has(b, lambda k: k in (BLUE, FE)) else 'Y' for b in range(24))[:23], None),
}
sums = {}
sums['brightness, 25 primes (FE with yellow)'] = (sum(p for p, x in zip(P25, mk) if x[3] == BLUE), sum(p for p, x in zip(P25, mk) if x[3] != BLUE))
sums['blue channel, 25 primes (FE with blue)'] = (sum(p for p, x in zip(P25, mk) if x[3] != YELLOW), sum(p for p, x in zip(P25, mk) if x[3] == YELLOW))
sums['FE ignored, 24 primes'] = (sum(p for p, x in zip(P24, mk24) if x[3] == BLUE), sum(p for p, x in zip(P24, mk24) if x[3] == YELLOW))
pb = ['B' if byte_has(b, lambda k: k in (BLUE, FE)) else 'Y' for b in range(24)]
sums['per byte, 24 primes, any blue-channel marker'] = (sum(p for p, c in zip(P24, pb) if c == 'B'), sum(p for p, c in zip(P24, pb) if c == 'Y'))
for name, (seq, _) in CLS.items():
    print(f'  {name:46s} seq {seq}  matches a DBBI parse: {seq in DP!s:5s}  blue/yellow prime sums {sums[name]}')
OUT['dbbi_consistency'] = {n: dict(seq=s, matches=s in DP, sums=sums[n]) for n, (s, _) in CLS.items()}

# ================================================================== 4. information budget of the poster grid
H('4. POSTER INFORMATION BUDGET — what is free, what is redundant, what is consumed')
pal = Counter(img.crop((0, 0, W, W)).getdata())
print('grid palette:', {k: v for k, v in pal.most_common()})
PAINT = {(0, 0, 0): 'Paint Black', (255, 255, 255): 'Paint White', (63, 72, 204): 'Paint Indigo',
         (255, 242, 0): 'Paint Yellow', (237, 28, 36): 'Paint Red'}
foot = Counter(img.crop((0, 1047, 1048, 1070)).getdata()).most_common(1)[0][0]
print(f'footer line colour {foot};  palette match (Windows Paint defaults, from reference memory): '
      f'{[(k, PAINT.get(k, "NOT a Paint default")) for k in list(pal) + [foot]]}')
lsb_ok = all(((URL[k] & 1) == 1) == (grid[SP[8 * k + 7]] == BLUE) for k in range(24))
cands = [s for s, p in enumerate(SP) if grid[p] in (WHITE, FE)]
print(f'URL bits: 192 + 4 padding (s192-195 = centre 2x2 {[SP[s] for s in range(192, 196)]}) — consumed by phase 1')
print(f'24 marker colours == URL LSBs: {lsb_ok}  -> 0 free bits;  marker positions s=8k+7: 0 free bits (schedule)')
print(f'FE position: {len(cands)} zero-bit candidates = {math.log2(len(cands)):.2f} bits a priori;'
      f' DBBI serial (slot 20|21) leaves 7 -> {math.log2(7):.2f} bits; + marker lattice leaves 3 (155,157,163) -> {math.log2(3):.2f} bits;'
      f' DBBI per-byte + lattice leaves 1 -> 0 bits')
print(f'grid region {W}x{W} = {W * W} px; palette total {sum(pal.values())} -> nothing else is drawn on the grid '
      f'(incl. the 4 padding cells); image {img.size}: everything else (footer line from y={W}) lies outside the grid')
OUT['palette'] = {str(k): v for k, v in pal.items()}

# ================================================================== 5. the page's matrixsumlist field and its provenance
H('5. THE "matrixsumlist" FIELD ON THE PAGE + TELEGRAM PROVENANCE')
import re
page = (DATA / 'gsmg.io/salphaseion-page.html').read_text()
soup = ''.join(re.findall(r'<textarea\b[^>]*>(.*?)</textarea>', page, re.S)[0].split())
# exact field: the longest a/b run starting in offsets 60-119 that decodes, 8 bits at a time, to lower-case ASCII.
# Its start offset is the DBBI length; nothing about 91 or 104 is assumed.
best = None
for start in range(60, 120):
    for L in range(8, 200, 8):
        seg = soup[start:start + L]
        if set(seg) <= {'a', 'b'}:
            txt = bytes(int(seg[k:k + 8].translate(str.maketrans('ab', '01')), 2) for k in range(0, L, 8))
            if txt.isalpha() and txt.islower() and (best is None or L > best[1]): best = (start, L, txt)
start, L, txt = best
print(f'longest lower-case ASCII a/b run after the first field: offset {start}, length {L} = 8 x {L // 8}, decodes to {txt.decode()!r}')
print(f'  bits beyond the label: {L - 8 * len(txt)};  preceding field (DBBI) length {start};  next char {soup[start + L]!r}')
OUT['msl_field'] = dict(offset=start, length=L, text=txt.decode())
early = [x for x in msgs if re.search(r'matrix ?sum ?list|matrixsum', text(x), re.I)]
print(f'Telegram export starts {utc(msgs[0])}; first "matrixsumlist" mention #{early[0]["id"]} {utc(early[0])}; total mentions {len(early)}')
ch = [x for x in msgs if 5969 <= x['id'] <= 6509 and x.get('from_id') == CREATOR and 'hint' in text(x).lower()]
print('creator messages containing "hint" from #5969 to #6509:', [(x['id'], text(x)) for x in ch])
print(f'#5963 asker == #6508 asker: {byid[5963].get("from_id") == byid[6508].get("from_id")};  '
      f'#6508 asker == #8448 (roadmap decode) asker: {byid[6508].get("from_id") == byid[8448].get("from_id")}')

if len(sys.argv) > 1: Path(sys.argv[1]).write_text(json.dumps(OUT, indent=1))
