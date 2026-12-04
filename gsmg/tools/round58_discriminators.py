#!/usr/bin/env python3
"""ROUND-58: three bounded discriminators (see analysis/prereg-round58.md).

E1  Transcript model: VIC checkerboard transcription, Round-10 zero-class speech
    spans <-> FAED prime blocks, both directions, exact-match criterion.
E2  Representation model: full-width big-int scalars from the Bifid image
    (payload/class streams) x EC neighbor relations {k, k+-1, 2k, k/2, n-k}
    vs prize + second addresses.
E3  Roadmap-as-recipe: certified Round-10 lists serialized as password
    candidates (emitted to work/cands_round58.txt for oracle --sweep).
"""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parents[1]
soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
FAED = soup[195:765]
DBBI = soup[0:91]
speech = (ROOT / 'data/testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
assert len(FAED) == 570 and len(DBBI) == 91 and len(speech) == 1539

# ---- Round-10 partition (recomputed, must match certified constants) ----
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
blocks, off = [], 479
for col, p in zip(schedule, P25):
    blocks.append((col, p, off, off + p)); off += p
assert off == 1539
zero_blocks = [b for b in blocks if b[0] in ('yellow', 'fefe')]
zlens = [b[1] for b in zero_blocks]
assert zlens == [11, 23, 29, 47, 61, 67, 73, 79, 83, 97] and sum(zlens) == 570
bounds = [0]
for L in zlens: bounds.append(bounds[-1] + L)
dsums = [sum(ord(c) - 96 for c in FAED[bounds[i]:bounds[i + 1]]) for i in range(10)]
assert dsums == [53, 111, 144, 231, 321, 364, 411, 464, 468, 512]
blue_primes = [b[1] for b in blocks if b[0] == 'blue']

# ================= E1: VIC transcription =================
print('=' * 70); print('E1  VIC transcription, zero-class speech spans <-> FAED blocks')
VIC_ALPHA = 'FUBCDORA.LETHINGKYMVPS.JQZXW'
D1, D2 = '1', '4'
row0_digits = [c for c in '0123456789' if c not in (D1, D2)]
enc, dec = {}, {}
k = 0
for dig in row0_digits:
    enc[VIC_ALPHA[k]] = dig; dec[dig] = VIC_ALPHA[k]; k += 1
for prefix in (D1, D2):
    for dig in '0123456789':
        if k < len(VIC_ALPHA):
            code = prefix + dig
            # '.' appears twice; keep first encode mapping, both decodes
            enc.setdefault(VIC_ALPHA[k], code); dec[code] = VIC_ALPHA[k]; k += 1

def vic_encode(text):
    return ''.join(enc[c] for c in text.upper())

def vic_decode(d):
    out, i = [], 0
    while i < len(d):
        if d[i] in (D1, D2) and i + 1 < len(d):
            out.append(dec.get(d[i:i + 2], '?')); i += 2
        else:
            out.append(dec.get(d[i], '?')); i += 1
    return ''.join(out)

assert vic_decode(vic_encode('abcxyz')) == 'ABCXYZ'   # selftest roundtrip

whole_hits = 0
agree_stats = []
faed_digits_whole = ''.join(str(ord(c) - 96) for c in FAED)
zero_speech_whole = ''.join(speech[b[2]:b[3]] for b in zero_blocks)
for label, spans in [('per-span', list(range(10))), ('whole', [None])]:
    for i in spans:
        if i is None:
            sp_txt, fa = zero_speech_whole, faed_digits_whole
            fa_letters = FAED
        else:
            b = zero_blocks[i]
            sp_txt = speech[b[2]:b[3]]
            fa_letters = FAED[bounds[i]:bounds[i + 1]]
            fa = ''.join(str(ord(c) - 96) for c in fa_letters)
        e_full = vic_encode(sp_txt)
        e_nz = e_full.replace('0', '')
        d_fa = vic_decode(fa)
        tag = f'span{i}' if i is not None else 'WHOLE'
        m1 = e_full == fa; m2 = e_nz == fa; m3 = d_fa.lower() == sp_txt
        if m1 or m2 or m3: whole_hits += 1
        pre = sum(1 for a, c in zip(e_nz, fa) if a == c)
        agree_stats.append((tag, len(sp_txt), len(e_full), len(e_nz), len(fa), m1, m2, m3, pre))
        print(f'  {tag:6s} speech={len(sp_txt):3d}L enc={len(e_full):3d}d nz={len(e_nz):3d}d '
              f'faed={len(fa):3d}d  eq_full={m1} eq_nz={m2} eq_dec={m3} '
              f'prefix-agree={pre}/{min(len(e_nz), len(fa))}')
print(f'E1 RESULT: exact matches = {whole_hits} (success requires >=1)')

# ================= E2: scalar battery =================
print('=' * 70); print('E2  big-int scalars x EC neighbor relations vs addresses')
P_FIELD = 2**256 - 2**32 - 977
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8

def ec_add(p, q):
    if p is None: return q
    if q is None: return p
    if p[0] == q[0] and (p[1] + q[1]) % P_FIELD == 0: return None
    if p == q:
        lam = (3 * p[0] * p[0]) * pow(2 * p[1], -1, P_FIELD) % P_FIELD
    else:
        lam = (q[1] - p[1]) * pow(q[0] - p[0], -1, P_FIELD) % P_FIELD
    x = (lam * lam - p[0] - q[0]) % P_FIELD
    return (x, (lam * (p[0] - x) - p[1]) % P_FIELD)

def ec_mul(k, p=(GX, GY)):
    r = None
    while k:
        if k & 1: r = ec_add(r, p)
        p = ec_add(p, p); k >>= 1
    return r

def hash160(b):
    return hashlib.new('ripemd160', hashlib.sha256(b).digest()).digest()

B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58check(payload):
    full = payload + hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    n = int.from_bytes(full, 'big'); s = ''
    while n: n, r = divmod(n, 58); s = B58[r] + s
    return '1' * (len(full) - len(full.lstrip(b'\x00'))) + s

N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGETS = {'1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe': 'PRIZE',
           '17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa': 'SECOND'}

def addrs(kint):
    if not (1 <= kint < N_ORDER): return []
    x, y = ec_mul(kint)
    comp = bytes([2 + (y & 1)]) + x.to_bytes(32, 'big')
    unc = b'\x04' + x.to_bytes(32, 'big') + y.to_bytes(32, 'big')
    return [b58check(b'\x00' + hash160(comp)), b58check(b'\x00' + hash160(unc))]

# selftest: key=1 must give the canonical address of G
assert addrs(1)[0] == '1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH', 'EC selftest failed'
print('EC selftest OK (key=1 -> 1BgGZ9…SAMH)')

bifid = (ROOT / 'data/testnetbtc/reproduction/results/bifid_full.txt').read_text().strip()
assert len(bifid) == 570
classes = bifid[0::2]          # 285 symbols in {B,C,D,E}
payload269 = bifid[1::2]       # 285 symbols over 25 letters
assert set(classes) <= set('BCDE')
payload256 = payload269.replace('I', '').replace('O', '')

def base_int(s, alphabet):
    n = 0
    for c in s: n = n * len(alphabet) + alphabet.index(c)
    return n

alpha23_alpha = ''.join(sorted(set(payload256)))
# square first-occurrence order over the payload's own letters
sq = 'DBIFHCEGAKLMNOPQRSTUVWXYZ'
alpha23_sq = ''.join(c for c in sq if c in set(payload256))
alpha25_alpha = ''.join(sorted(set(payload269)))

scalars = {}
for tag, s, alph in [('pay256.b23.alpha', payload256, alpha23_alpha),
                     ('pay256.b23.square', payload256, alpha23_sq),
                     ('pay269.b25.alpha', payload269, alpha25_alpha),
                     ('cls285.b4.BCDE', classes, 'BCDE'),
                     ('cls285.b4.DBCE', classes, 'DBCE')]:
    scalars[tag] = base_int(s, alph)
    scalars[tag + '.rev'] = base_int(s[::-1], alph)
payload60 = 'difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea'
scalars['payload60.int10'] = int(''.join(str(ord(c) - 96) for c in payload60))
scalars['dbbi.int10'] = int(''.join(str(ord(c) - 96) for c in DBBI))
scalars['faed.int10'] = int(''.join(str(ord(c) - 96) for c in FAED))
scalars['bifid.a1z26'] = int(''.join(str(ord(c) - 64) for c in bifid))

inv2 = pow(2, -1, N_ORDER)
hits = []
tested = 0
for tag, base in scalars.items():
    k0 = base % N_ORDER
    rel = {'k': k0, 'k+1': (k0 + 1) % N_ORDER, 'k-1': (k0 - 1) % N_ORDER,
           '2k': (2 * k0) % N_ORDER, 'k/2': (k0 * inv2) % N_ORDER,
           'n-k': (N_ORDER - k0) % N_ORDER}
    for rtag, kk in rel.items():
        for a in addrs(kk):
            tested += 1
            if a in TARGETS:
                hits.append((tag, rtag, a))
print(f'E2 RESULT: {len(scalars)} scalars x 6 relations x 2 encodings = {tested} address '
      f'compares; hits = {hits if hits else 0}')

# ================= E3: candidate emission =================
print('=' * 70); print('E3  certified Round-10 lists -> password candidates')
lists = {
    'zsums': dsums, 'zlens': zlens, 'bounds': bounds,
    'blueprimes': blue_primes,
}
cands = set()
for name, L in lists.items():
    for seq in (L, L[::-1]):
        for joiner in ('', ',', ' '):
            cands.add(joiner.join(str(x) for x in seq))
for extra in ('490497', '497490', '49049773', '49749073', '73497490', '1060', '3079',
              '570479', '4791060', '10601539', '5311114 4'.replace(' ', '')):
    cands.add(extra)
out = ROOT / 'work/cands_round58.txt'
out.write_text('\n'.join(sorted(cands)) + '\n')
print(f'E3: wrote {len(cands)} candidates to {out}')
print('run: for b in salphaseion-blob salphaseion-blob-line1 salphaseion-blob-line2 '
      'cosmic-duality phase32-trailing-blob; do .venv python tools/oracle.py --sweep '
      'work/$b.txt work/cands_round58.txt; done')
