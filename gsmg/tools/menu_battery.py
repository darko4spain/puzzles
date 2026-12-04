#!/usr/bin/env python3 -I
"""W-08 unlocked: the CipherTools menu battery over the BTCSEED output objects.

Menu (ciphertools.co.uk, 2021 Wayback, matches 2019 era): Affine, Amsco, Beaufort,
Bifid, Caesar, Hill, Playfair, Polybius, Porta, RailFence, Substitution,
Transposition, Vigenere. (Substitution = free-key, excluded except Atbash;
Polybius needs pair input, applied where natural; Hill limited to 2x2 brute on
short objects.)

Selftests: Beaufort decrypt of the known phase-3.2.1 block with THEMATRIXHASYOU
must start YOURLIFEISTHESUM; Bifid decrypt of FAED with DBIFHCEG must start
BTCSEED.

Scoring: quadgram-free heuristic = common-word scan + bigram ratio; milestone =
literal YINYANG/YINGYANG/YOUWON/PASSWORD/PRIVATEKEY substring. Shuffle control
baseline printed.

Usage: menu_battery.py <salphaseion-joined.txt> <repo-README.md>
"""
import sys, re, random
from collections import Counter

joined = open(sys.argv[1]).read().strip()
readme = open(sys.argv[2], encoding='utf-8').read()

i1 = joined.index('abbabbababbaaaab')
head = joined[:i1].upper()
rest = joined[i1+104:]
mid = rest[:rest.index('z')].upper()

# ---------- square / bifid ----------
def keyed_square(key, alphabet='ABCDEFGHIKLMNOPQRSTUVWXYZ'):
    seen = []
    for c in (key.upper() + alphabet):
        if c.isalpha() and c != 'J' and c not in seen:
            seen.append(c)
    return seen

