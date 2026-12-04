"""Terraria-bunny provenance step 1-2: isolate the rabbit deviation mask.
Reads the held poster PNG (untrusted DATA only; no code loaded from it)."""
from PIL import Image
from collections import Counter
im = Image.open('data/testnetbtc/reference/artifacts/images/puzzle.png').convert('RGB')
W, H = im.size
px = im.load()
N, GS = 14, 1048  # grid occupies top 1048x1048
def bound(i): return round(i * GS / N)

# cell expected colour = most common colour in the cell (rabbit is small, never majority)
expected = {}
pal = Counter()
for r in range(N):
    for c in range(N):
        x0, x1, y0, y1 = bound(c), bound(c+1), bound(r), bound(r+1)
        cnt = Counter(px[x, y] for y in range(y0, y1, 3) for x in range(x0, x1, 3))
        col = cnt.most_common(1)[0][0]
        expected[(r, c)] = col
        pal[col] += 1
print('palette (cells):', dict(pal))

# deviation pixels
dev = []
for y in range(GS):
    for x in range(GS):
        r, c = min(N-1, y*N//GS), min(N-1, x*N//GS)
        # exact cell via bounds
        while x >= bound(c+1): c += 1
        while y >= bound(r+1): r += 1
        if px[x, y] != expected[(r, c)]:
            dev.append((x, y, px[x, y]))
xs = [d[0] for d in dev]; ys = [d[1] for d in dev]
print('deviation pixels:', len(dev), ' bbox x[%d..%d] y[%d..%d]' % (min(xs), max(xs), min(ys), max(ys)))
cols = Counter(d[2] for d in dev)
print('deviation colours:', dict(cols.most_common(6)))

# estimate pixel-art unit: gcd of horizontal run lengths of black deviations
from math import gcd
runs = []
devset = {(x, y): col for x, y, col in dev}
for y in range(min(ys), max(ys)+1):
    x = min(xs); run = 0
    for x in range(min(xs), max(xs)+2):
        if devset.get((x, y), None) == (0, 0, 0):
            run += 1
        else:
            if run: runs.append(run); run = 0
g = 0
rc = Counter(runs)
print('black run lengths (top):', rc.most_common(8))
