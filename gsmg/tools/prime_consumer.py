#!/usr/bin/env python3
"""Consumer battery for the 24-prime colored-square labeling (continues the
479 lead, tested.md 2026-11-30). Hypothesis: the prime labels are INDEX/
SELECTOR material, not passwords. Tests, bounded:
  A. Character extraction at prime index sets from every established text
     object (speech, DBBI, FAED, joined stream, lyrics-free URL phrase),
     0- and 1-based, strict and mod-length; a-i extracts also rendered via
     the decimal rule to bytes/ASCII.
  B. Prime-position keep/delete filters of DBBI(91) and FAED(570).
All resulting strings go to work/cands_primeconsumer.txt for the certified
oracle sweep; strings are also printed for direct reading.
Selftest: planted extraction must be recovered exactly.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

PRIMES24 = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
COLORED  = [7,23,31,47,71,79,103,127,151,167,191]   # prime spiral positions
YELLOW   = [71,79,151,167,191]
BLUE     = [7,23,31,47,103,127]
SETS = {'p24': PRIMES24, 'colored11': COLORED, 'yellow5': YELLOW, 'blue6': BLUE}

def is_prime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True

def decimal_rule(letters):
    """a-i -> digits, concatenated, big-endian int -> bytes; return ASCII if printable."""
    if not letters or any(c not in 'abcdefghi' for c in letters): return None
    v = int(''.join(str(ord(c) - 96) for c in letters))
    b = v.to_bytes((v.bit_length() + 7) // 8, 'big')
    try:
        t = b.decode('ascii')
        return t if all(32 <= ord(c) < 127 for c in t) else None
    except Exception:
        return None

def extract(text, idxs, base, mod):
    out = []
    L = len(text)
    for i in idxs:
        j = i - base if not mod else (i - base) % L
        if 0 <= j < L: out.append(text[j])
        elif not mod: return None
    return ''.join(out)

def main():
    speech = open(f'{ROOT}/data/testnetbtc/reproduction/results/phase32_speech.txt').read().strip()
    joined = open(f'{ROOT}/work/salphaseion-joined.txt').read().strip()
    dbbi = joined[:91]
    faed = joined[195:195+570]
    assert dbbi.startswith('dbbi') and faed.startswith('faed')
    assert set(faed) <= set('abcdefghi'), 'FAED field boundary wrong'
    texts = {'speech': speech, 'dbbi': dbbi, 'faed': faed, 'joined': joined,
             'seedphrase': 'theseedisplanted'}

    # --- selftest: plant ---
    plant_text = ''.join(chr(97 + (i * 7) % 26) for i in range(200))
    want = ''.join(plant_text[i] for i in PRIMES24)
    got = extract(plant_text, PRIMES24, 0, False)
    assert got == want, 'extractor broken'
    # mod + 1-based behave as specified
    assert extract('abc', [5], 0, True) == 'c' and extract('abc', [3], 1, False) == 'c'
    print('SELFTEST OK (extraction plant recovered)')

    cands = {}
    def add(label, s):
        if s and 2 <= len(s) <= 128:
            cands.setdefault(s, label)

    # A. extractions
    for tname, text in texts.items():
        for sname, idxs in SETS.items():
            for base in (0, 1):
                for mod in (False, True):
                    s = extract(text, idxs, base, mod)
                    if s is None: continue
                    lbl = f'{tname}:{sname}:b{base}:{"mod" if mod else "strict"}'
                    add(lbl, s)
                    d = decimal_rule(s)
                    if d: add(lbl + ':decim', d)

    # B. prime-position keep/delete on dbbi & faed
    for tname in ('dbbi', 'faed'):
        text = texts[tname]
        for base in (0, 1):
            keep = ''.join(c for i, c in enumerate(text) if is_prime(i + base))
            drop = ''.join(c for i, c in enumerate(text) if not is_prime(i + base))
            for lbl, s in ((f'{tname}:keepprime:b{base}', keep),
                           (f'{tname}:dropprime:b{base}', drop)):
                add(lbl, s)
                d = decimal_rule(s[:40])   # decimal rule on prefix to bound int size
                if d: add(lbl + ':decim', d)

    print(f'{len(cands)} candidate strings:')
    for s, lbl in sorted(cands.items(), key=lambda kv: kv[1]):
        shown = s if len(s) <= 64 else s[:61] + '...'
        print(f'  [{lbl}] {shown}')
    with open(f'{ROOT}/work/cands_primeconsumer.txt', 'w') as f:
        f.write('\n'.join(cands) + '\n')
    print('written to work/cands_primeconsumer.txt')

if __name__ == '__main__':
    main()
