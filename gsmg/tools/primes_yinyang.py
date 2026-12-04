#!/usr/bin/env python3 -I
"""Prime-position and HEAD-as-key readings of the SalPhaseIon streams.
Usage: primes_yinyang.py <salphaseion-joined.txt>"""
import sys
from itertools import cycle

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1]
rest = joined[i1+104:]
mid = rest[:rest.index('z')]
H = [ord(c)-96 for c in head]
M = [ord(c)-96 for c in mid]

def sieve(n):
    s = [True]*(n+1); s[0]=s[1]=False
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = [False]*len(s[i*i::i])
    return s

def int_to_bytes(dstr):
    try:
        n = int(dstr)
        h = format(n, 'x')
        if len(h) % 2: h = '0'+h
        return bytes.fromhex(h)
    except Exception:
        return None

def show(label, digs):
    if not digs: return
    dstr = ''.join(str(d) for d in digs)
    a1 = ''.join(chr(96+d) if 1 <= d <= 9 else '0' for d in digs)
    b = int_to_bytes(dstr)
    pr = b is not None and all(32 <= c < 127 or c in (9,10,13) for c in b)
    print(f'{label}: n={len(digs)} a1z26={a1[:50]}{"..." if len(a1)>50 else ""}')
    if pr:
        print(f'  int16 PRINTABLE: {b!r}')
    # pairs ascii
    s = dstr[:len(dstr)//2*2]
    vals = [int(s[i:i+2]) for i in range(0, len(s), 2)]
    if vals and all(32 <= v < 127 for v in vals):
        print(f'  pairs PRINTABLE: {"".join(chr(v) for v in vals)!r}')

for name, seg in (('HEAD', H), ('MID', M)):
    n = len(seg)
    isp = sieve(n+1)
    primes_pos1 = [seg[i-1] for i in range(1, n+1) if isp[i]]      # 1-indexed
    comp_pos1   = [seg[i-1] for i in range(1, n+1) if not isp[i]]
    show(f'{name} @prime-pos(1idx)', primes_pos1)
    show(f'{name} @composite-pos(1idx)', comp_pos1)
    # prime-valued digits kept / removed
    show(f'{name} prime-digits-only', [d for d in seg if d in (2,3,5,7)])
    show(f'{name} nonprime-digits-only', [d for d in seg if d not in (2,3,5,7)])
    # zero out prime positions -> digit string with zeros
    z = [(0 if isp[i] else seg[i-1]) for i in range(1, n+1)]
    show(f'{name} zeroed@prime-pos', z)
    z2 = [(0 if d in (2,3,5,7) else d) for d in seg]
    show(f'{name} zeroed-prime-digits', z2)

# HEAD as running key against MID (mod 9, both signs), then a1z26 + int16
for sign, lab in ((-1, 'MID-HEAD'), (1, 'MID+HEAD')):
    digs = [((m + sign*h - 1) % 9) + 1 for m, h in zip(M, cycle(H))]
    show(lab, digs)
# and yinyang complement of MID keyed by HEAD
digs = [(((10-m) + h - 1) % 9) + 1 for m, h in zip(M, cycle(H))]
show('yy(MID)+HEAD', digs)
# MID digits at positions given by HEAD digits (walk: skip h_i)
pos = 0; out = []
for h in cycle(H):
    pos += h
    if pos > len(M): break
    out.append(M[pos-1])
show('MID walked by HEAD skips', out)
