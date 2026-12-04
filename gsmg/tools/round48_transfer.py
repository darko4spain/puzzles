#!/usr/bin/env python3
"""ROUND-48 — Rickroll-convention transfer. Prereg: notes-transfer-round48-2026-12-03.md.
No AES/passwords/keys. Run with python3 -I."""
import collections, hashlib, itertools, os, random, string
random.seed(20261205)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(BASE, p)).read()
HEAD = R('data/testnetbtc/reproduction/results/dbbi.txt').strip()
MID = R('data/testnetbtc/reproduction/results/faed.txt').strip()
PIN = R('data/testnetbtc/reproduction/results/bifid_full.txt').strip()
SPEECH = R('data/testnetbtc/reproduction/results/phase32_speech.txt')
assert hashlib.sha256(HEAD.encode()).hexdigest().startswith('71fe4625')
assert hashlib.sha256(MID.encode()).hexdigest().startswith('066191b4')
assert hashlib.sha256(PIN.encode()).hexdigest().startswith('0c5d984f')
B1 = R('data/downloads/applelamps-telegram-2026-12-03/extracted/rickroll_blob1.txt').strip()
B2 = R('data/downloads/applelamps-telegram-2026-12-03/extracted/rickroll_blob2.txt').strip()
AI = set('abcdefghi')

def bin2asc(b):
    n = len(b) - len(b) % 8
    return ''.join(chr(int(b[i:i + 8], 2)) for i in range(0, n, 8))

# ================= A: exact Rickroll data-flow =================
print('=== A. RICKROLL EXACT DATA-FLOW ===')
a1 = bin2asc(B1)           # 512 chars, physical order
r1 = a1[::-1]              # reading order (whole-fragment reversal)
i_c = r1.find('hjdwvw'); i_p = r1.find('|')
seg_bin, seg_cz, seg_pl = r1[:i_c], r1[i_c:i_p], r1[i_p:]
print('blob1: %d bits -> %d ASCII; REVERSED reading splits at charset transitions:' % (len(B1), len(a1)))
print('  [0:%d)   payload-fragment: %d chars of "0"/"1" (= %d bits, mod8=%d)'
      % (i_c, len(seg_bin), len(seg_bin), len(seg_bin) % 8))
print('  [%d:%d) hint segment (caesar+3), %d chars: %r' % (i_c, i_p, len(seg_cz), seg_cz))
print('  [%d:%d) hint segment (plain, "|"-delimited), %d chars: %r'
      % (i_p, len(r1), len(seg_pl), seg_pl))
a2 = bin2asc(B2)
j = next(k for k, ch in enumerate(a2) if ch not in '01')
f2, instr = a2[:j], a2[j:]
print('blob2: %d bits -> %d ASCII: [0:%d) payload-fragment %d bits (mod8=%d); [%d:%d) '
      'instruction %r (caesar-3 -> %r -> reversed = "reverse")'
      % (len(B2), len(a2), j, j, j % 8, j, len(a2), instr,
         ''.join(chr((ord(c) - 97 - 3) % 26 + 97) for c in instr)))
p2 = bin2asc(f2[::-1]); p1 = bin2asc(seg_bin)
print('fragments after hint DELETION (contiguous segments removed, nothing zeroed):')
print('  blob2-frag REVERSED ->', repr(p2), '(carries the tag => HEAD of join)')
print('  blob1-frag forward  ->', repr(p1))
joined = p2 + p1
print('join = blob2-part + blob1-part (REVERSE of posting order; order fixed by the tag):')
print(' ', repr(joined))
import base64
url = base64.b64decode(joined[6:]).decode()
print('  tag "BASE64" names the final decode; strip tag -> %r' % url)
print('Q1 boundaries: charset-class transitions (0/1 vs letters) + one explicit "|" delimiter.')
print('Q2 hints removed AFTER decoding their container layer, BEFORE decoding the payload layer.')
print('Q3 length validation: surviving fragments are the only segments with length mod 8 == 0 '
      '(%d, %d); joined b64 len %d -> valid padding -> %d-byte URL.'
      % (len(seg_bin), j, len(joined) - 6, len(url)))
print('Q4 join: NOT physical order; the tag-bearing fragment leads; one fragment also needs an '
      'embedded per-fragment instruction (reverse) first.')
print('Q5 BASE64 tag: simultaneously (a) instruction naming the next decode, (b) verification '
      'marker (reads correctly only if reversal+join were right), (c) order anchor.')

