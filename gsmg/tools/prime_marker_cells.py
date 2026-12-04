"""Test the composite-marker cell alignment and the consecutive-prime offsets."""
import base64
from collections import Counter
from hashlib import new, sha256
from itertools import product
from math import isqrt
from pathlib import Path
import re
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'data' / 'testnetbtc'
sys.path.insert(0, str(ARCHIVE / 'walkthrough'))
from verify import PRIZE_PUB, aes_stages, b58check, beaufort, openssl_decrypt, spiral_ccw_from_top_left


def image_data():
    with Image.open(ARCHIVE / 'reference/artifacts/images/puzzle.png') as image:
        rgb = image.convert('RGB')
    colors = []
    for r in range(14):
        row = []
        for c in range(14):
            box = (75*c, 75*r, min(75*(c+1), rgb.width), 75*(r+1))
            row.append(max(rgb.crop(box).getcolors())[1])
        colors.append(row)
    blue, yellow = (63, 72, 204), (255, 242, 0)
    grid = [[int(c in (blue, (0, 0, 0))) for c in row] for row in colors]
    path = spiral_ccw_from_top_left()
    marks = [i for i, (r, c) in enumerate(path) if colors[r][c] in (blue, yellow)]
    assert marks == list(range(7, 192, 8))
    bits = ''.join(str(grid[r][c]) for r, c in path)
    url = bytes(int(bits[i:i+8], 2) for i in range(0, 192, 8))
    assert url == b'gsmg.io/theseedisplanted' and bits[192:] == '0000'
    composite = [i for i in marks if any(i % d == 0 for d in range(2, isqrt(i)+1))]
    cells = [p for i in composite for p in path[i-7:i]]
    assert len(set(cells)) == len(cells) == 91
    return grid, cells, composite


OFFSETS = tuple(product((-1, 0, 1), repeat=2))


def pixel(grid, r, c, edge):
    if 0 <= r < 14 and 0 <= c < 14:
        return grid[r][c]
    if edge in ('zero', 'one'):
        return int(edge == 'one')
    adjust = {
        'wrap': lambda x: x % 14,
        'clamp': lambda x: min(13, max(x, 0)),
        'reflect': lambda x: min(abs(x), 26-x),
    }[edge]
    return grid[adjust(r)][adjust(c)]


def can_label(counts, target):
    """Can each observed sum be given one fixed letter, in any cell order?"""
    if len(counts) < len(target):
        return False
    if len(counts) == len(target):
        return sorted(counts) == sorted(target)
    # A 3x3 binary sum has at most ten values and DBBI has nine letters.
    assert len(counts) == len(target) + 1
    for a in range(len(counts)):
        for b in range(a):
            merged = [v for i, v in enumerate(counts) if i not in (a, b)]
            if sorted(merged + [counts[a]+counts[b]]) == sorted(target):
                return True
    return False


def layouts(seq):
    """Align 13 groups of seven, including a transpose and both axis directions."""
    for transposed, backwards, little_endian in product((False, True), repeat=3):
        yield [seq[13*j+i if transposed else 7*i+j]
               for i in (reversed(range(13)) if backwards else range(13))
               for j in (reversed(range(7)) if little_endian else range(7))]


def can_read(symbols, windows, target):
    # Each symbol may pick any one of the nine cells, consistently in every use.
    # Different symbols may even use the same cell.
    choices = {}
    for symbol, window, bit in zip(symbols, windows, target, strict=True):
        allowed = choices.setdefault(symbol, set(range(9)))
        allowed.intersection_update(i for i, value in enumerate(window) if value == bit)
        if not allowed:
            return False
    return True