def bifid_decrypt(ct, key):
    sq = keyed_square(key)
    pos = {c: (i//5, i%5) for i, c in enumerate(sq)}
    n = len(ct)
    s = []
    for ch in ct:
        r, c = pos[ch]
        s.extend((r, c))
    rows, cols = s[:n], s[n:]
    return ''.join(sq[rows[i]*5+cols[i]] for i in range(n))

# ---------- vigenere family ----------
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def vig_dec(ct, key):
    out = []
    for i, c in enumerate(ct):
        out.append(A[(A.index(c) - A.index(key[i % len(key)])) % 26])
    return ''.join(out)
def beaufort(ct, key):   # reciprocal
    out = []
    for i, c in enumerate(ct):
        out.append(A[(A.index(key[i % len(key)]) - A.index(c)) % 26])
    return ''.join(out)
def porta_dec(ct, key):
    # standard Porta: key letter pairs AB..YZ select a reciprocal tableau
    out = []
    for i, c in enumerate(ct):
        k = (A.index(key[i % len(key)])) // 2
        x = A.index(c)
        if x < 13:
            out.append(A[13 + (x + k) % 13])
        else:
            out.append(A[(x - 13 - k) % 13])
    return ''.join(out)

# ---------- others ----------
def caesar(ct, k):
    return ''.join(A[(A.index(c)+k) % 26] for c in ct)
def affine_dec(ct, a_inv, b):
    return ''.join(A[(a_inv*(A.index(c)-b)) % 26] for c in ct)
def railfence_dec(ct, rails):
    n = len(ct)
    pattern = []
    r, d = 0, 1
    for _ in range(n):
        pattern.append(r)
        r += d
        if r == rails-1 or r == 0: d = -d
    idx = sorted(range(n), key=lambda i: (pattern[i], i))
    out = ['']*n
    for src, dst in enumerate(idx):
        out[dst] = ct[src]
    return ''.join(out)
def columnar_dec(ct, key):
    order = sorted(range(len(key)), key=lambda i: (key[i], i))
    k = [0]*len(key)
    for rank, i in enumerate(order):
        k[i] = rank
    ncols = len(key)
    nrows = -(-len(ct) // ncols)
    nfull = len(ct) % ncols or ncols
    cols = {}
    pos = 0
    for rank in range(ncols):
        col = k.index(rank)
        h = nrows if col < nfull else nrows - (0 if len(ct) % ncols == 0 else 1)
        cols[col] = ct[pos:pos+h]
        pos += h
    out = []
    for r in range(nrows):
        for c in range(ncols):
            if r < len(cols.get(c, '')):
                out.append(cols[c][r])
    return ''.join(out)
def playfair_dec(ct, key):
    sq = keyed_square(key)
    pos = {c: (i//5, i%5) for i, c in enumerate(sq)}
    out = []
    ct2 = ct[:len(ct)//2*2]
    for i in range(0, len(ct2), 2):
        a, b = ct2[i], ct2[i+1]
        if a == b:
            out.append(a); out.append(b); continue
        ra, ca = pos[a]; rb, cb = pos[b]
        if ra == rb:
            out.append(sq[ra*5+(ca-1) % 5]); out.append(sq[rb*5+(cb-1) % 5])
        elif ca == cb:
            out.append(sq[((ra-1) % 5)*5+ca]); out.append(sq[((rb-1) % 5)*5+cb])
        else:
            out.append(sq[ra*5+cb]); out.append(sq[rb*5+ca])
    return ''.join(out)
def atbash(ct):
    return ''.join(A[25-A.index(c)] for c in ct)

# ---------- scoring ----------
WORDS = [b'YINYANG', b'YINGYANG', b'YOUWON', b'PASSWORD', b'PRIVATE', b'SEED',
         b'MATRIX', b'PRIME', b'BETTERHALF', b'THEKEY', b'ENTER', b'DOOR']
COMMON = ['THE','AND','ING','ION','ENT','HER','FOR','THA','NTH','INT','ERE','TIO',
          'TER','EST','ERS','ATI','HAT','ATE','ALL','ETH','HES','VER','HIS','OFT']
def score(t):
    s = sum(t.count(w) * len(w) for w in COMMON)
    return s / max(len(t), 1) * 100
def milestones(t):
    tb = t.encode()
    return [w.decode() for w in WORDS if w in tb and len(w) >= 6]

# ---------- selftests ----------
m = re.search(r'\n(vtkvplme[a-z]+)\n', readme)
assert m, 'beaufort vector not found'
bvec = m.group(1).upper()
bt = beaufort(bvec, 'THEMATRIXHASYOU')
assert bt.startswith('YOURLIFEISTHESUM'), bt[:30]
pt570 = bifid_decrypt(mid, 'DBIFHCEG')
assert pt570.startswith('BTCSEED')
print('SELFTEST OK (beaufort vector + bifid vector)')

payload = pt570[1::2]
payload_noio = payload.replace('I', '').replace('O', '')
classes = pt570[0::2]
objects = {
    'O1_full570': pt570,
    'O2_payload285': payload,
    'O3_payload256': payload_noio,
    'O5_dbbi91': head,
    'O6_body563': pt570[7:],
}

KEYS = ['THEMATRIXHASYOU','MATRIXSUMLIST','LASTWORDSBEFOREARCHICHOICE','THISPASSWORD',
        'CAUSALITY','SALPHASEION','COSMICDUALITY','YINYANG','HASHTHETEXT','BTCSEED',
        'DBIFHCEG','PRIME','PRIMES','GSMG','GSMGIO','THESEEDISPLANTED','SAFENET',
        'LUNA','JACQUEFRESCO','HEISENBERG','ARCHITECT','MEROVINGIAN','KEYMAKER',
        'ORACLE','TRINITY','WHITERABBIT','CHOICE','ANOTHERDOOR','SHABEF','YELLOW',
        'BLUE','YELLOWBLUE','HALF','BETTERHALF','ENTER','NEO','MORPHEUS','ZION',
        'FUBCDORALETHINGKYMVPS','BEAUFORT','BIFID','SEVEN','SIXTEEN','TWENTYTHREE']

results = []
def record(obj, lab, t):
    ms = milestones(t)
    sc = score(t)
    results.append((sc, bool(ms), f'{obj} {lab}', t[:70], ms))

for oname, obj in objects.items():
    if not obj or any(c not in A for c in obj):
        continue
    for k in range(1, 26):
        record(oname, f'caesar{k}', caesar(obj, k))
    record(oname, 'atbash', atbash(obj))
    for a, ainv in [(3,9),(5,21),(7,15),(9,3),(11,19),(15,7),(17,23),(19,11),(21,5),(23,17),(25,25)]:
        for b in range(26):
            record(oname, f'affine{a},{b}', affine_dec(obj, ainv, b))
    for rails in range(2, 31):
        record(oname, f'rail{rails}', railfence_dec(obj, rails))
    for key in KEYS:
        record(oname, f'vig:{key}', vig_dec(obj, key))
        record(oname, f'beau:{key}', beaufort(obj, key))
        record(oname, f'porta:{key}', porta_dec(obj, key))
        record(oname, f'colum:{key}', columnar_dec(obj, key))
        if 'J' not in obj:
            record(oname, f'playf:{key}', playfair_dec(obj, key))
            record(oname, f'bifid:{key}', bifid_decrypt(obj, key))

# shuffle control baseline
random.seed(42)
ctrl = list(payload_noio)
random.shuffle(ctrl)
ctrl = ''.join(ctrl)
ctrl_scores = []
for k in range(1, 26):
    ctrl_scores.append(score(caesar(ctrl, k)))
for key in KEYS[:20]:
    ctrl_scores.append(score(vig_dec(ctrl, key)))
base = max(ctrl_scores)
print(f'shuffle-control max score: {base:.1f}')

results.sort(key=lambda x: (-x[1], -x[0]))
shown = 0
for sc, ms, lab, snip, mswords in results:
    if ms or sc > base * 1.3:
        print(f'{"MILESTONE " + str(mswords) if ms else ""} score={sc:.1f} {lab}: {snip}')
        shown += 1
        if shown > 30: break
print(f'total decrypts scored: {len(results)}')
