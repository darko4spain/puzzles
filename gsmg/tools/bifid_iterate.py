#!/usr/bin/env python3 -I
"""Iterate Bifid decrypt (square DBIFHCEG, period=len) on the 570 stream; score each
round for English. Also try iterating on payload/class substreams re-expanded.
Usage: bifid_iterate.py <salphaseion-joined.txt>"""
import sys
from collections import Counter

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
rest = joined[i1+104:]
mid = rest[:rest.index('z')].upper()

def keyed_square(key):
    seen = []
    for c in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c not in seen and c != 'J':
            seen.append(c)
    pos = {c: (i//5+1, i%5+1) for i, c in enumerate(seen)}
    at = {v: k for k, v in pos.items()}
    return pos, at

POS, AT = keyed_square('DBIFHCEG')

def bifid_decrypt(ct):
    n = len(ct)
    s = []
    for ch in ct:
        r, c = POS[ch]
        s.extend((r, c))
    return ''.join(AT[(s[i], s[n+i])] for i in range(n))

def bifid_encrypt(ptx):
    n = len(ptx)
    rows, cols = [], []
    for ch in ptx:
        r, c = POS[ch]
        rows.append(r); cols.append(c)
    s = rows + cols
    return ''.join(AT[(s[2*i], s[2*i+1])] for i in range(n))

WORDS = ['THE','AND','YOU','THIS','THAT','PASSWORD','KEY','SEED','PRIVATE','HALF',
         'BTC','FIRST','LAST','DOOR','PRIME','MATRIX','ENTER','WORD','HINT','HASH']
def score(t):
    s = sum(len(w) for w in WORDS if w in t)
    cnt = Counter(t)
    ic = sum(v*(v-1) for v in cnt.values())/(len(t)*(len(t)-1))
    return s, ic

seen_texts = {}
cur = mid
for it in range(1, 101):
    cur = bifid_decrypt(cur)
    s, ic = score(cur)
    flag = ''
    if cur in seen_texts:
        print(f'cycle: iteration {it} repeats iteration {seen_texts[cur]}')
        break
    seen_texts[cur] = it
    if s >= 8 or it <= 20 or it in (16,):
        print(f'dec^{it}: score={s} IC={ic:.4f} {cur[:70]}')

# also encrypt direction
cur = mid
for it in range(1, 33):
    cur = bifid_encrypt(cur)
    s, ic = score(cur)
    if s >= 8 or it <= 3 or it == 16:
        print(f'enc^{it}: score={s} IC={ic:.4f} {cur[:70]}')
