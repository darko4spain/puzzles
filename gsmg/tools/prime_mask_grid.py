#!/usr/bin/env python3 -I
"""W-06: prime-masked 14x14 grid readings (the un-logged family).

Selftest: unmasked grid through the CCW spiral must spell gsmg.io/theseedisplanted.
Then: ops {zero, set, flip} at prime/composite positions under 4 numberings x
index bases -> (a) spiral ASCII re-read, (b) row/col sum lists -> emitted as
passwords, (c) 196-bit scalars -> left for key check by caller script.

Usage: prime_mask_grid.py [--emit <candfile>]
"""
import sys

MATRIX = """
0 0 1 1 0 1 0 0 1 0 1 1 0 0
1 1 1 1 0 0 1 1 1 0 1 0 1 1
1 1 0 1 1 1 0 1 0 0 1 0 0 1
0 1 1 0 1 0 0 0 0 1 1 1 0 1
0 1 1 0 0 0 1 1 0 0 0 1 1 0
1 0 0 1 1 0 0 0 1 0 0 0 1 1
1 0 0 1 1 1 0 0 0 1 0 0 0 0
1 1 1 0 0 0 0 0 0 0 1 0 0 0
0 0 0 1 1 1 0 1 1 1 1 1 0 1
1 1 1 1 1 1 0 0 1 1 0 0 0 1
1 1 0 1 0 0 0 0 0 1 1 0 1 1
1 1 1 1 0 0 1 0 1 0 1 1 0 0
0 1 0 1 1 1 0 1 0 0 0 1 1 0
0 1 1 0 1 1 0 1 1 0 1 0 1 1
""".strip()
GRID = [[int(x) for x in row.split()] for row in MATRIX.split('\n')]
N = 14

def spiral_ccw_coords(n):
    """counterclockwise spiral from top-left: down the left edge first."""
    top, bottom, left, right = 0, n-1, 0, n-1
    out = []
    while top <= bottom and left <= right:
        for r in range(top, bottom+1):
            out.append((r, left))
        left += 1
        if left > right: break
        for c in range(left, right+1):
            out.append((bottom, c))
        bottom -= 1
        if top > bottom: break
        for r in range(bottom, top-1, -1):
            out.append((r, right))
        right -= 1
        if left > right: break
        for c in range(right, left-1, -1):
            out.append((top, c))
        top += 1
    return out

SPIRAL = spiral_ccw_coords(N)
assert len(SPIRAL) == 196

def spiral_read(grid):
    bits = ''.join(str(grid[r][c]) for r, c in SPIRAL)
    out = []
    for i in range(0, len(bits)-7, 8):
        out.append(int(bits[i:i+8], 2))
    return bytes(out), bits

# --- SELFTEST ---
b, bits = spiral_read(GRID)
expect = b'gsmg.io/theseedisplanted'
assert b[:24] == expect, b[:24]
print(f'SELFTEST OK: spiral reproduces {expect.decode()} (leftover bits: {bits[192:]})')

def sieve(n):
    s = [False, False] + [True]*(n-1)
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = [False]*len(s[i*i::i])
    return s
ISP = sieve(200)

NUMBERINGS = {
    'rowmajor': [(r, c) for r in range(N) for c in range(N)],
    'colmajor': [(r, c) for c in range(N) for r in range(N)],
    'spiral': SPIRAL,
    'spiral_rev': SPIRAL[::-1],
}

def printable(bs):
    return all(32 <= x < 127 for x in bs)

emit = []
hits = []
for num_lab, order in NUMBERINGS.items():
    for base in (0, 1):
        for sel_lab in ('prime', 'composite'):
            mask = set()
            for i, rc in enumerate(order):
                idx = i + base
                if ISP[idx] == (sel_lab == 'prime'):
                    mask.add(rc)
            for op_lab, op in (('zero', lambda v: 0), ('one', lambda v: 1),
                               ('flip', lambda v: 1-v)):
                g = [[op(GRID[r][c]) if (r, c) in mask else GRID[r][c]
                      for c in range(N)] for r in range(N)]
                bs, bits = spiral_read(g)
                tag = f'{num_lab}.b{base}.{sel_lab}.{op_lab}'
                if printable(bs):
                    hits.append((tag, bs))
                    print(f'PRINTABLE {tag}: {bs!r}')
                # sum lists
                rs = [sum(row) for row in g]
                cs = [sum(col) for col in zip(*g)]
                for slab, sums in (('rows', rs), ('cols', cs), ('rowscols', rs+cs)):
                    emit.append(f'{"".join(str(x) for x in sums)}')
                # scalar from masked grid bits (row-major and spiral)
                emit.append(format(int(bits, 2), 'x'))

if '--emit' in sys.argv:
    out = sys.argv[sys.argv.index('--emit')+1]
    uniq = sorted(set(emit))
    with open(out, 'w') as f:
        f.write('\n'.join(uniq) + '\n')
    print(f'emitted {len(uniq)} unique candidate strings to {out}')
print(f'{len(hits)} printable spiral re-reads')
