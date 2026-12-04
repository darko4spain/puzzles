#!/usr/bin/env python3 -I
"""Class-stream bit readings -> secp256k1 keys -> P2PKH addresses vs targets.

Readings: the 285 class symbols (B/C/D/E = 2x2 corner coords of the DBIFHCEG square:
D=(1,1) B=(1,2) C=(2,1) E=(2,2)); drop the 29 aligned with I/O payload (-> 256) or
keep all 285 (trim/pad variants); row-bit and col-bit streams; 2-bit base-4 stream
split into halves; polarities; reversals. Compare hash160 to targets (compressed +
uncompressed).

Usage: classbits_keys.py <salphaseion-joined.txt> <planted-addresses.csv>
"""
import sys, hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
rest = joined[i1+104:]
mid = rest[:rest.index('z')].upper()

def keyed_square(key):
    seen = []
    for c in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c not in seen and c != 'J':
            seen.append(c)
    pos = {c: (i//5+1, i%5+1) for i, c in enumerate(seen)}
    at = {v: k for k, v in pos.items()}
    return pos, at

POS, AT = keyed_square('DBIFHCEG')

def bifid_decrypt(ct):
    n = len(ct)
    s = []
    for ch in ct:
        r, c = POS[ch]
        s.extend((r, c))
    return ''.join(AT[(s[i], s[n+i])] for i in range(n))

pt = bifid_decrypt(mid)
classes = pt[0::2]
payload = pt[1::2]
cls256 = ''.join(c for c, p in zip(classes, payload) if p not in 'IO')
assert len(cls256) == 256, len(cls256)

B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58check(payload_bytes):
    chk = hashlib.sha256(hashlib.sha256(payload_bytes).digest()).digest()[:4]
    n = int.from_bytes(payload_bytes + chk, 'big')
    s = ''
    while n:
        n, r = divmod(n, 58)
        s = B58[r] + s
    for byte in payload_bytes + chk:
        if byte == 0: s = '1' + s
        else: break
    return s

def hash160(b):
    return hashlib.new('ripemd160', hashlib.sha256(b).digest()).digest()

N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

def addrs_from_key(kint):
    if not (1 <= kint < N_ORDER):
        return []
    priv = ec.derive_private_key(kint, ec.SECP256K1())
    pub = priv.public_key()
    comp = pub.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint)
    unc = pub.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
    return [b58check(b'\x00' + hash160(comp)), b58check(b'\x00' + hash160(unc))]

targets = {'1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe': 'PRIZE',
           '17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa': 'SECOND'}
import csv
with open(sys.argv[2]) as f:
    for row in csv.reader(f):
        for cell in row:
            cell = cell.strip()
            if cell.startswith('1') and 26 <= len(cell) <= 35:
                targets.setdefault(cell, 'planted')

print(f'{len(targets)} target addresses loaded')

ROWBIT = {'D':0,'B':0,'C':1,'E':1}   # row 1 vs row 2
COLBIT = {'D':0,'C':0,'B':1,'E':1}   # col 1 vs col 2
VAL    = {'D':0,'B':1,'C':2,'E':3}   # square order D,B / C,E

def bits_to_int(bits):
    return int(''.join(str(b) for b in bits), 2)

cands = {}
for src_label, src in (('cls256', cls256), ('cls285', classes)):
    for maplab, mp in (('row', ROWBIT), ('col', COLBIT)):
        bits = [mp[c] for c in src]
        for variant, bb in (('', bits), ('rev', bits[::-1]), ('inv', [1-b for b in bits]),
                            ('invrev', [1-b for b in bits[::-1]])):
            if len(bb) >= 256:
                cands[f'{src_label}.{maplab}.{variant}.first256'] = bits_to_int(bb[:256])
                cands[f'{src_label}.{maplab}.{variant}.last256'] = bits_to_int(bb[-256:])
    # 2-bit stream: 512 bits -> halves
    bits2 = []
    for c in src:
        v = VAL[c]
        bits2.extend((v >> 1, v & 1))
    for variant, bb in (('', bits2), ('rev', bits2[::-1])):
        if len(bb) >= 512:
            cands[f'{src_label}.b4.{variant}.h1'] = bits_to_int(bb[:256])
            cands[f'{src_label}.b4.{variant}.h2'] = bits_to_int(bb[256:512])
        cands[f'{src_label}.b4.{variant}.first256'] = bits_to_int(bb[:256])
        cands[f'{src_label}.b4.{variant}.last256'] = bits_to_int(bb[-256:])

# also sha256 of each bitstring-as-bytes (shabef ans too)
extra = {}
for lab, k in list(cands.items()):
    kb = k.to_bytes(32, 'big') if k < (1 << 256) else None
    if kb:
        extra[lab + '.sha'] = int.from_bytes(hashlib.sha256(kb).digest(), 'big')
cands.update(extra)

hits = 0
for lab, k in cands.items():
    for a in addrs_from_key(k):
        if a in targets:
            print(f'*** HIT {targets[a]} {lab}: key={k:064x} addr={a}')
            hits += 1
print(f'checked {len(cands)} keys x2 encodings, {hits} hits')
