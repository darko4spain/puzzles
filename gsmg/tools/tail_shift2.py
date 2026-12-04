"""Task 5 (fast): rigid tail-block translation test."""
from PIL import Image
from collections import Counter
old = Image.open('data/external/terraria/Bunny_old.png').convert('RGBA')
spx = old.load()
outline = set()
for uy in range(13):
    for ux in range(14):
        p = spx[2*ux, 2*uy]
        if p[3] > 0 and (p[0], p[1], p[2]) == (0, 0, 0):
            outline.add((ux, uy))
im = Image.open('data/testnetbtc/reference/artifacts/images/puzzle.png').convert('RGB')
px = im.load()
N, GS, U, X0, Y0 = 14, 1048, 15, 480, 452
def bound(i): return round(i * GS / N)
bnds = [bound(i) for i in range(N+1)]
import bisect
expected = {}
for r in range(N):
    for c in range(N):
        cnt = Counter(px[x, y] for y in range(bnds[r], bnds[r+1], 3)
                               for x in range(bnds[c], bnds[c+1], 3))
        expected[(r, c)] = cnt.most_common(1)[0][0]
WIN = (470, 430, 760, 660)
W = WIN[2]-WIN[0]; H = WIN[3]-WIN[1]
# nonblack-cell mask + observed mask as flat bytearrays
nb = bytearray(W*H); ob = bytearray(W*H)
for y in range(WIN[1], WIN[3]):
    r = bisect.bisect_right(bnds, y) - 1
    for x in range(WIN[0], WIN[2]):
        c = bisect.bisect_right(bnds, x) - 1
        k = (y-WIN[1])*W + (x-WIN[0])
        if expected[(r, c)] != (0, 0, 0):
            nb[k] = 1
            if px[x, y] == (0, 0, 0):
                ob[k] = 1
print('observed pixels:', sum(ob))
def paint(units, dx, dy, buf):
    for (ux, uy) in units:
        for yy in range(Y0+uy*U+dy, Y0+uy*U+U+dy):
            ky = (yy-WIN[1])*W
            for xx in range(X0+ux*U+dx, X0+ux*U+U+dx):
                k = ky + (xx-WIN[0])
                if 0 <= xx-WIN[0] < W and 0 <= yy-WIN[1] < H and nb[k]:
                    buf[k] = 1
for desc, tail in (('cols>=11', {u for u in outline if u[0] >= 11}),
                   ('cols>=10', {u for u in outline if u[0] >= 10}),
                   ('cols>=11 or row9', {u for u in outline if u[0] >= 11 or u[1] == 9})):
    body = outline - tail
    base = bytearray(W*H); paint(body, 0, 0, base)
    best = []
    for dx in range(-22, 23):
        for dy in range(-22, 23):
            buf = bytearray(base)
            paint(tail, dx, dy, buf)
            d = sum(a ^ b for a, b in zip(buf, ob))
            best.append((d, dx, dy))
    best.sort()
    print(desc, 'best:', best[:4])
