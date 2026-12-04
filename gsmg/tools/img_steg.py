"""Steg audit of the 8 phase-1 rebus PNGs (pre-registered lead, 2026-12-01).

Checks per image: PNG chunk inventory (non-standard chunks, text chunks,
bytes after IEND), raw-file printable strings, alpha-channel audit, LSB
bit-plane extraction (channels x plane 0/1 x row/col-major x msb/lsb packing)
with printable-run + token scan and per-plane entropy.

Usage: /usr/local/bin/python3 tools/img_steg.py <png...>
"""
import math
import re
import struct
import sys
import zlib
from collections import Counter
from pathlib import Path

from PIL import Image

TOKENS = re.compile(
    rb'Salted__|seed|SEED|key|KEY|btc|BTC|gsmg|GSMG|phase|PHASE|yin|YIN|'
    rb'prime|PRIME|password|matrix', )
STD = {b'IHDR', b'PLTE', b'IDAT', b'IEND', b'tRNS', b'gAMA', b'cHRM', b'sRGB',
       b'iCCP', b'tEXt', b'zTXt', b'iTXt', b'bKGD', b'pHYs', b'sBIT', b'hIST',
       b'tIME', b'sPLT'}


def entropy(bits):
    c = Counter(bits)
    n = len(bits)
    return -sum(v/n * math.log2(v/n) for v in c.values() if v)


def chunks(data):
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    off = 8
    out = []
    while off + 8 <= len(data):
        ln, typ = struct.unpack('>I4s', data[off:off+8])
        body = data[off+8:off+8+ln]
        out.append((typ, body))
        off += 12 + ln
        if typ == b'IEND':
            break
    return out, data[off:]


def printable_runs(b, k=8):
    return re.findall(rb'[ -~]{%d,}' % k, b)


def pack(bits, msb_first=True):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for j, bit in enumerate(bits[i:i+8]):
            v |= bit << ((7 - j) if msb_first else j)
        out.append(v)
    return bytes(out)


def audit(path):
    data = Path(path).read_bytes()
    name = Path(path).name
    report = [f'### {name} ({len(data)} B)']
    cl, trailing = chunks(data)
    inventory = [t.decode('latin1') for t, _ in cl]
    report.append('chunks: ' + ' '.join(inventory))
    for typ, body in cl:
        if typ not in STD:
            report.append(f'  !! NON-STANDARD chunk {typ}: {body[:80]!r}')
        if typ in (b'tEXt', b'iTXt'):
            report.append(f'  !! text chunk: {body[:200]!r}')
        if typ == b'zTXt':
            kw, rest = body.split(b'\x00', 1)
            report.append(f'  !! zTXt {kw!r}: {zlib.decompress(rest[1:])[:200]!r}')
    if trailing:
        report.append(f'  !! {len(trailing)} TRAILING bytes after IEND: {trailing[:120]!r}')

    img = Image.open(path)
    px = list(img.getdata())
    w, h = img.size
    bands = img.getbands()
    if 'A' in bands:
        alphas = Counter(p[3] for p in px)
        if set(alphas) != {255}:
            report.append(f'  alpha values: {dict(sorted(alphas.items()))}')
        else:
            report.append('  alpha: all 255')

    payloads = []
    for ci, band in enumerate(bands):
        for plane in (0, 1):
            vals_row = [(p[ci] >> plane) & 1 for p in px]
            vals_col = [(px[r*w + c][ci] >> plane) & 1
                        for c in range(w) for r in range(h)]
            ent = entropy(vals_row)
            if ent > 0.9:
                report.append(f'  !! HIGH-ENTROPY plane {band}{plane}: H={ent:.3f}')
            else:
                report.append(f'  plane {band}{plane}: H={ent:.3f} '
                              f'ones={sum(vals_row)}/{len(vals_row)}')
            for order, vals in (('row', vals_row), ('col', vals_col)):
                for msb in (True, False):
                    payloads.append((f'{band}{plane}.{order}.{"msb" if msb else "lsb"}',
                                     pack(vals, msb)))
    # interleaved RGB LSB (classic stegano layout)
    rgb = [b for p in px for b in p[:3]]
    for msb in (True, False):
        payloads.append((f'RGBinter.{"msb" if msb else "lsb"}',
                         pack([v & 1 for v in rgb], msb)))

    hits = []
    for tag, blob in payloads:
        for m in TOKENS.finditer(blob):
            hits.append(f'  !! token {m.group()!r} in {tag} at {m.start()}')
        runs = [r for r in printable_runs(blob, 10)]
        for r in runs[:3]:
            hits.append(f'  ?? printable run in {tag}: {r[:80]!r}')
    report += sorted(set(hits))

    for r in printable_runs(data, 9):
        if not any(s in r for s in (b'IDAT', b'IHDR')):
            report.append(f'  raw-file string: {r[:100]!r}')
    return report, payloads


def main():
    for path in sys.argv[1:]:
        rep, _ = audit(path)
        print('\n'.join(rep))
        print()


if __name__ == '__main__':
    main()
