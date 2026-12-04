"""Task 5: is the tail residual a rigid translation of the sprite's tail block?"""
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
expected = {}
for r in range(N):
    for c in range(N):
        cnt = Counter(px[x, y] for y in range(bound(r), bound(r+1), 3)
                               for x in range(bound(c), bound(c+1), 3))
        expected[(r, c)] = cnt.most_common(1)[0][0]
def cell_of(x, y):
    r = max(i for i in range(N) if bound(i) <= y)
    c = max(i for i in range(N) if bound(i) <= x)
    return (r, c)
# observed black-deviation pixel set in window
WIN = (480, 440, 740, 650)
obspix = set()
for y in range(WIN[1], WIN[3]):
    for x in range(WIN[0], WIN[2]):
        if px[x, y] == (0, 0, 0) and expected[cell_of(x, y)] != (0, 0, 0):
            obspix.add((x, y))
print('observed black pixels (on non-black cells):', len(obspix))
# split sprite: tail block = units with ux >= 11 plus (8,9),(9,9)? NO - define tail block by sprite cols>=11
for split_desc, tail_units in (
    ('cols>=11', {u for u in outline if u[0] >= 11}),
    ('cols>=10', {u for u in outline if u[0] >= 10}),
    ('cols>=11 or row9', {u for u in outline if u[0] >= 11 or u[1] == 9}),
):
    body_units = outline - tail_units
    best = []
    for dx in range(-25, 26):
        for dy in range(-25, 26):
            # predicted pixel set
            mism = 0
            pred = set()
            for (ux, uy) in body_units:
                for yy in range(Y0+uy*U, Y0+uy*U+U):
                    for xx in range(X0+ux*U, X0+ux*U+U):
                        if expected[cell_of(xx, yy)] != (0, 0, 0):
                            pred.add((xx, yy))
            for (ux, uy) in tail_units:
                for yy in range(Y0+uy*U+dy, Y0+uy*U+U+dy):
                    for xx in range(X0+ux*U+dx, X0+ux*U+U+dx):
                        if WIN[0] <= xx < WIN[2] and WIN[1] <= yy < WIN[3] and expected[cell_of(xx, yy)] != (0, 0, 0):
                            pred.add((xx, yy))
            d = len(pred ^ obspix)
            best.append((d, dx, dy))
    best.sort()
    print(split_desc, 'best:', best[:3])
