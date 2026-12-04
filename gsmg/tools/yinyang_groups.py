#!/usr/bin/env python3 -I
"""I/O-separator hypothesis on the Bifid payload stream.

payload (285, 25 letters) -> split at I and O -> groups -> per-group sums under
several letter valuations -> readings (ascii, a1z26, digit concat). Also the I/O
sequence itself as bits, and the class stream grouped the same way.

Usage: yinyang_groups.py <salphaseion-joined.txt> [--emit <outfile>]
Emits candidate password strings for the oracle sweep.
"""
import sys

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
    return seen, pos

def bifid_decrypt(ct, key):
    seen, pos = keyed_square(key)
    at = {pos[c]: c for c in seen}
    n = len(ct)
    s = []
    for ch in ct:
        r, c = pos[ch]
        s.extend((r, c))
    rows, cols = s[:n], s[n:]
    return ''.join(at[(rows[i], cols[i])] for i in range(n))

pt = bifid_decrypt(mid, 'DBIFHCEG')
classes = pt[0::2]
payload = pt[1::2]

SQ, POS = keyed_square('DBIFHCEG')
B58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'

VALS = {
    'a1z26': lambda c: ord(c)-64,
    'sqpos': lambda c: SQ.index(c)+1,          # position in DBIFHCEG keyed square 1-25
    'b58': lambda c: B58.index(c) if c in B58 else -1,
}

# --- the I/O separator split ---
io_seq = ''.join(c for c in payload if c in 'IO')
print(f'I/O sequence ({len(io_seq)}): {io_seq}')
bits = io_seq.replace('I','1').replace('O','0')
print(f'as bits I=1: {bits} = {int(bits,2)}')
bits2 = io_seq.replace('I','0').replace('O','1')
print(f'as bits O=1: {bits2} = {int(bits2,2)}')

groups = []
cur = []
for c in payload:
    if c in 'IO':
        groups.append(''.join(cur)); cur = []
    else:
        cur.append(c)
groups.append(''.join(cur))
print(f'{len(groups)} groups, lengths: {[len(g) for g in groups]}')
print('groups:', groups)

emit = []
for vname, val in VALS.items():
    sums = [sum(val(c) for c in g) for g in groups]
    if any(s < 0 for s in sums): continue
    print(f'--- sums[{vname}]: {sums}')
    ascii_ok = all(32 <= s < 127 for s in sums)
    if ascii_ok:
        txt = ''.join(chr(s) for s in sums)
        print(f'  ASCII: {txt!r}')
        emit.append(txt)
    a126 = all(1 <= s <= 26 for s in sums)
    if a126:
        print(f'  A1Z26: {"".join(chr(96+s) for s in sums)!r}')
    m26 = ''.join(chr(97+(s-1) % 26) for s in sums)
    print(f'  mod26: {m26!r}')
    emit.append(m26)
    emit.append(''.join(str(s) for s in sums))
    emit.append(' '.join(str(s) for s in sums))
    emit.append(','.join(str(s) for s in sums))

# class stream grouped at the same positions
cgroups = []
cur = []
for cl, c in zip(classes, payload):
    if c in 'IO':
        cgroups.append(''.join(cur)); cur = []
    else:
        cur.append(cl)
cgroups.append(''.join(cur))
m = {c: i for i, c in enumerate('BCDE')}
csums = [sum(m[c]+1 for c in g) for g in cgroups]
print('class-group sums (B=1..E=4):', csums)
emit.append(''.join(str(s) for s in csums))
if all(32 <= s < 127 for s in csums):
    print('  class ASCII:', ''.join(chr(s) for s in csums))

if '--emit' in sys.argv:
    out = sys.argv[sys.argv.index('--emit')+1]
    with open(out, 'w') as f:
        for e in emit:
            f.write(e + '\n')
            f.write(e.lower() + '\n')
            f.write(e.upper() + '\n')
    print(f'emitted {len(emit)*3} candidates to {out}')
