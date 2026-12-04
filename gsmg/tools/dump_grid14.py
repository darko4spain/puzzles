"""One-time dump of the 14x14 puzzle.png cell classes -> work/grid14_klass.txt
(row-major, one class per line). Selftest: spiral bits must spell the URL."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
with Image.open(ROOT / 'data/testnetbtc/reference/artifacts/images/puzzle.png') as im:
    rgb = im.convert('RGB')
colors = []
for r in range(14):
    for c in range(14):
        box = (75 * c, 75 * r, min(75 * (c + 1), rgb.width), 75 * (r + 1))
        colors.append(max(rgb.crop(box).getcolors())[1])
BLUE, YELLOW, FEFE = (63, 72, 204), (255, 242, 0), (254, 254, 254)
klass = ['blue' if col == BLUE else 'yellow' if col == YELLOW
         else 'fefe' if col == FEFE else 'black' if sum(col) < 150 else 'white'
         for col in colors]
assert klass.count('blue') == 15 and klass.count('yellow') == 9 and klass.count('fefe') == 1

def spiral(n=14):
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

gridbit = {(r, c): int(colors[r * 14 + c] in (BLUE, (0, 0, 0))) for r in range(14) for c in range(14)}
bits = ''.join(str(gridbit[p]) for p in spiral())
url = bytes(int(bits[i:i + 8], 2) for i in range(0, 192, 8))
assert url == b'gsmg.io/theseedisplanted', 'selftest failed'
(ROOT / 'work/grid14_klass.txt').write_text('\n'.join(klass) + '\n')
print('SELFTEST OK (URL reproduced); klass dumped')
