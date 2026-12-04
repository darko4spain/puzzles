"""Round-9 verification (user-relayed ChatGPT claim, 2026-12-01).

Claimed DBBI91 prime-slot grammar: read DBBI91 left-to-right into logical
cells 1,2,3,...; at a PRIME-numbered cell consume the marker 'b' (1 char) or
'be' (2 chars); at a NONPRIME cell consume exactly one ordinary (non-b) char.
Claim: exactly two complete parses exist —
  83 cells: 15 'b', 8 'be', 60 ordinary
  84 cells: 16 'b', 7 'be', 61 ordinary
and the 83-cell marker sequence matches the first 23 special-colour poster
markers when the FEFE anomaly counts as blue-equivalent.
"""
import sys
from pathlib import Path
def isprime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))

ROOT = Path(__file__).resolve().parents[1]
soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
DBBI = soup[:91]
print('DBBI91:', DBBI)
print("count of 'b' in DBBI91:", DBBI.count('b'))
print("count of 'be' bigrams:", DBBI.count('be'))
print('primes <=83:', sum(1 for i in range(1, 84) if isprime(i)),
      ' primes <=84:', sum(1 for i in range(1, 85) if isprime(i)))

# enumerate all complete parses
parses = []

def dfs(pos, cell, markers):
    if pos == len(DBBI):
        parses.append(list(markers))
        return
    if isprime(cell):
        if DBBI[pos] == 'b':
            # 'be' marker
            if DBBI[pos:pos+2] == 'be':
                markers.append(('be', cell, pos))
                dfs(pos + 2, cell + 1, markers)
                markers.pop()
            # 'b' marker
            markers.append(('b', cell, pos))
            dfs(pos + 1, cell + 1, markers)
            markers.pop()
        # prime cell but stream char isn't 'b' -> dead branch
    else:
        # ordinary char: any symbol (claim's arithmetic needs 25-23=2 b's
        # to be consumable as ordinary)
        dfs(pos + 1, cell + 1, markers)

dfs(0, 1, [])
print(f'\n{len(parses)} complete parse(s)')
for p in parses:
    nb = sum(1 for m in p if m[0] == 'b')
    nbe = sum(1 for m in p if m[0] == 'be')
    ncells = p[-1][1] if p else 0
    # total cells = cells consumed = markers + ordinaries
    total_chars = nb + 2 * nbe
    ordinary = len(DBBI) - total_chars
    cells = len(p) + ordinary
    seq = ''.join('B' if m[0] == 'b' else 'E' for m in p)
    print(f'cells={cells} b={nb} be={nbe} ordinary={ordinary} seq={seq}')
    print('  marker cells:', [m[1] for m in p])
    print('  marker stream positions:', [m[2] for m in p])
    # the ordinary (non-marker) characters, in order
    used = set()
    for m in p:
        used.add(m[2])
        if m[0] == 'be':
            used.add(m[2] + 1)
    ordinary_str = ''.join(c for i, c in enumerate(DBBI) if i not in used)
    print('  ordinary stream (%d):' % len(ordinary_str), ordinary_str)

# ---- poster marker comparison ----
# special cells of the 14x14 grid: 15 blue, 9 yellow, 1 FEFE
# (work/grid14_klass.txt dumped by tools/dump_grid14.py, URL selftest OK)
klass = (ROOT / 'work/grid14_klass.txt').read_text().split()
assert klass.count('blue') == 15 and klass.count('yellow') == 9 and klass.count('fefe') == 1

def spiral_ccw_from_top_left(n=14):
    """(0,0), DOWN first, then right, up, left, ... inward (certified in verify.py)."""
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
path = spiral_ccw_from_top_left()
order_sp = [p[0] * 14 + p[1] for p in path]

# parse marker sequences, B = 'b', E = 'be'
pseqs = {}
for p in parses:
    nb = sum(1 for m in p if m[0] == 'b')
    nbe = sum(1 for m in p if m[0] == 'be')
    pseqs[f'{nb}b{nbe}be'] = ''.join('B' if m[0] == 'b' else 'Y' for m in p)

for tag, order in (('rowmajor', list(range(196))), ('spiral', order_sp),
                   ('rowmajor-rev', list(range(195, -1, -1))),
                   ('spiral-rev', order_sp[::-1])):
    special = [(i, klass[i]) for i in order if klass[i] in ('blue', 'yellow', 'fefe')]
    for femode in ('blue', 'yellow', 'skip'):
        seq = ''.join(('B' if femode == 'blue' else 'Y') if k == 'fefe'
                      else ('B' if k == 'blue' else 'Y')
                      for _, k in special if not (k == 'fefe' and femode == 'skip'))
        for ptag, ps in pseqs.items():
            # compare: markers b<->blue(B), be<->yellow(Y); first 23 of poster seq
            for mapmode in ('b=B', 'b=Y'):
                cand = seq[:23] if mapmode == 'b=B' else seq[:23].translate(str.maketrans('BY', 'YB'))
                if cand == ps:
                    print(f'MATCH {tag} fe={femode} {ptag} map={mapmode}: {ps}')
                    rest = seq[23:]
                    specs = [i for i, _ in special]
                    print(f'   remaining specials after 23: {rest} at cells {specs[23:]}')
                    fe_idx = [j for j, (_, k) in enumerate(special) if k == 'fefe']
                    print(f'   fefe is special #%d (0-based) in this order' % fe_idx[0])
        if femode == 'blue' and tag in ('rowmajor', 'spiral'):
            print(f'{tag} fe=blue poster seq ({len(seq)}): {seq}')
