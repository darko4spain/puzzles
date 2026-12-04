#!/usr/bin/env python3 -I
"""Bounded transform battery on HEAD(91)/MID(570) digit streams.

Axes:
  pre : identity | yinyang(10-x) | reverse | yinyang+reverse
  key : none | mod-9 subtract/add of thematic running keys
  read: int->hex->ascii | int(base9 via -1)->hex->ascii | pairs->ascii |
        digits->a1z26(1..9 direct) | VIC(FUBCD,1,4)
Score: fraction of common-English bigrams + presence of top words.
Only print outputs above score threshold.

Usage: transform_battery.py <salphaseion-joined.txt>
"""
import sys
from itertools import cycle

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1]
rest = joined[i1+104:]
mid = rest[:rest.index('z')]

HEAD = [ord(c)-96 for c in head]
MID = [ord(c)-96 for c in mid]

def droots(s):
    out = []
    for ch in s.lower():
        if ch.isalpha():
            n = ord(ch)-96
            while n > 9: n = sum(int(d) for d in str(n))
            out.append(n)
    return out

MATRIX_ROWSUMS = [6,10,8,7,6,6,5,4,9,9,7,8,7,9]
MATRIX_COLSUMS = [8,10,8,10,8,7,3,6,7,5,9,6,6,8]
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101]

KEYS = {
    'none': None,
    'rowsums': MATRIX_ROWSUMS, 'colsums': MATRIX_COLSUMS,
    'rowsums_mod9': [x % 9 or 9 for x in MATRIX_ROWSUMS],
    'primes': PRIMES, 'primes_mod9': [p % 9 for p in PRIMES],
    'primes_droot': [p % 9 or 9 for p in PRIMES],
    'matrixsumlist': droots('matrixsumlist'),
    'thematrixhasyou': droots('thematrixhasyou'),
    'lastwords': droots('lastwordsbeforearchichoice'),
    'thispassword': droots('thispassword'),
    'causality': droots('causality'),
    'yinyang_word': droots('yinyang'),
    'yellowblue': [9, 15 % 9], 'nine15': [9, 1, 5],
    'salphaseion': droots('salphaseion'),
    'cosmicduality': droots('cosmicduality'),
    'hashthetext': droots('hashthetext'),
}

BIG = set('th he in er an re nd on en at ou ed ha to or it is hi es ng st ar te of ti se le sa si al me de so ur ic be ca ro el la ll do ma ne we'.split())
WORDS = ['the','and','you','password','key','this','that','your','word','matrix','prime','door','last','first','private','half']

def score_text(t):
    t = t.lower()
    if len(t) < 4: return 0
    big = sum(1 for i in range(len(t)-1) if t[i:i+2] in BIG) / (len(t)-1)
    wd = sum(0.1 for w in WORDS if w in t)
    return big + wd

def printable(b):
    return b and all(32 <= c < 127 or c in (9,10,13) for c in b)

def int_to_bytes(n):
    h = format(n, 'x')
    if len(h) % 2: h = '0'+h
    try: return bytes.fromhex(h)
    except Exception: return None

VIC_ALPHA = 'FUBCDORA.LETHINGKYMVPS.JQZXW'
def vic_decode(dstr, d1='1', d2='4'):
    row0 = [c for c in '0123456789' if c not in (d1, d2)]
    table = {}; k = 0
    for dig in row0: table[dig] = VIC_ALPHA[k]; k += 1
    for prefix in (d1, d2):
        for dig in '0123456789':
            if k < len(VIC_ALPHA): table[prefix+dig] = VIC_ALPHA[k]; k += 1
    out = []; i = 0
    while i < len(dstr):
        if dstr[i] in (d1, d2) and i+1 < len(dstr):
            out.append(table.get(dstr[i:i+2], '?')); i += 2
        else:
            out.append(table.get(dstr[i], '?')); i += 1
    return ''.join(out)

def readings(digs):
    """yield (label, text) candidate readings of a 1-9(0 allowed) digit list"""
    dstr = ''.join(str(d) for d in digs)
    # a1z26 direct (1-9 -> a-i)
    yield 'a1z26', ''.join(chr(96+d) if 1 <= d <= 26 else '?' for d in digs)
    # int -> hex -> ascii
    b = int_to_bytes(int(dstr)) if dstr and not dstr.startswith('0') else None
    if printable(b):
        yield 'int16', b.decode('ascii', 'replace')
    # base9 (digits-1) -> int -> hex -> ascii
    if all(1 <= d <= 9 for d in digs):
        n = 0
        for d in digs: n = n*9 + (d-1)
        b = int_to_bytes(n)
        if printable(b):
            yield 'base9m1', b.decode('ascii', 'replace')
        n = 0
        for d in digs: n = n*9 + (d % 9)
        b = int_to_bytes(n)
        if printable(b):
            yield 'base9mod', b.decode('ascii', 'replace')
    # digit pairs -> ascii
    for off in (0, 1):
        s = dstr[off:]
        s = s[:len(s)//2*2]
        vals = [int(s[i:i+2]) for i in range(0, len(s), 2)]
        if vals and all(32 <= v < 127 for v in vals):
            yield f'pairs{off}', ''.join(chr(v) for v in vals)
    # VIC with author's checkerboard
    for d1, d2 in (('1','4'), ('2','6')):
        t = vic_decode(dstr, d1, d2)
        if '?' not in t:
            yield f'vic{d1}{d2}', t

def pre_variants(digs):
    yield 'id', digs
    yield 'yy', [10-d for d in digs]
    yield 'rev', digs[::-1]
    yield 'yyrev', [10-d for d in digs[::-1]]

results = []
for name, base in (('HEAD', HEAD), ('MID', MID)):
    for plab, pdigs in pre_variants(base):
        for klab, key in KEYS.items():
            if key is None:
                digs = pdigs
            else:
                digs = [((d - k - 1) % 9) + 1 for d, k in zip(pdigs, cycle(key))]
            for rlab, text in readings(digs):
                sc = score_text(text)
                results.append((sc, f'{name} {plab} key={klab} {rlab}', text))
            if key is not None:  # also additive
                digs = [((d + k - 1) % 9) + 1 for d, k in zip(pdigs, cycle(key))]
                for rlab, text in readings(digs):
                    sc = score_text(text)
                    results.append((sc, f'{name} {plab} key=+{klab} {rlab}', text))

results.sort(reverse=True)
for sc, lab, text in results[:25]:
    print(f'{sc:.3f} {lab}: {text[:90]!r}')
print(f'total variants scored: {len(results)}')
