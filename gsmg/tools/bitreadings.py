#!/usr/bin/env python3 -I
"""Bit-plane readings of HEAD/MID: parity bits, a/b-subsequence, thresholds.
Usage: bitreadings.py <salphaseion-joined.txt>"""
import sys

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1]
rest = joined[i1+104:]
mid = rest[:rest.index('z')]

A1 = {c: i+1 for i, c in enumerate('abcdefghi')}

def to_text(bits, width=8):
    if len(bits) % width:
        return None
    out = []
    for i in range(0, len(bits), width):
        v = int(bits[i:i+width], 2)
        out.append(v)
    return bytes(out)

def spiral_ccw(m):
    """counterclockwise spiral from upper-left (down first), like phase 1."""
    m = [row[:] for row in m]
    out = []
    while m and m[0]:
        # left column top->bottom
        for row in m:
            out.append(row.pop(0))
        m = [r for r in m if r]
        if not m: break
        # bottom row left->right
        out.extend(m.pop())
        if not m: break
        # right column bottom->top
        for row in reversed(m):
            out.append(row.pop())
        m = [r for r in m if r]
        if not m: break
        # top row right->left
        out.extend(reversed(m.pop(0)))
    return out

def report(name, seg):
    d = [A1[c] for c in seg]
    n = len(d)
    print(f'--- {name} len={n}')
    # parity reading
    bits = ''.join(str(v % 2) for v in d)
    for w in (7, 8):
        if n % w == 0:
            b = to_text(bits, w)
            print(f'{name} parity {w}-bit: {b!r}')
    # threshold reading
    bits2 = ''.join('1' if v >= 5 else '0' for v in d)
    for w in (7, 8):
        if n % w == 0:
            print(f'{name} thresh {w}-bit: {to_text(bits2, w)!r}')
    # a/b subsequence
    ab = ''.join(c for c in seg if c in 'ab')
    print(f'{name} a/b-subseq len={len(ab)}: {ab[:60]}...')
    for w in (7, 8):
        if len(ab) % w == 0:
            bb = ab.replace('a','0').replace('b','1')
            print(f'{name} a/b {w}-bit: {to_text(bb, w)!r}')
    # spiral bitmap readings (parity bits) for all factor shapes
    for rows in range(2, n):
        if n % rows: continue
        cols = n // rows
        m = [[d[r*cols+c] % 2 for c in range(cols)] for r in range(rows)]
        sp = spiral_ccw(m)
        bits3 = ''.join(str(b) for b in sp)
        for w in (7, 8):
            if n % w == 0:
                b = to_text(bits3, w)
                if b and all(32 <= x < 127 for x in b):
                    print(f'{name} spiral {rows}x{cols} parity {w}-bit PRINTABLE: {b!r}')

report('HEAD', head)
report('MID', mid)
