#!/usr/bin/env python3
"""L7 test: prime labels as SELECTORS into the BTCSEED payload structure
(pre-registered reading: speech's "reinserting the prime basics ... select
from" = grid primes select from payload/classes).
A. Index extraction: {primes24, colored11, yellow5, blue6} x {payload285,
   payload256, class285, class256} x base 0/1, strict.
B. DBBI-digit skip-walk (pos += digit, wrap) over the same four texts,
   digits forward/reversed -> 91-letter reads.
Outputs printed for the pre-registered criteria + written for oracle sweep.
Selftests: planted extraction and planted walk must be recovered.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segment_checks import decode

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIMES24 = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
COLORED  = [7,23,31,47,71,79,103,127,151,167,191]
YELLOW   = [71,79,151,167,191]
BLUE     = [7,23,31,47,103,127]
SETS = {'p24': PRIMES24, 'col11': COLORED, 'yel5': YELLOW, 'blu6': BLUE}


def extract(text, idxs, base):
    out = []
    for i in idxs:
        j = i - base
        if not (0 <= j < len(text)):
            return None
        out.append(text[j])
    return ''.join(out)


def walk(text, digits, start=0):
    out, p, L = [], start, len(text)
    for d in digits:
        p = (p + d) % L
        out.append(text[p])
    return ''.join(out)


def main():
    soup = open(f'{ROOT}/work/salphaseion-joined.txt').read().strip()
    head, faed, decoded = decode(soup)
    classes, payload = decoded[::2], decoded[1::2]
    data_cls = ''.join(c for c, p in zip(classes, payload) if p not in 'IO')
    data_pay = ''.join(p for p in payload if p not in 'IO')
    texts = {'pay285': payload, 'pay256': data_pay, 'cls285': classes, 'cls256': data_cls}
    dbbi = [int(c, 36) - 9 for c in head]

    # selftests
    assert extract('abcdef', [2, 4], 0) == 'ce' and extract('abcdef', [2, 4], 1) == 'bd'
    assert walk('abcdef', [1, 2, 3]) == 'bda' and walk('abcdef', [6]) == 'a'
    plant = walk('XYZQWERTYUIOPASDFGHJ', [3, 3, 3])
    assert plant == 'QRU', plant
    print('SELFTEST OK (extraction + walk verified on plants)')

    cands = {}
    def add(lbl, s):
        if s: cands[s] = lbl

    print('--- A. prime-set extractions')
    for tname, text in texts.items():
        for sname, idxs in SETS.items():
            for base in (0, 1):
                s = extract(text, idxs, base)
                if s is None:
                    continue
                print(f'{tname}:{sname}:b{base}: {s}')
                add(f'{tname}:{sname}:b{base}', s)
                add(f'{tname}:{sname}:b{base}:lc', s.lower())

    print('--- B. DBBI skip-walks (91 reads)')
    for tname, text in texts.items():
        for dname, dd in (('fwd', dbbi), ('rev', dbbi[::-1])):
            s = walk(text, dd)
            print(f'{tname}:walk-{dname}: {s}')
            add(f'{tname}:walk-{dname}', s)
            add(f'{tname}:walk-{dname}:lc', s.lower())
            # balanced-split check (yinyang signature): top-2 symbol counts
            from collections import Counter
            top = Counter(s).most_common(2)
            if len(top) == 2 and top[0][1] == top[1][1]:
                print(f'   NOTE balanced top-2: {top}')

    with open(f'{ROOT}/work/cands_primeselect.txt', 'w') as f:
        f.write('\n'.join(cands) + '\n')
    print(f'{len(cands)} candidate strings written')


if __name__ == '__main__':
    main()
