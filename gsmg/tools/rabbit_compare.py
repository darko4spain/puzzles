"""Terraria old-bunny outline vs poster rabbit mask: exact unit-level comparison."""
from PIL import Image
from collections import Counter
# --- sprite native outline (old, downsample 2x) ---
sp = Image.open('data/external/terraria/Bunny_old.png').convert('RGBA')
spx = sp.load()
outline = set(); body = set()
for uy in range(13):
    for ux in range(14):
        r, g, b, a = spx[2*ux, 2*uy]
        if a == 0: continue
        if (r, g, b) == (0, 0, 0): outline.add((ux, uy))
        else: body.add((ux, uy))
# verify 2x purity
pure = all(spx[2*ux, 2*uy] == spx[2*ux+1, 2*uy] == spx[2*ux, 2*uy+1] == spx[2*ux+1, 2*uy+1]
           for uy in range(13) for ux in range(14))
print('sprite is exact 2x upscale:', pure, '| outline units:', len(outline), 'body units:', len(body))
# --- poster mask ---
im = Image.open('data/testnetbtc/reference/artifacts/images/puzzle.png').convert('RGB')
px = im.load()
N, GS, U = 14, 1048, 15
def bound(i): return round(i * GS / N)
expected = {}
for r in range(N):
    for c in range(N):
        cnt = Counter(px[x, y] for y in range(bound(r), bound(r+1), 3)
                               for x in range(bound(c), bound(c+1), 3))
        expected[(r, c)] = cnt.most_common(1)[0][0]
X0, Y0 = 480, 452
obs = set()
for uy in range(13):
    for ux in range(14):
        cx, cy = X0 + ux*U + U//2, Y0 + uy*U + U//2
        r = max(i for i in range(N) if bound(i) <= cy)
        c = max(i for i in range(N) if bound(i) <= cx)
        if px[cx, cy] != expected[(r, c)]:
            obs.add((ux, uy))
# prediction: outline unit visible iff poster cell under it is NOT black
pred = set()
hidden = []
for (ux, uy) in outline:
    cx, cy = X0 + ux*U + U//2, Y0 + uy*U + U//2
    r = max(i for i in range(N) if bound(i) <= cy)
    c = max(i for i in range(N) if bound(i) <= cx)
    if expected[(r, c)] != (0, 0, 0):
        pred.add((ux, uy))
    else:
        hidden.append((ux, uy))
print('observed units:', len(obs), ' predicted visible:', len(pred), ' hidden-over-black:', len(hidden))
print('EXACT MATCH:', obs == pred)
print('observed-not-predicted:', sorted(obs - pred))
print('predicted-not-observed:', sorted(pred - obs))
# body check: opaque compositing would show white body over black cells
body_over_black = [u for u in body for _ in [0]
                   if expected[(max(i for i in range(N) if bound(i) <= Y0+u[1]*U+U//2),
                                max(i for i in range(N) if bound(i) <= X0+u[0]*U+U//2))] == (0,0,0)]
print('body units over black cells (would be visible if opaque):', len(body_over_black),
      '-> outline-only compositing', 'CONFIRMED' if len(body_over_black) > 0 else 'untestable')
# residual at pixel level inside matched units: any pixel differing from solid?