def check_prime_sums(grid, soup):
    # This model assigns primes to every marker. The 91-cell test filters
    # markers by whether their spiral position is prime.
    primes = [n for n in range(2, 90) if all(n % d for d in range(2, isqrt(n)+1))]
    marks = spiral_ccw_from_top_left()[7:192:8]
    sums = [sum(p for p, (r, c) in zip(primes, marks, strict=True) if grid[r][c] == bit)
            for bit in (0, 1)]
    print('Consecutive-prime sums (yellow, blue):', sums)
    low, high = sums
    source = aes_stages()['phase3'][447:1986].decode('latin-1').encode('cp273')
    speech = beaufort(source.decode('ascii'), 'thematrixhasyou')
    assert sha256(speech.encode()).hexdigest() == '90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281'
    print('Speech at yellow offset:', speech[low:low+24])

    def decimal_bytes(letters):
        digits = ''.join('0' if c == 'o' else str(ord(c)-96) for c in letters)
        number = int(digits)
        return number.to_bytes((number.bit_length()+7)//8, 'big')

    assert decimal_bytes(soup[830:859]) == b'thispassword'
    faed = soup[195:765]
    assert len(faed) == 570 and set(faed) == set('abcdefghi')
    width = high-low
    windows = [decimal_bytes(faed[i:i+width]) for i in range(len(faed)-width+1)]
    candidate = windows[low]
    coords = [(i, w) for i, w in enumerate(windows) if re.fullmatch(rb'[A-N][1-9]', w)]
    print('FAED slice and decoded bytes:', faed[low:high], candidate)
    print('Single-letter, single-digit grid coordinates:', coords, 'of', len(windows))
    hex_windows = [(i, w) for i, w in enumerate(windows) if re.fullmatch(rb'[0-9A-F]{2}', w)]
    pubhash = new('ripemd160', sha256(PRIZE_PUB).digest()).digest()
    assert b58check(b'\x00' + pubhash) == '1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe'
    print('Uppercase hex pairs:', hex_windows, 'of', len(windows))
    print('Prize HASH160:', pubhash.hex(), 'next FAED window:', windows[high].hex())
    print('Locations of next expected hex pair:', [i for i, w in enumerate(windows)
                                                  if w == pubhash[1:2].hex().upper().encode()])
    work = ROOT / 'work'

    def envelope(name):
        return base64.b64decode(''.join((work / name).read_text().split()), validate=True)

    known = b'250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c'
    assert b'waiting for you' in openssl_decrypt(envelope('phase3.2.txt'), known, 'sha256')
    names = ('salphaseion-blob.txt', 'cosmic-duality.txt', 'phase32-trailing-blob.txt',
             'salphaseion-blob-line1.txt')
    for name in names:
        outcomes = [openssl_decrypt(envelope(name), pw, 'sha256') is not None
                    for pw in (candidate, sha256(candidate).hexdigest().encode('ascii'))]
        print('Valid padding (raw, hashed) for', name, outcomes)


def main():
    grid, cells, marks = image_data()
    soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
    start = soup.index('abbabbababbaaaab')
    symbols = soup[:start]
    assert len(symbols) == 91 and set(symbols) == set('abcdefghi')
    label_bits = soup[start:start+104].translate(str.maketrans('ab', '01'))
    label = bytes(int(label_bits[i:i+8], 2) for i in range(0, 104, 8))
    assert label == b'matrixsumlist'
    target = [int(bit) for ch in label for bit in format(ch, '07b')]
    target_layouts = list(layouts(target))
    sum_tests = sum_hits = reads = read_hits = 0
    for edge in ('zero', 'one', 'wrap', 'clamp', 'reflect'):
        windows = [tuple(pixel(grid, r+dr, c+dc, edge) for dr, dc in OFFSETS)
                   for r, c in cells]
        planted = [w[ord(s)-ord('a')] for s, w in zip(symbols, windows)]
        assert can_read(symbols, windows, planted)
        # Seven or fewer binary cells give at most eight sums, too few for DBBI.
        for omit in (None, *range(9)):
            sums = [sum(w) if omit is None else sum(w)-w[omit] for w in windows]
            sum_tests += 1
            sum_hits += can_label(list(Counter(sums).values()), list(Counter(symbols).values()))
        for symbol_order in layouts(symbols):
            for desired in target_layouts:
                for flip in (0, 1):
                    reads += 1
                    read_hits += can_read(symbol_order, windows, [b ^ flip for b in desired])
    assert can_label([3, 4, 5], [5, 3, 4]) and can_label([1, 2, 4], [3, 4])
    print('Composite marker positions:', marks)
    print('3x3 sum histograms compatible with DBBI:', sum_hits, '/', sum_tests)
    print('Neighbor selections compatible with matrixsumlist:', read_hits, '/', reads)
    check_prime_sums(grid, soup)


if __name__ == '__main__':
    main()
