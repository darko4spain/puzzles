#!/usr/bin/env python3 -I
"""'matrixsumlist' hypothesis: HEAD (91 digits) / MID (570 digits) arranged as a
matrix; row/col sums form the message (ascii, a1z26, or digit-concat password).

Usage: matrixsum.py <salphaseion-joined.txt>
"""
import sys

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1]
rest = joined[i1+104:]
mid = rest[:rest.index('z')]

A1 = {c: i+1 for i, c in enumerate('abcdefghi')}

def factor_pairs(n):
    return [(r, n//r) for r in range(2, n) if n % r == 0]

def try_seg(name, seg):
    d = [A1[c] for c in seg]
    n = len(d)
    for rows, cols in factor_pairs(n):
        m = [d[r*cols:(r+1)*cols] for r in range(rows)]
        for label, sums in (('row', [sum(r) for r in m]),
                            ('col', [sum(c) for c in zip(*m)])):
            # reading 1: sums as ascii
            if all(32 <= s < 127 for s in sums):
                txt = ''.join(chr(s) for s in sums)
                print(f'{name} {rows}x{cols} {label}-sums ASCII: {txt!r}')
            # reading 2: sums as a1z26
            if all(1 <= s <= 26 for s in sums):
                txt = ''.join(chr(96+s) for s in sums)
                print(f'{name} {rows}x{cols} {label}-sums A1Z26: {txt!r}')
            # reading 3: sums mod 26 -> letters (only flag if vowel-rich)
            txt = ''.join(chr(97 + (s-1) % 26) for s in sums)
            v = sum(txt.count(c) for c in 'aeiou') / len(txt)
            if 0.25 <= v <= 0.6 and len(txt) >= 6:
                print(f'{name} {rows}x{cols} {label}-sums MOD26 (vowels {v:.2f}): {txt!r}')

try_seg('HEAD', head)
print('---')
try_seg('MID', mid)
print('---')
# whole-string sums too
print('HEAD digitsum =', sum(A1[c] for c in head), ' MID digitsum =', sum(A1[c] for c in mid))