# ================= C1: certified DBBI parse -> payload60 =================
print('\n=== C. DBBI 83-cell parse -> payload60 (exact positions) ===')
PRIMES83 = [p for p in range(2, 84) if all(p % q for q in range(2, int(p ** .5) + 1))]
def parses(s, ncell):
    out = []
    def rec(cell, pos, markers, ordinary):
        if cell > ncell:
            if pos == len(s): out.append((markers[:], ordinary[:]))
            return
        if pos >= len(s): return
        if cell in PRIMES83:
            if s[pos] != 'b': return
            if pos + 1 < len(s) and s[pos + 1] == 'e':
                markers.append((cell, pos, 'be')); rec(cell + 1, pos + 2, markers, ordinary); markers.pop()
            markers.append((cell, pos, 'b')); rec(cell + 1, pos + 1, markers, ordinary); markers.pop()
        else:
            ordinary.append((cell, pos, s[pos])); rec(cell + 1, pos + 1, markers, ordinary); ordinary.pop()
    rec(1, 0, [], [])
    return out
P = parses(HEAD.lower(), 83)
good = [p for p in P if sum(1 for *_, m in p[0] if m == 'be') == 8]
print('83-cell parses: %d total; with 8 "be": %d (certified R9 parse)' % (len(P), len(good)))
markers, ordinary = good[0]
pay = ''.join(ch for *_, ch in ordinary)
pos60 = [pos for _, pos, _ in ordinary]
print('payload60 =', pay)
print('dbbi source positions:', pos60)
bits = ''.join('1' if m == 'be' else '0' for *_, m in markers)
v1, v2 = int(bits, 2), int(bits.replace('0', 'x').replace('1', '0').replace('x', '1'), 2)
TNUM = {7, 15, 16, 23, 25, 60, 73, 83, 84, 91, 169, 253, 256, 285, 479, 484, 490, 497, 963, 1060, 1225, 570, 3079}
print('P4 b/be 23-bit channel (prime-slot order): %s  be=1:%d  be=0:%d; checkpoint hits: %s'
      % (bits, v1, v2, sorted({v1, v2} & TNUM) or 'NONE'))

# ================= C2: token offsets in speech =================
print('\n=== token offsets in phase32_speech ===')
low = SPEECH.lower()
for tok in ['matrixsumlist', 'lastwordsbeforearchichoice', 'thispassword', 'enter',
            'theseedisplanted', 'returntothesourcecodes', 'privatekey']:
    offs = [k for k in range(len(low)) if low.startswith(tok, k)]
    print('  %-26s %s' % (tok, offs))

