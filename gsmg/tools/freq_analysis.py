#!/usr/bin/env python3 -I
"""Frequency fingerprint of HEAD/MID vs digital-root-of-English prediction.
Usage: freq_analysis.py <salphaseion-joined.txt>"""
import sys
from collections import Counter

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1]
rest = joined[i1+104:]
mid = rest[:rest.index('z')]

# English letter frequencies (%)
EN = dict(a=8.2,b=1.5,c=2.8,d=4.3,e=12.7,f=2.2,g=2.0,h=6.1,i=7.0,j=0.15,k=0.77,
          l=4.0,m=2.4,n=6.7,o=7.5,p=1.9,q=0.095,r=6.0,s=6.3,t=9.1,u=2.8,v=1.0,
          w=2.4,x=0.15,y=2.0,z=0.074)

def droot(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

# predicted class freq under digital-root encoding (a=1..z=26 -> droot)
pred = Counter()
for i, c in enumerate('abcdefghijklmnopqrstuvwxyz'):
    pred[droot(i+1)] += EN[c]
tot = sum(pred.values())
pred = {k: v/tot*100 for k, v in pred.items()}

# predicted under mod-9 (a=0..z=25 -> %9 +1)
pred9 = Counter()
for i, c in enumerate('abcdefghijklmnopqrstuvwxyz'):
    pred9[(i % 9) + 1] += EN[c]
t9 = sum(pred9.values())
pred9 = {k: v/t9*100 for k, v in pred9.items()}

# predicted under T9 keypad (a-c=2 ... w-z=9), digit 1 unused
t9map = {}
for digit, letters in {2:'abc',3:'def',4:'ghi',5:'jkl',6:'mno',7:'pqrs',8:'tuv',9:'wxyz'}.items():
    for c in letters:
        t9map[c] = digit
predt9 = Counter()
for c, f in EN.items():
    predt9[t9map[c]] += f
tt = sum(predt9.values())
predt9 = {k: v/tt*100 for k, v in predt9.items()}

for name, seg in (('HEAD', head), ('MID', mid), ('HEAD+MID', head+mid)):
    cnt = Counter(ord(c)-96 for c in seg)
    n = len(seg)
    obs = {k: cnt.get(k, 0)/n*100 for k in range(1, 10)}
    print(f'--- {name} (n={n})')
    print('digit:   ' + ' '.join(f'{k:>6}' for k in range(1, 10)))
    print('obs %:   ' + ' '.join(f'{obs[k]:6.1f}' for k in range(1, 10)))
    print('droot%:  ' + ' '.join(f'{pred.get(k,0):6.1f}' for k in range(1, 10)))
    print('mod9 %:  ' + ' '.join(f'{pred9.get(k,0):6.1f}' for k in range(1, 10)))
    print('T9  %:   ' + ' '.join(f'{predt9.get(k,0):6.1f}' for k in range(1, 10)))
    # chi^2-ish distance to each model and to uniform
    for label, model in (('droot', pred), ('mod9', pred9), ('T9', predt9),
                         ('uniform', {k: 100/9 for k in range(1, 10)})):
        d = sum((obs[k]-model.get(k, 0))**2/max(model.get(k, 0.5), 0.5) for k in range(1, 10))
        print(f'  dist to {label}: {d:.1f}')
