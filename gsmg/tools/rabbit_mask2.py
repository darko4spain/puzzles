from PIL import Image
from collections import Counter
im = Image.open('data/testnetbtc/reference/artifacts/images/puzzle.png').convert('RGB')
px = im.load()
N, GS = 14, 1048
def bound(i): return round(i * GS / N)
expected = {}
for r in range(N):
    for c in range(N):
        cnt = Counter(px[x, y] for y in range(bound(r), bound(r+1), 3)
                               for x in range(bound(c), bound(c+1), 3))
        expected[(r, c)] = cnt.most_common(1)[0][0]
# deviations in central region, away from cell borders by >=3 px
dev = {}
for y in range(380, 720):
    r = max(i for i in range(N) if bound(i) <= y)
    if y - bound(r) < 3 or bound(r+1) - y <= 3: continue
    for x in range(400, 780):
        c = max(i for i in range(N) if bound(i) <= x)
        if x - bound(c) < 3 or bound(c+1) - x <= 3: continue
        p = px[x, y]
        if p != expected[(r, c)]:
            dev[(x, y)] = p
xs = [x for x, y in dev]; ys = [y for x, y in dev]
print('rabbit-region deviation pixels:', len(dev),
      'bbox x[%d..%d] y[%d..%d]' % (min(xs), max(xs), min(ys), max(ys)))
print('colours:', Counter(dev.values()).most_common(4))
# lattice: unit 15, origin at bbox min; sample unit centers
x0, y0, U = min(xs), min(ys), 15
cw = (max(xs) - x0 + 1 + U - 1)//U; ch = (max(ys) - y0 + 1 + U - 1)//U
print('unit grid %dx%d, origin (%d,%d)' % (cw, ch, x0, y0))
art = []
nb = nw = 0
for uy in range(ch):
    row = ''
    for ux in range(cw):
        cx, cy = x0 + ux*U + U//2, y0 + uy*U + U//2
        p = dev.get((cx, cy))
        if p == (0, 0, 0): row += 'B'; nb += 1
        elif p == (255, 255, 255): row += 'w'; nw += 1
        elif p is None: row += '.'
        else: row += '?'
    art.append(row)
print('\n'.join(art))
print('black units:', nb, ' white units:', nw)
# sanity: all deviation pixels snap to lattice?
off = Counter(((x - x0) % U, (y - y0) % U) for x, y in dev)
print('lattice-aligned fraction: pixels at offsets covering full 15x15?', len(off), 'distinct offsets')
