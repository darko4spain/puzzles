#!/usr/bin/env python3 -I
"""Bifid key battery on HEAD(91): decrypt under many thematic keys, score English
and BTCSEED-like structure. Also periods other than full length.
Usage: head_bifid_battery.py <salphaseion-joined.txt>"""
import sys
from collections import Counter

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1].upper()

KEYS = ['DBIFHCEG', '', 'THEMATRIXHASYOU', 'MATRIXSUMLIST', 'FUBCDORALETHINGKYMVPS',
        'CAUSALITY', 'SALPHASEION', 'COSMICDUALITY', 'YINYANG', 'LASTWORDS',
        'LASTWORDSBEFOREARCHICHOICE', 'THISPASSWORD', 'ENTER', 'HASHTHETEXT',
        'BTCSEED', 'PRIME', 'PRIMES', 'GSMG', 'GSMGIO', 'THESEEDISPLANTED',
        'THEFLOWERBLOSSOMS', 'SAFENET', 'LUNA', 'HSM', 'JACQUEFRESCO',
        'HEISENBERG', 'ARCHITECT', 'NEO', 'MORPHEUS', 'MEROVINGIAN', 'KEYMAKER',
        'ORACLE', 'TRINITY', 'ZION', 'WHITERABBIT', 'FOLLOWTHEWHITERABBIT',
        'THEPROBLEMISCHOICE', 'CHOICE', 'DOOR', 'ANOTHERDOOR', 'SHABEF',
        'YELLOWBLUE', 'YELLOW', 'BLUE', 'HALF', 'BETTERHALF', 'HALFANDBETTERHALF']

WORDS = ['THE','AND','YOU','THIS','THAT','PASSWORD','KEY','SEED','PRIVATE','HALF',
         'BTC','FIRST','LAST','DOOR','PRIME','MATRIX','ENTER','WORD','HINT','HASH',
         'SUM','LIST','YIN','YANG']

def keyed_square(key):
    seen = []
    for c in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c not in seen and c != 'J' and c.isalpha():
            seen.append(c)
    pos = {c: (i//5+1, i%5+1) for i, c in enumerate(seen)}
    at = {v: k for k, v in pos.items()}
    return pos, at

def bifid_decrypt(ct, key, period=None):
    pos, at = keyed_square(key)
    n = len(ct)
    period = period or n
    out = []
    for start in range(0, n, period):
        blk = ct[start:start+period]
        m = len(blk)
        s = []
        for ch in blk:
            r, c = pos[ch]
            s.extend((r, c))
        rows, cols = s[:m], s[m:]
        out.append(''.join(at[(rows[i], cols[i])] for i in range(m)))
    return ''.join(out)

def score(t):
    return sum(len(w) for w in WORDS if w in t)

results = []
for key in KEYS:
    for period in (None, 7, 13, 91):
        try:
            out = bifid_decrypt(head, key, period)
        except KeyError:
            continue
        s = score(out)
        # also check structure: clean parity split like the 570 one
        odd = set(out[0::2]); even = set(out[1::2])
        struct = min(len(odd), len(even))
        results.append((s, -struct, f'key={key or "(plain)"} p={period or 91}', out))

results.sort(key=lambda x: (-x[0], x[1]))
for s, negstruct, lab, out in results[:15]:
    print(f'score={s} minAlpha={-negstruct} {lab}: {out[:70]}')
