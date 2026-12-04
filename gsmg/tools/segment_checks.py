"""Reproduce the GSMG segment sizing, separator check, and 479 alignment test."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
from math import comb, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def decode(soup):
    head, faed = soup[:91], soup[195:765]
    square = ''.join(dict.fromkeys(head.upper() + 'ABCDEFGHIKLMNOPQRSTUVWXYZ'))
    coords = [divmod(square.index(c.upper()), 5) for c in faed]
    plain = ''.join(square[5*r+c] for a, b in zip(coords[:285], coords[285:], strict=True)
                    for r, c in zip(a, b))
    assert sha256(plain.encode()).hexdigest() == '0c5d984f90e9baefc09f1d3888e62acbd101f9b0194887e2ae88fc6c9967745e'
    return head, faed, plain


def capped_compositions(total, bins, cap):
    """Ordered nonnegative compositions with every entry at most cap."""
    return sum((-1)**j * comb(bins, j) * comb(total-j*(cap+1)+bins-1, bins-1)
               for j in range(min(bins, total//(cap+1))+1))


def gap_probability(total, bins, longest, second):
    all_ways = comb(total+bins-1, bins-1)
    no_long_gap = capped_compositions(total, bins, longest-1)
    only_one_long = bins * sum(capped_compositions(total-k, bins-1, second-1)
                               for k in range(longest, total+1))
    return (all_ways-no_long_gap-only_one_long) / all_ways


def checksum(body):
    return sha256(sha256(body).digest()).digest()[:4]


def pack(symbols, order, planes):
    bits = [format(order.index(c), '02b') for c in symbols]
    if planes:
        stream = ''.join(b[i] for i in range(2) for b in bits)
    else:
        stream = ''.join(bits)
    return int(stream, 2).to_bytes(len(stream)//8, 'big')


def check_frames(data, marks):
    checks = matches = 0
    for order in permutations('DBCE'):
        for backwards in (False, True):
            step = -1 if backwards else 1
            for planes in (False, True):
                body = pack(data[::step], order, planes)
                expected = pack(marks[::step], order, planes)
                frames = [body]
                for half in (body[:32], body[32:]):
                    frames.extend((b'\x80'+half, b'\x80'+half+b'\x01'))
                checks += len(frames)
                matches += sum(checksum(frame) == expected for frame in frames)
    return matches, checks


def table_errors(head, window, text):
    counts = defaultdict(Counter)
    for a, b, t in zip(head, window, text, strict=True):
        counts[a, b][t] += 1
    return len(text)-sum(max(c.values()) for c in counts.values())


def selector_can_spell(tokens, required):
    maps, used = {}, {}
    for (selector, letter), digit in zip(tokens, required, strict=True):
        if maps.setdefault((selector, letter), digit) != digit:
            return False
        if used.setdefault((selector, digit), letter) != letter:
            return False
    return True


def keyword_partition(head, faed, decoded, sentence):
    complete = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
    prefix = ''.join(dict.fromkeys(head.upper()))
    square = ''.join(dict.fromkeys(prefix + complete))
    keyword = next(prefix[:n] for n in range(len(prefix)+1)
                   if ''.join(dict.fromkeys(prefix[:n]+complete)) == square)
    payload = decoded[1::2]
    ordinary = set(payload)-set('IO')
    hex_letters = ordinary-set(keyword)
    symbols = ''.join(c for c in payload if c in hex_letters)
    print('Keyword, two alphabets, nibble count:', keyword, ''.join(sorted(ordinary-hex_letters)),
          ''.join(sorted(hex_letters)), len(symbols))
    print('Nibbles after literal header:', sum(c in hex_letters for c in payload[3:]))
    print('Nibbles per O-delimited run:', [sum(c in hex_letters for c in run)
                                           for run in payload.split('O')])
    fits = tests = 0
    for step in (1, -1):
        tokens = []
        state = None
        for letter in payload[::step]:
            if letter in ordinary-hex_letters:
                state = letter
            elif letter in hex_letters:
                tokens.append((state, letter))
        # Reverse token traversal independently of which side supplies the selector.
        for tokens_in_order in (tokens, tokens[::-1]):
            for target in (head, sentence):
                digits = target.encode().hex()
                for lo_first in (False, True):
                    required = ''.join(digits[i:i+2][::-1] for i in range(0, len(digits), 2)) if lo_first else digits
                    fits += selector_can_spell(tokens_in_order, required)
                    tests += 1
    assert selector_can_spell([('B','T'),('C','T'),('B','T')], '727')
    assert not selector_can_spell([('B','T'),('B','A')], '77')
    print('Seven-selector hexadecimal tables fitting DBBI or VIC:', fits, '/', tests)
    # Each byte needs at least one nibble that can be a printable ASCII high nibble,
    # even with the two nibbles exchanged independently in every byte.
    edges = {frozenset(pair) for pair in zip(symbols[::2], symbols[1::2], strict=True)}
    for size in range(1, len(hex_letters)+1):
        if any(all(edge.intersection(group) for edge in edges)
               for group in combinations(sorted(hex_letters), size)):
            print('Minimum alphabet size hitting every nibble pair:', size)
            break
    half = len(faed)//2
    first, second = faed[:half].upper(), faed[half:].upper()
    tail = second[4:]
    counts = []
    for step in range(1, len(tail)):
        shifted = second[:4]+tail[step:]+tail[:step]
        # A payload letter is the square lookup of the two ciphertext columns.
        p = [square[5*(square.index(x)%5)+square.index(y)%5] for x, y in zip(first, shifted)]
        counts.append((sum(c in hex_letters for c in p), sum(c not in 'IO' for c in p)))
    print('Rotations retaining 182, or both 182 and 256:', sum(n == 182 for n, _ in counts),
          counts.count((182, 256)), 'of', len(counts))


def prime_sum_controls():
    primes = [n for n in range(2, 90) if all(n % d for d in range(2, isqrt(n)+1))]
    prefix, words = 'gsmg.io/', ('the', 'seed', 'is', 'planted')
    prefix_sum = sum(p for p, c in zip(primes, prefix) if ord(c) % 2 == 0)
    for chunks in ((''.join(words),), words):
        i = len(prefix)
        contributions = []
        for word in chunks:
            yellow = sum(ord(c) % 2 == 0 for c in word)
            contributions.append([sum(s) for s in combinations(primes[i:i+len(word)], yellow)])
            i += len(word)
        totals = Counter(prefix_sum+sum(parts) for parts in product(*contributions))
        print('479 controls, blocks', chunks, ':', totals[479], '/', sum(totals.values()))


def main():
    soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
    head, faed, decoded = decode(soup)
    classes, payload = decoded[::2], decoded[1::2]
    gaps = payload.split('O')
    print('O-delimited lengths:', [len(g) for g in gaps])
    for g in sorted(gaps, key=len, reverse=True)[:2]:
        clean = g.replace('I', '')
        print('Start, raw length, I-stripped length, L count:', g[0], len(g), len(clean), clean.count('L'))
    assert gap_probability(4, 3, 3, 1) == 6/15
    print('Conditional probability of two gaps at least 53 and 50:',
          gap_probability(len(payload)-16, 17, 53, 50))
    ordinary = [i for i in range(1, len(decoded), 2) if decoded[i] not in 'IO']
    print('Ordinary payload symbols in full output and after header:',
          len(ordinary), sum(i >= 7 for i in ordinary))
    assert ''.join(decoded[i] for i in ordinary if i < 7) == 'TSE'

    data = ''.join(c for c, p in zip(classes, payload) if p not in 'IO')
    marks = ''.join(c for c, p in zip(classes, payload) if p == 'O')
    assert (len(data), len(marks)) == (256, 16)
    # Plant a 4-byte checksum using the natural coordinate order (D,B,C,E).
    digest = checksum(pack(data, 'DBCE', False))
    plant = ''.join('DBCE'[(b >> shift) & 3] for b in digest for shift in (6, 4, 2, 0))
    assert check_frames(data, plant)[0] > 0
    print('Separator checksum matches / checks:', check_frames(data, marks))
    text = 'incaseyoumanagetocrackthistheprivatekeysbelongtohalfandbetterhalfandtheyalsoneedfundstolive'
    keyword_partition(head, faed, decoded, text)
    width = len(head)
    assert len(text) == width
    assert table_errors('aaba', 'bcab', 'xyyx') == 0
    errors = [table_errors(head, faed[i:i+width], text) for i in range(len(faed)-width+1)]
    print('Best fixed-pair table errors at 479, best at any offset:', errors[479], min(errors))
    prime_sum_controls()


if __name__ == '__main__':
    main()
