#!/usr/bin/env python3 -I
"""Complete the CipherTools menu battery: Hill 2x2 full brute + Amsco all key
permutations (len 2-7), plus prime-position extractions of the BTCSEED objects.
Usage: menu_complete.py <salphaseion-joined.txt> [--emit <candfile>]"""
import sys
from itertools import permutations

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1].upper()
rest = joined[i1+104:]
mid = rest[:rest.index('z')].upper()

def keyed_square(key):
    seen = []
    for c in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c.isalpha() and c != 'J' and c not in seen:
            seen.append(c)
    return seen

def bifid_decrypt(ct, key):
    sq = keyed_square(key)
    pos = {c: (i//5, i%5) for i, c in enumerate(sq)}
    n = len(ct)
    s = []
    for ch in ct:
        r, c = pos[ch]
        s.extend((r, c))
    rows, cols = s[:n], s[n:]
    return ''.join(sq[rows[i]*5+cols[i]] for i in range(n))

pt = bifid_decrypt(mid, 'DBIFHCEG')
payload = pt[1::2]
payload256 = payload.replace('I','').replace('O','')
classes = pt[0::2]

A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
COMMON = ['THE','AND','ING','ION','ENT','HER','FOR','THA','INT','ERE','TER','EST',
          'HIS','ATE','VER','ALL','ITH','OUL','YOU']
MILE = ['YINYANG','YINGYANG','PASSWORD','PRIVATE','MATRIX','BETTERHALF','THEKEY','BTCSEED']
def score(t):
    return sum(t.count(w)*len(w) for w in COMMON)/max(len(t),1)*100
def mile(t):
    return [w for w in MILE if w in t and len(w) >= 6]

# ---------- Hill 2x2 full brute ----------
def egcd(a,b):
    while b: a,b = b,a%b
    return a
print('Hill 2x2 brute on payload256 and dbbi91...')
best = []
for obj_lab, obj in (('O3', payload256), ('O5', head)):
    nums = [A.index(c) for c in obj[:len(obj)//2*2]]
    pairs = [(nums[i], nums[i+1]) for i in range(0, len(nums), 2)]
    found = 0
    for a in range(26):
        for b in range(26):
            for c in range(26):
                for d in range(26):
                    det = (a*d - b*c) % 26
                    if det % 2 == 0 or det % 13 == 0:
                        continue
                    # decrypt with INVERSE of [[a,b],[c,d]] == treat key AS the decrypt matrix
                    out = []
                    for x, y in pairs:
                        out.append(A[(a*x + b*y) % 26])
                        out.append(A[(c*x + d*y) % 26])
                    t = ''.join(out)
                    m = mile(t)
                    if m:
                        print(f'HILL MILESTONE {obj_lab} [[{a},{b}],[{c},{d}]]: {m} {t[:60]}')
                        found += 1
    print(f'{obj_lab}: hill done, {found} milestones')

# ---------- Amsco ----------
def amsco_decrypt(ct, key):
    ncols = len(key)
    n = len(ct)
    # build cell sizes: alternate 1,2 starting with 1 in col0 row0, snake by row
    sizes = {}
    r = 0
    filled = 0
    size_grid = []
    start = 1
    while filled < n:
        row = []
        s = start
        for c in range(ncols):
            row.append(s)
            s = 3 - s
        size_grid.append(row)
        filled += sum(row)
        start = 3 - start
    # trim last row
    total = sum(sum(r) for r in size_grid)
    over = total - n
    # remove from the end of reading order (row-major right to left)
    rr = len(size_grid)-1
    cc = ncols-1
    while over > 0:
        cell = size_grid[rr][cc]
        take = min(cell, over)
        size_grid[rr][cc] -= take
        over -= take
        cc -= 1
        if cc < 0:
            rr -= 1; cc = ncols-1
    # read columns in key order
    pos = 0
    cols = {}
    order = sorted(range(ncols), key=lambda i: key[i])
    for col in order:
        collen = sum(size_grid[r][col] for r in range(len(size_grid)))
        cols[col] = ct[pos:pos+collen]
        pos += collen
    # rebuild row-major
    idx = {c: 0 for c in range(ncols)}
    out = []
    for r in range(len(size_grid)):
        for c in range(ncols):
            s = size_grid[r][c]
            out.append(cols[c][idx[c]:idx[c]+s])
            idx[c] += s
    return ''.join(out)

print('Amsco perms len 2-7 on four objects...')
results = []
for obj_lab, obj in (('O1', pt), ('O3', payload256), ('O5', head), ('O2', payload)):
    for klen in range(2, 8):
        for perm in permutations(range(klen)):
            t = amsco_decrypt(obj, perm)
            m = mile(t)
            if m:
                print(f'AMSCO MILESTONE {obj_lab} {perm}: {m} {t[:60]}')
            results.append(score(t))
print(f'amsco decrypts: {len(results)}, max score {max(results):.1f}')

# ---------- prime-position extractions on BTCSEED objects ----------
def sieve(n):
    s = [False,False]+[True]*(n-1)
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=[False]*len(s[i*i::i])
    return s
emit = []
for obj_lab, obj in (('payload256', payload256), ('payload285', payload),
                     ('class285', classes), ('full570', pt), ('dbbi91', head)):
    isp = sieve(len(obj)+1)
    pr = ''.join(obj[i-1] for i in range(1, len(obj)+1) if isp[i])
    co = ''.join(obj[i-1] for i in range(1, len(obj)+1) if not isp[i])
    print(f'{obj_lab} primes({len(pr)}): {pr}')
    emit += [pr, co, pr.lower(), co.lower()]
    # zero-out = replace prime-position letters with nothing already covered (pr/co);
    # 'O' insertion variant: replace with O
    zo = ''.join('O' if isp[i] else obj[i-1] for i in range(1, len(obj)+1))
    emit.append(zo)

if '--emit' in sys.argv:
    out = sys.argv[sys.argv.index('--emit')+1]
    with open(out, 'w') as f:
        f.write('\n'.join(dict.fromkeys(emit)) + '\n')
    print(f'emitted {len(set(emit))} candidates')
