#!/usr/bin/env python3 -I
"""Lyric candidates as key scalars: sha256(x) and sha256^2(x) -> secp256k1 ->
P2PKH (compressed + uncompressed) vs prize + second addresses.
Includes plant-and-recover selftest on key=1 (known address 1EHNa86...).
Usage: lyric_keys.py <cands.txt>"""
import sys, hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58check(p):
    chk = hashlib.sha256(hashlib.sha256(p).digest()).digest()[:4]
    n = int.from_bytes(p + chk, 'big'); s = ''
    while n: n, r = divmod(n, 58); s = B58[r] + s
    for byte in p + chk:
        if byte == 0: s = '1' + s
        else: break
    return s
def hash160(b):
    return hashlib.new('ripemd160', hashlib.sha256(b).digest()).digest()
N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
def addrs(k):
    if not (1 <= k < N_ORDER): return []
    pub = ec.derive_private_key(k, ec.SECP256K1()).public_key()
    comp = pub.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint)
    unc = pub.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)
    return [b58check(b'\x00' + hash160(comp)), b58check(b'\x00' + hash160(unc))]

assert addrs(1) == ['1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH',
                    '1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm'], 'selftest failed'
print('SELFTEST OK (key=1 vector)')

targets = {'1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe': 'PRIZE',
           '17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa': 'SECOND'}
hits = n = 0
for line in open(sys.argv[1]):
    w = line.strip()
    if not w: continue
    h1 = hashlib.sha256(w.encode()).digest()
    h2 = hashlib.sha256(h1).digest()
    for lab, k in ((f'sha256({w[:30]})', int.from_bytes(h1, 'big')),
                   (f'sha256^2({w[:30]})', int.from_bytes(h2, 'big'))):
        n += 1
        for a in addrs(k):
            if a in targets:
                print(f'*** HIT {targets[a]} {lab} key={k:064x} addr={a}')
                hits += 1
print(f'checked {n} scalars x2 encodings, {hits} hits')
