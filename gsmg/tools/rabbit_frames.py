from PIL import Image, ImageSequence
from collections import Counter
gif = Image.open('data/external/terraria/Bunny.gif')
frames = [f.convert('RGBA') for f in ImageSequence.Iterator(gif)]
print('frames:', len(frames), 'size:', frames[0].size)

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
obs = set()
for uy in range(20):
    for ux in range(16):
        cx, cy = X0 + ux*U + U//2, Y0 + uy*U + U//2
        if cy >= GS or cx >= GS: continue
        r = max(i for i in range(N) if bound(i) <= cy)
        c = max(i for i in range(N) if bound(i) <= cx)
        if px[cx, cy] != expected[(r, c)]:
            obs.add((ux, uy))
print('observed units (extended window):', len(obs))

def cellcol(ux, uy):
    cx, cy = X0 + ux*U + U//2, Y0 + uy*U + U//2
    if cx >= GS or cy >= GS: return None
    r = max(i for i in range(N) if bound(i) <= cy)
    c = max(i for i in range(N) if bound(i) <= cx)
    return expected[(r, c)]

best = []
for fi, fr in enumerate(frames):
    fpx = fr.load(); W, H = fr.size
    # native downsample 2x; dark = near-black or navy outline
    out = set()
    for uy in range(H//2):
        for ux in range(W//2):
            p = fpx[2*ux, 2*uy]
            if p[3] > 0 and p[0]+p[1]+p[2] < 250:
                out.add((ux, uy))
    # try small placement offsets dx,dy in units
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            pred = set()
            ok = True
            for (ux, uy) in out:
                q = (ux+dx, uy+dy)
                cc = cellcol(*q)
                if cc is None: ok = False; break
                if cc != (0, 0, 0): pred.add(q)
            if not ok: continue
            miss = len(obs ^ pred)
            best.append((miss, fi, dx, dy, len(pred)))
best.sort()
for m in best[:6]:
    print('sym-diff %d  frame %d  offset (%d,%d)  predicted %d' % m)
