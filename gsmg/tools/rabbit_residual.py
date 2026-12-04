from PIL import Image
from collections import Counter
new = Image.open('data/external/terraria/Bunny.png').convert('RGBA')
old = Image.open('data/external/terraria/Bunny_old.png').convert('RGBA')
def native_outline(im, dark):
    px = im.load(); out = set()
    for uy in range(13):
        for ux in range(14):
            p = px[2*ux, 2*uy]
            if p[3] > 0 and (p[0], p[1], p[2]) == dark:
                out.add((ux, uy))
    return out
o_old = native_outline(old, (0, 0, 0))
o_new = native_outline(new, (56, 61, 97))
print('old outline %d units, new outline %d units' % (len(o_old), len(o_new)))
print('old-vs-new shape diff: old-only %s | new-only %s' % (sorted(o_old - o_new), sorted(o_new - o_old)))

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
RES = [(8,9),(9,9),(12,6),(12,8),(13,6),(13,7),(12,7),(12,9)]
for (ux, uy) in RES:
    x0, y0 = X0 + ux*U, Y0 + uy*U
    blk = Counter(px[x, y] for y in range(y0, y0+U) for x in range(x0, x0+U))
    r = max(i for i in range(N) if bound(i) <= y0 + U//2)
    c = max(i for i in range(N) if bound(i) <= x0 + U//2)
    print('unit (%2d,%2d) px[%d:%d,%d:%d] cell(%d,%d)=%s block:' %
          (ux, uy, x0, x0+U, y0, y0+U, r, c, expected[(r,c)]), blk.most_common(3))
# full-shape test: does poster mask equal NEW-shape outline (black-recoloured) over non-black cells?
obs = set()
for uy in range(13):
    for ux in range(14):
        cx, cy = X0 + ux*U + U//2, Y0 + uy*U + U//2
        r = max(i for i in range(N) if bound(i) <= cy)
        c = max(i for i in range(N) if bound(i) <= cx)
        if px[cx, cy] != expected[(r, c)]:
            obs.add((ux, uy))
for tag, o in (('old', o_old), ('new', o_new)):
    pred = set()
    for (ux, uy) in o:
        cx, cy = X0 + ux*U + U//2, Y0 + uy*U + U//2
        r = max(i for i in range(N) if bound(i) <= cy)
        c = max(i for i in range(N) if bound(i) <= cx)
        if expected[(r, c)] != (0, 0, 0):
            pred.add((ux, uy))
    print('%s-shape: predicted %d, exact match %s, obs-only %s, pred-only %s' %
          (tag, len(pred), obs == pred, sorted(obs - pred), sorted(pred - obs)))
