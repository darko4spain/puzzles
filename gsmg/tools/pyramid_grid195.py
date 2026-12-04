"""Two external-AI hypotheses (user-relayed, 2026-12-01), both verified-new vs ledger.

A) Square-pyramidal partition: 91 = P6 (1^2+..+6^2), 285 = P9, 570 = 2*P9.
   Partition the a-i digit streams into consecutive k x k layers; per-layer
   sums / diagonal sums / centers / corners -> concat lists as candidates.

B) 195 = 91 + 104 = 196 - 1: the soup's first 195 symbols exactly fill the
   14x14 opening grid minus the one anomalous #FEFEFE cell. Fill (spiral and
   row-major, skipping the anomaly; plus full-196 variants), then read out by
   row/col/spiral/color-class; outputs -> candidates + token scan.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data/testnetbtc/walkthrough'))
from verify import spiral_ccw_from_top_left
from PIL import Image

soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
DBBI, FAED = soup[:91], soup[195:765]
assert len(FAED) == 570

cands = set()
TOKENS = ('btcseed', 'yinyang', 'matrix', 'enter', 'password', 'prime',
          'seed', 'key', 'door', 'salvation')


def digits(s):
    return ''.join(str(ord(c) - 96) for c in s)


# ---------- A) pyramid partitions ----------
def pyramid(stream, kmax):
    layers, off = [], 0
    for k in range(1, kmax + 1):
        layers.append(stream[off:off + k * k])
        off += k * k
    assert off == len(stream)
    return layers


def layer_features(layers):
    val = lambda c: ord(c) - 96
    sums = [sum(val(c) for c in L) for L in layers]
    diags = [sum(val(L[i * k + i]) for i in range(k))
             for k, L in zip(range(1, len(layers) + 1), layers)]
    antis = [sum(val(L[i * k + (k - 1 - i)]) for i in range(k))
             for k, L in zip(range(1, len(layers) + 1), layers)]
    centers = [val(L[(k * k) // 2]) if k % 2 else None
               for k, L in zip(range(1, len(layers) + 1), layers)]
    centers = [c for c in centers if c is not None]
    return {'sums': sums, 'diags': diags, 'antis': antis, 'centers': centers}


streams = {
    'dbbi': (DBBI, 6),
    'dbbirev': (DBBI[::-1], 6),
    'faedh1': (FAED[:285], 9), 'faedh2': (FAED[285:], 9),
    'faedh1rev': (FAED[:285][::-1], 9), 'faedh2rev': (FAED[285:][::-1], 9),
    'faedeven': (FAED[0::2], 9), 'faedodd': (FAED[1::2], 9),
}
for name, (s, kmax) in streams.items():
    f = layer_features(pyramid(s, kmax))
    for fname, vals in f.items():
        cands.add(''.join(map(str, vals)))
        cands.add(','.join(map(str, vals)))
# both pyramids of 570 joined
for a, b in (('faedh1', 'faedh2'), ('faedeven', 'faedodd')):
    fa = layer_features(pyramid(streams[a][0], 9))['sums']
    fb = layer_features(pyramid(streams[b][0], 9))['sums']
    cands.add(''.join(map(str, fa + fb)))
    cands.add(''.join(map(str, fb + fa)))

print('DBBI pyramid layer sums:',
      layer_features(pyramid(DBBI, 6))['sums'])

# ---------- B) the 195 -> 196-grid fill ----------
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
assert klass.count('fefe') == 1 and klass.count('blue') == 15
path = spiral_ccw_from_top_left()          # list of (r,c), len 196
# certify orientation: grid bits along spiral spell the URL
gridbit = {(r, c): int(colors[r * 14 + c] in (BLUE, (0, 0, 0)))
           for r in range(14) for c in range(14)}
bits = ''.join(str(gridbit[p]) for p in path)
url = bytes(int(bits[i:i + 8], 2) for i in range(0, 192, 8))
assert url == b'gsmg.io/theseedisplanted', 'spiral orientation selftest failed'
print('spiral selftest OK (URL reproduced)')

anom_rm = klass.index('fefe')              # row-major index
anom_sp = [i for i, p in enumerate(path) if p[0] * 14 + p[1] == anom_rm][0]
print('anomaly: row-major', anom_rm, 'spiral', anom_sp)

fills = {}
# spiral fill skipping anomaly (195 symbols), and full-196
order_sp = [p[0] * 14 + p[1] for p in path]
seq195 = soup[:195]
for tag, order, skip in (('spiralskip', order_sp, anom_rm),
                         ('rowmajskip', list(range(196)), anom_rm),
                         ('spiral196', order_sp, None),
                         ('rowmaj196', list(range(196)), None)):
    cellvals = {}
    src = soup[:195] if skip is not None else soup[:196]
    i = 0
    for cell in order:
        if skip is not None and cell == skip:
            continue
        cellvals[cell] = src[i]
        i += 1
    fills[tag] = cellvals

for tag, cv in fills.items():
    full = ''.join(cv.get(i, '.') for i in range(196))
    reads = {
        'rowmaj': full.replace('.', ''),
        'colmaj': ''.join(cv.get(r * 14 + c, '') for c in range(14) for r in range(14)),
        'spiral': ''.join(cv.get(i, '') for i in order_sp if i in cv),
        'black': ''.join(cv.get(i, '') for i in range(196) if klass[i] == 'black' and i in cv),
        'white': ''.join(cv.get(i, '') for i in range(196) if klass[i] == 'white' and i in cv),
        'colored': ''.join(cv.get(i, '') for i in range(196) if klass[i] in ('blue', 'yellow') and i in cv),
        'blue': ''.join(cv.get(i, '') for i in range(196) if klass[i] == 'blue' and i in cv),
        'yellow': ''.join(cv.get(i, '') for i in range(196) if klass[i] == 'yellow' and i in cv),
    }
    for rname, s in reads.items():
        if not s:
            continue
        cands.add(s)
        cands.add(digits(s))
        low = s.lower()
        for t in TOKENS:
            if t in low:
                print(f'!! token {t} in {tag}.{rname}')
        if rname in ('black', 'white', 'colored', 'blue', 'yellow'):
            print(f'{tag}.{rname} ({len(s)}): {s[:70]}')

out = ROOT / 'work/cands_pyramid195.txt'
out.write_text('\n'.join(sorted(cands)) + '\n')
print(len(cands), 'candidates ->', out.name)
