#!/usr/bin/env python3 -I
"""Reproduce the certified Bifid decode of the 570-char MID stream.

Square: 5x5 keyed DBIFHCEG + remaining alphabet (J dropped), period = 570 (whole msg).
Expected output start: BTCSEED (per floflo777 README, certified byte-for-byte).
Also tests the bitcointalk-audit claim: base-9 (a=0..i=8), affine P=2(C-8) mod 9
-> decimal -> hex -> ascii = 'the textbook definition of cryptography'.

Usage: bifid570.py <salphaseion-joined.txt>
"""
import sys

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
rest = joined[i1+104:]
mid = rest[:rest.index('z')].upper()
assert len(mid) == 570

def keyed_square(key):
    seen = []
    for c in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c not in seen and c != 'J':
            seen.append(c)
    assert len(seen) == 25
    pos = {c: (i // 5 + 1, i % 5 + 1) for i, c in enumerate(seen)}
    at = {v: k for k, v in pos.items()}
    return pos, at

def bifid_decrypt(ct, key):
    pos, at = keyed_square(key)
    n = len(ct)
    s = []
    for ch in ct:
        r, c = pos[ch]
        s.extend((r, c))
    rows, cols = s[:n], s[n:]
    return ''.join(at[(rows[i], cols[i])] for i in range(n))

def bifid_encrypt_inverse(ct, key):
    """the 'reverse' convention: treat ct as plaintext of an encryption (some tools
    mislabel); i.e. run the encryption transform."""
    pos, at = keyed_square(key)
    n = len(ct)
    rows, cols = [], []
    for ch in ct:
        r, c = pos[ch]
        rows.append(r); cols.append(c)
    s = rows + cols
    return ''.join(at[(s[2*i], s[2*i+1])] for i in range(n))

for label, fn in (('decrypt', bifid_decrypt), ('encrypt-dir', bifid_encrypt_inverse)):
    out = fn(mid, 'DBIFHCEG')
    print(f'{label}: {out[:80]}')
    if out.startswith('BTCSEED'):
        print(f'  *** CONFIRMED BTCSEED — full output follows ***')
        print(out)
        classes = out[0::2]
        payload = out[1::2]
        print(f'classes (positions 1, 3, ...): {classes}')
        print(f'payload (positions 2, 4, ...): {payload}')
        no_io = payload.replace('I', '').replace('O', '')
        print(f'payload minus I/O ({len(no_io)}): {no_io}')

# --- audit claim: affine on base-9 digits ---
digs = [ord(c) - 97 for c in mid.lower()]           # a=0..i=8
for k in (2,):
    for off_label, transform in (
        ('P=2(C-8)%9', [ (2*(d-8)) % 9 for d in digs]),
        ('P=2(C+8)%9', [ (2*(d+8)) % 9 for d in digs]),
        ('P=2C-8%9',   [ (2*d-8) % 9 for d in digs]),
    ):
        dstr = ''.join(str(d) for d in transform)
        try:
            n = int(dstr)
            h = format(n, 'x')
            if len(h) % 2: h = '0'+h
            b = bytes.fromhex(h)
            pr = sum(1 for c in b if 32 <= c < 127)/len(b)
            print(f'affine {off_label}: printable={pr:.2f} {b[:60]!r}')
        except Exception as e:
            print(f'affine {off_label}: {e}')
