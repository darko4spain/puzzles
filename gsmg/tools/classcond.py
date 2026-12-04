#!/usr/bin/env python3 -I
"""Class-conditional statistics of the Bifid payload: is BCDE an alphabet selector?
Usage: classcond.py <salphaseion-joined.txt>"""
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

def bifid_decrypt(ct, key):
    pos, at = keyed_square(key)
    n = len(ct)
    s = []
    for ch in ct:
        r, c = pos[ch]
        s.extend((r, c))
    return ''.join(at[(s[i], s[n+i])] for i in range(n))

pt = bifid_decrypt(mid, 'DBIFHCEG')
classes = pt[0::2]
payload = pt[1::2]

EN = dict(a=8.2,b=1.5,c=2.8,d=4.3,e=12.7,f=2.2,g=2.0,h=6.1,i=7.0,j=0.15,k=0.77,
          l=4.0,m=2.4,n=6.7,o=7.5,p=1.9,q=0.095,r=6.0,s=6.3,t=9.1,u=2.8,v=1.0,
          w=2.4,x=0.15,y=2.0,z=0.074)
EN_IC = sum((v/100)**2 for v in EN.values())

print(f'English IC = {EN_IC:.4f}')
for cl in 'BCDE':
    sub = [p for c, p in zip(classes, payload) if c == cl]
    n = len(sub)
    cnt = Counter(sub)
    ic = sum(v*(v-1) for v in cnt.values())/(n*(n-1))
    print(f'class {cl}: n={n} distinct={len(cnt)} IC={ic:.4f} top={cnt.most_common(6)}')

# full payload IC
cnt = Counter(payload)
n = len(payload)
print(f'payload all: n={n} IC={sum(v*(v-1) for v in cnt.values())/(n*(n-1)):.4f} top={cnt.most_common(8)}')
# class stream: bigram structure / runs
ccnt = Counter(classes)
print('class counts:', ccnt)
cb = Counter(classes[i:i+2] for i in range(len(classes)-1))
print('class bigrams top:', cb.most_common(8))
# positions of I/O in payload vs class there
print('classes at I/O payload positions:', ''.join(c for c, p in zip(classes, payload) if p in 'IO'))