# ================= B/P1: fill-letter delimiters in bifid_full =================
print('\n=== P1. fill letters (K-Z) as delimiters in bifid_full ===')
def sq_from(o): return o + ''.join(c for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ' if c not in o)
def decode(sq25, text):
    coord = {ch: (i // 5, i % 5) for i, ch in enumerate(sq25)}
    d = []
    for ch in text.upper():
        r, c = coord[ch]; d.append(r); d.append(c)
    n = len(text)
    rows, cols = d[:n], d[n:]
    return ''.join(sq25[rows[i] * 5 + cols[i]] for i in range(n))
HEADER8 = ['DBIFGCEHA', 'DBIFHCEGA', 'DCGAHBEIF', 'DCHAGBEIF',
           'EBIFGCDHA', 'EBIFHCDGA', 'ECGAHBDIF', 'ECHAGBDIF']
AIU = set('ABCDEFGHI')
fillpos = {}
for hq in HEADER8:
    out = decode(sq_from(hq), MID)
    if hq == 'DBIFHCEGA': assert out == PIN
    fillpos[hq] = [k for k, ch in enumerate(out) if ch not in AIU]
true_f = fillpos['DBIFHCEGA']
inter = set.intersection(*[set(v) for v in fillpos.values()])
union = set.union(*[set(v) for v in fillpos.values()])
print('fill count true square: %d; shared across all 8: %d; union: %d '
      '(-> fill positions are %s across the header class)'
      % (len(true_f), len(inter), len(union),
         'INVARIANT' if len(inter) == len(union) else 'representation-dependent'))
def seglens(fp, n=570):
    cuts = [-1] + list(fp) + [n]
    return [cuts[i + 1] - cuts[i] - 1 for i in range(len(cuts) - 1)]
sl = seglens(true_f)
hits = [v for v in sl if v in TNUM]
print('true-square fill positions:', true_f)
print('segment lengths (%d segs):' % len(sl), sl)
print('checkpoint-length segments: %d %s' % (len(hits), sorted(collections.Counter(hits).items())))
M_real = len(hits)
free_idx = [i for i in range(570) if i not in (0, 1, 2, 3, 285, 286, 287, 288)]
letters = [MID[i] for i in free_idx]
ge = 0; dist = collections.Counter()
for _ in range(200):
    random.shuffle(letters)
    t = list(MID)
    for i, v in zip(free_idx, letters): t[i] = v
    out = decode(sq_from('DBIFHCEGA'), ''.join(t))
    fp = [k for k, ch in enumerate(out) if ch not in AIU]
    m = sum(1 for v in seglens(fp) if v in TNUM)
    dist[m] += 1
    if m >= M_real: ge += 1
print('P1 controls (200 pin-preserving shuffles): hit-count dist %s; P(M>=%d) = %.3f'
      % (dict(sorted(dist.items())), M_real, ge / 200))

# ================= B/P2: E-stream as binary->ASCII =================
print('\n=== P2. restricted channel E-stream as binary ===')
def estream(sq25, text):
    coord = {ch: (i // 5, i % 5) for i, ch in enumerate(sq25)}
    E = []
    for k in range(285):
        E.append((coord[text[k].upper()][0], coord[text[285 + k].upper()][0]))
    return E
ET = estream(sq_from('DBIFHCEGA'), MID)   # list of (r1,r2), each in 0..1 effectively? r in 0..4
# restricted channel: row-parts of header square outputs lie in {0,1} rows (corner classes).
# encode per R45: E_k = square letter at 5*r1+r2; here use raw (r1,r2) both in {0,1} for a-i inputs
assert all(r1 < 2 and r2 < 2 for r1, r2 in ET)
sym = [2 * r1 + r2 for r1, r2 in ET]      # 0..3 per record == B/C/D/E classes
cen = collections.Counter(sym)
print('symbol census (00,01,10,11):', [cen[i] for i in range(4)])
def maxprint(bitstr):
    best = 0
    for off in range(8):
        s = bin2asc(bitstr[off:])
        run = cur = 0
        for ch in s:
            cur = cur + 1 if 32 <= ord(ch) < 127 else 0
            best = max(best, cur)
    return best
def best_over_maps(sym):
    best = 0
    for perm in itertools.permutations(['00', '01', '10', '11']):
        b = ''.join(perm[v] for v in sym)
        best = max(best, maxprint(b), maxprint(b[::-1]))
    return best
real = best_over_maps(sym)
ge2 = 0; dist2 = collections.Counter()
s2 = sym[:]
for _ in range(200):
    random.shuffle(s2)
    m = best_over_maps(s2)
    dist2[m] += 1
    if m >= real: ge2 += 1
print('P2 longest printable run, real = %d bytes; controls dist %s; P(>=real) = %.3f'
      % (real, dict(sorted(dist2.items())), ge2 / 200))

# ================= B/P3: instruction words at tails =================
print('\n=== P3. a-i words, tails and reversed ===')
words = set()
try:
    for w in open('/usr/share/dict/words'):
        w = w.strip().lower()
        if len(w) >= 4 and set(w) <= AI: words.add(w)
except FileNotFoundError:
    pass
print('a-i dictionary words len>=4: %d' % len(words))
def scan(name, text):
    t = text.lower()
    f = [(w, k) for w in words for k in range(len(t)) if t.startswith(w, k)]
    rv = [(w, k) for w in words for k in range(len(t)) if t.startswith(w[::-1], k)]
    f5 = [(w, k) for w, k in f if len(w) >= 5]; r5 = [(w, k) for w, k in rv if len(w) >= 5]
    print('  %-12s len%4d: fwd>=5 %s | rev>=5 %s | tail-12 %r (rev %r)'
          % (name, len(t), sorted(f5), sorted(r5), t[-12:], t[-12:][::-1]))
    return len([x for x in f if len(x[0]) >= 5]) + len([x for x in rv if len(x[0]) >= 5])
ai_proj = ''.join(ch for ch in PIN if ch in AIU)
n_real = 0
for nm, tx in [('HEAD', HEAD), ('payload60', pay), ('FAED', MID), ('out-aiproj', ai_proj)]:
    n_real += scan(nm, tx)
ge3 = 0
mm = list(MID)
for _ in range(200):
    random.shuffle(mm)
    t = ''.join(mm).lower()
    c = sum(1 for w in words if len(w) >= 5 for k in range(len(t))
            if t.startswith(w, k) or t.startswith(w[::-1], k))
    if c >= n_real - 0: ge3 += 1   # conservative: compare FAED-sized null to TOTAL real count
print('P3 total len>=5 hits (all four objects) = %d; 200 FAED-shuffle nulls with count >= that: %d'
      % (n_real, ge3))
print('\nDONE')
