#!/usr/bin/env python3
"""ROUND-43 — encoder-side study of the full-period a-i Bifid construction.

Entirely synthetic. Reads NO GSMG data; only /usr/share/dict/words and the fixed
crypto lexicon from ROUND-42. Prereg: analysis/notes-encoder-round43-2026-12-02.md.
"""
import collections, itertools, math, random
import numpy as np
random.seed(43); np.random.seed(43)
lg = math.log2

FILL = 'KLMNOPQRSTUVWXYZ'
CORNER = (0, 1, 5, 6)
AI = set('ABCDEFGHI')

def make_sq(perm): return ''.join(chr(65 + s) for s in perm) + FILL

def decode_full(perm, codes):
    inv = np.empty(9, dtype=np.int64)
    for k, s in enumerate(perm): inv[s] = k
    idx = inv[np.asarray(codes, dtype=np.int64)]
    r, c = idx // 5, idx % 5
    n = len(codes)
    D = np.empty(2 * n, dtype=np.int64); D[0::2], D[1::2] = r, c
    cell = D[:n] * 5 + D[n:]
    T = np.frombuffer(make_sq(perm).encode(), dtype=np.uint8)
    return T[cell].tobytes().decode()

def decode_pairs(perm, codes):
    """Claim C1: independent digraph map on input pairs (k, n/2+k)."""
    inv = {s: k for k, s in enumerate(perm)}; sq = make_sq(perm)
    h = len(codes) // 2; out = []
    for k in range(h):
        a, b = inv[codes[k]], inv[codes[h + k]]
        out.append(sq[5 * (a // 5) + (b // 5)])
        out.append(sq[5 * (a % 5) + (b % 5)])
    return ''.join(out)

def bifid_blocks(perm, codes, period):
    """Generic block Bifid decrypt (for the period-parity claim in C2)."""
    inv = {s: k for k, s in enumerate(perm)}; sq = make_sq(perm)
    out = []
    for b0 in range(0, len(codes), period):
        blk = codes[b0:b0 + period]; m = len(blk)
        D = []
        for x in blk: D += [inv[x] // 5, inv[x] % 5]
        out += [sq[D[i] * 5 + D[m + i]] for i in range(m)]
    return ''.join(out)

# ---------------- T1: decomposition ----------------
for _ in range(200):
    perm = tuple(random.sample(range(9), 9))
    n = random.choice([570, 570, 100, 24])
    codes = [random.randrange(9) for _ in range(n)]
    assert decode_full(perm, codes) == decode_pairs(perm, codes)
print('T1 PASS (C1): full-period decrypt == 285 independent digraph substitutions on '
      'pairs (k, n/2+k)  [200 random square/input trials]')

# ---------------- T2: inevitable fingerprints + period parity ----------------
for _ in range(200):
    perm = tuple(random.sample(range(9), 9)); sq = make_sq(perm)
    codes = [random.randrange(9) for _ in range(570)]
    out = decode_full(perm, codes)
    corner = {sq[0], sq[1], sq[5], sq[6]}
    assert set(out[0::2]) <= corner
    assert 'J' not in out
    assert not (set(out[0::2]) & set(FILL))
evenP, oddP = collections.Counter(), collections.Counter()
for _ in range(50):
    perm = tuple(random.sample(range(9), 9)); sq = make_sq(perm)
    codes = [random.randrange(9) for _ in range(570)]
    corner = {sq[0], sq[1], sq[5], sq[6]}
    for p in (2, 6, 38, 570): evenP[set(bifid_blocks(perm, codes, p)[0::2]) <= corner] += 1
    for p in (3, 7, 13, 19, 91): oddP[set(bifid_blocks(perm, codes, p)[0::2]) <= corner] += 1
print(f'T2 PASS (C2): evens always in 2x2 corner, fill odd-only, J never [200 trials]; '
      f'even periods keep the fingerprint {dict(evenP)}, odd periods destroy it {dict(oddP)}')

# ---------------- T3: digraph image ----------------
perm0 = tuple(range(9)); sq0 = make_sq(perm0)
img = {decode_pairs(perm0, [x, y]) for x in range(9) for y in range(9)}
assert len(img) == 81
allc = {sq0[e] + sq0[o] for e in CORNER for o in range(25)}
pred = {sq0[e] + sq0[o] for e in CORNER for o in range(25)
        if (e // 5 == 1 and o // 5 == 4) or (e % 5 == 1 and o % 5 == 4)}
assert allc - img == pred and len(pred) == 19
print('T3 PASS (C3): image is exactly 81/100 (even,odd) digraphs; the 19 forbidden ones are '
      '{even row-part=1 & odd row-part=4} U {even col-part=1 & odd col-part=4}')

# ---------------- T4: capacity and channel dependence ----------------
pairs = []
for x in range(9):
    for y in range(9):
        rx, cx = divmod(x, 5); ry, cy = divmod(y, 5)
        pairs.append((5 * rx + ry, 5 * cx + cy))
cE = collections.Counter(e for e, o in pairs)
cO = collections.Counter(o for e, o in pairs)
HE = -sum(v / 81 * lg(v / 81) for v in cE.values())
HO = -sum(v / 81 * lg(v / 81) for v in cO.values())
I = HE + HO - lg(81)
fill_odd = sum(v for o, v in cO.items() if o >= 9) / 81
print(f'T4 (C4): bijective; per pair log2(81)={lg(81):.4f} b; stream total 570*log2(9)='
      f'{570*lg(9):.1f} b = {570*lg(9)/8:.1f} bytes')
print(f'   even channel: 2.0000 b/pair designer-free (all 4 corner letters always reachable); '
      f'uniform-input H(E)={HE:.4f} b, cell probs {sorted(cE.values(), reverse=True)}/81')
print(f'   odd channel: H(O)={HO:.4f} of log2(25)={lg(25):.4f}; H(O|E)={lg(81)-HE:.4f}; '
      f'I(E;O)={I:.4f} b/pair; fill-letter fraction at odds={fill_odd:.4f}')

# ---------------- T5: header class statistics ----------------
def necessary(w):
    ev = set(w[0::2])
    return 'J' not in w and ev <= AI and len(ev) <= 4

def representable(w):
    if not necessary(w): return False
    evset = sorted(set(w[0::2]))
    oddonly = sorted((set(w) & AI) - set(evset))
    fillpos = {ch: 9 + FILL.index(ch) for ch in set(w) - AI}
    for evassign in itertools.permutations(CORNER, len(evset)):
        base = dict(zip(evset, evassign))
        rem = [p for p in range(9) if p not in evassign]
        for oassign in itertools.permutations(rem, len(oddonly)):
            pos = {**base, **dict(zip(oddonly, oassign)), **fillpos}
            ok = True
            for j in range(0, len(w), 2):
                if j + 1 < len(w):
                    e, o = pos[w[j]], pos[w[j + 1]]
                    if (e // 5 == 1 and o // 5 == 4) or (e % 5 == 1 and o % 5 == 4):
                        ok = False; break
            if ok: return True
    return False

words = set()
for w in open('/usr/share/dict/words'):
    w = w.strip().upper()
    if w.isalpha() and w.isascii(): words.add(w)
for L in (5, 6, 7, 8):
    ws = [w for w in words if len(w) == L]
    nec = [w for w in ws if necessary(w)]
    samp = random.sample(nec, min(400, len(nec)))
    rep = sum(representable(w) for w in samp) / max(len(samp), 1)
    print(f'T5 (C7): len {L}: necessary-condition pass {len(nec)}/{len(ws)} '
          f'({len(nec)/len(ws):.2%}); of those, placement-satisfiable ~{rep:.0%} '
          f'=> representable ~{len(nec)/len(ws)*rep:.2%}')
CRYPTO = ('BTC XBT BITCOIN SEED SEEDS KEY KEYS PRIVATE PRIVATEKEY PUBLIC WALLET SATOSHI '
          'NAKAMOTO HASH SHA COIN COINS CRYPTO BLOCK CHAIN BLOCKCHAIN ADDRESS WIF PASS '
          'PASSWORD PHRASE PASSPHRASE MNEMONIC PRIZE WIN WON YINYANG YIN YANG PRIME PRIMES '
          'MATRIX GSMG SALPHASEION CAUSALITY ARCHITECT NEO TRINITY MORPHEUS ZION ORACLE '
          'CIPHER CODE DOOR ENTER FLOWER PLANTED HALVING LEDGER SECRET PUZZLE SOLVE '
          'REWARD').split()
ok4 = [t for t in CRYPTO if len(t) >= 4 and representable(t)]
print(f'T5 (C7): crypto terms len>=4 representable as headers: {ok4} '
      f'({len(ok4)}/{sum(1 for t in CRYPTO if len(t) >= 4)})')
comp = [a + b for a in ('BTC', 'KEY', 'WIN') for b in CRYPTO if len(a + b) >= 6]
print(f'T5 (C7): sample compounds representable: '
      f'{[w for w in comp if representable(w)][:12]}')

# ---------------- T6: designer workflow demo ----------------
def invert_output(perm, out):
    """Output string -> input a-i codes (raises if unrepresentable)."""
    pos = {ch: i for i, ch in enumerate(make_sq(perm))}
    h = len(out) // 2; codes = [0] * len(out)
    for k in range(h):
        e, o = pos[out[2 * k]], pos[out[2 * k + 1]]
        i1, i2 = 5 * (e // 5) + o // 5, 5 * (e % 5) + o % 5
        if i1 > 8 or i2 > 8: raise ValueError('unrepresentable digraph')
        codes[k], codes[h + k] = perm[i1], perm[i2]
    return codes

HDR = 'DECODED'
def header_fits(perm, w=HDR):
    pos = {ch: i for i, ch in enumerate(make_sq(perm))}
    for j in range(0, len(w), 2):
        e = pos[w[j]]
        if e not in CORNER: return False
        if j + 1 < len(w):
            o = pos[w[j + 1]]
            if (e // 5 == 1 and o // 5 == 4) or (e % 5 == 1 and o % 5 == 4): return False
    return True

perm = next(p for p in itertools.permutations(range(9)) if header_fits(p))
sq = make_sq(perm)
digraphs = sorted({decode_pairs(perm, [x, y]) for x in range(9) for y in range(9)})
payload = bytes(random.randrange(256) for _ in range(200))
N = int.from_bytes(payload, 'big')
digs = []
for _ in range(281): N, d = divmod(N, 81); digs.append(d)
assert N == 0
pos = {ch: i for i, ch in enumerate(sq)}
e3 = pos[HDR[6]]
odd3 = next(sq[o] for o in range(25)
            if not ((e3 // 5 == 1 and o // 5 == 4) or (e3 % 5 == 1 and o % 5 == 4)))
out = HDR + odd3 + ''.join(digraphs[d] for d in reversed(digs))
assert len(out) == 570
codes = invert_output(perm, out)
assert all(0 <= x <= 8 for x in codes)
rt = decode_full(perm, codes)
assert rt == out and rt.startswith(HDR)
idx = {dg: i for i, dg in enumerate(digraphs)}
digs_back = [idx[rt[i:i + 2]] for i in range(8, 570, 2)]
M = 0
for d in digs_back: M = M * 81 + d
assert M.to_bytes(200, 'big') == payload
print(f'T6 PASS (C6): one deterministic encrypt pass: square {sq[:9]}, output '
      f'{rt[:16]}..., valid a-i input, header spells, 200-byte payload round-trips exactly '
      f'(capacity used 1600/{281*lg(81):.0f} b)')

# ---------------- T7: planted-header square multiplicity ----------------
def plant_stream(hdr):
    while True:
        p = tuple(random.sample(range(9), 9))
        if header_fits(p, hdr): break
    sq = make_sq(p); pos = {ch: i for i, ch in enumerate(sq)}
    dgs = sorted({decode_pairs(p, [x, y]) for x in range(9) for y in range(9)})
    e3 = pos[hdr[6]]
    odd3 = next(sq[o] for o in range(25)
                if not ((e3 // 5 == 1 and o // 5 == 4) or (e3 % 5 == 1 and o % 5 == 4)))
    out = hdr + odd3 + ''.join(random.choice(dgs) for _ in range(281))
    return p, invert_output(p, out)

def count_spelling(codes, hdr):
    need = [(codes[k], codes[285 + k]) for k in range(4)]
    cnt = 0
    for p in itertools.permutations(range(9)):
        inv = [0] * 9
        for i, s in enumerate(p): inv[s] = i
        sq = make_sq(p); ok = True
        for k in range(4):
            a, b = inv[need[k][0]], inv[need[k][1]]
            if sq[5 * (a // 5) + b // 5] != hdr[2 * k]: ok = False; break
            if 2 * k + 1 < len(hdr) and sq[5 * (a % 5) + b % 5] != hdr[2 * k + 1]:
                ok = False; break
        if ok: cnt += 1
    return cnt

for hdr in ('CABBAGE', 'DECODED'):
    counts = []
    for _ in range(3):
        p, codes = plant_stream(hdr)
        counts.append(count_spelling(codes, hdr))
    print(f'T7 (C8): planted header {hdr!r}: squares spelling it among 9!=362,880: {counts}')

print('\nDONE')
