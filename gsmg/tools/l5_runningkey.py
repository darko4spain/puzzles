#!/usr/bin/env python3 -I
"""L5: class stream (285 x {B,C,D,E}) as key schedule over payload (285 letters).

Constructions:
 A. shift-by-class-value: all 24 assignments of {0,1,2,3} to (B,C,D,E), +offset 0/1,
    mod 26, both directions (pt=ct-k and pt=k-ct) -> 192 texts.
 B. per-class independent Caesar chosen by chi-squared vs English unigrams
    (quagmire-I optimum), both directions -> 2 texts.
 C. random-restart hill-climb over 4 independent shifts (0..25) maximizing
    common-word score, both directions -> 2 texts.
All repeated on a SHUFFLED payload as control. Milestone scan + score vs control.
Usage: l5_runningkey.py <salphaseion-joined.txt>
"""
import sys, random
from itertools import permutations

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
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
    n = len(ct); s = []
    for ch in ct:
        r, c = pos[ch]; s.extend((r, c))
    rows, cols = s[:n], s[n:]
    return ''.join(sq[rows[i]*5+cols[i]] for i in range(n))

pt = bifid_decrypt(mid, 'DBIFHCEG')
assert pt.startswith('BTCSEED')
payload = pt[1::2]
classes = pt[0::2]
body_pay = payload  # includes header columns; also try body-only (after BTCSEED = 7 chars -> first 3/4 pairs)
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

COMMON = ['THE','AND','ING','ION','ENT','HER','FOR','THA','INT','ERE','TER','EST',
          'HIS','ATE','VER','ALL','ITH','YOU','OUR','HAS']
MILE = ['YINYANG','YINGYANG','PASSWORD','PRIVATE','MATRIX','BETTERHALF','THEKEY',
        'BTCSEED','WARNING','FLOWER','JUDGEMENT','PRIME']
def score(t):
    return sum(t.count(w)*len(w) for w in COMMON)/max(len(t),1)*100
def miles(t):
    return [w for w in MILE if w in t]

# English unigram freqs (coarse)
EN = {'E':12.7,'T':9.1,'A':8.2,'O':7.5,'I':7.0,'N':6.7,'S':6.3,'H':6.1,'R':6.0,
      'D':4.3,'L':4.0,'C':2.8,'U':2.8,'M':2.4,'W':2.4,'F':2.2,'G':2.0,'Y':2.0,
      'P':1.9,'B':1.5,'V':1.0,'K':0.8,'J':0.15,'X':0.15,'Q':0.1,'Z':0.07}

def chi2(t):
    n = len(t)
    s = 0.0
    for c in A:
        exp = EN[c]/100*n
        obs = t.count(c)
        s += (obs-exp)**2/max(exp, 1e-9)
    return s

def run_battery(pay, cls, tag):
    results = []
    nums = [A.index(c) for c in pay]
    # A. shift-by-class-value
    for perm in permutations(range(4)):
        val = dict(zip('BCDE', perm))
        for off in (0, 1):
            ks = [val[c]+off for c in cls]
            for d, lab in ((1,'sub'),( -1,'beau')):
                if d == 1:
                    t = ''.join(A[(x-k) % 26] for x, k in zip(nums, ks))
                else:
                    t = ''.join(A[(k-x) % 26] for x, k in zip(nums, ks))
                results.append((score(t), miles(t), f'{tag} A perm{perm}+{off} {lab}', t[:60]))
    # B. per-class chi2-optimal Caesar
    idx_by = {c: [i for i, cc in enumerate(cls) if cc == c] for c in 'BCDE'}
    for d, lab in ((1,'sub'), (-1,'beau')):
        out = list(pay)
        shifts = {}
        for c in 'BCDE':
            seg = [nums[i] for i in idx_by[c]]
            best = min(range(26), key=lambda k: chi2(''.join(
                A[(x-k) % 26 if d == 1 else (k-x) % 26] for x in seg)))
            shifts[c] = best
            for i in idx_by[c]:
                x = nums[i]
                out[i] = A[(x-best) % 26 if d == 1 else (best-x) % 26]
        t = ''.join(out)
        results.append((score(t), miles(t), f'{tag} B chi2 {lab} {shifts}', t[:60]))
    # C. hill-climb 4 shifts, common-word objective
    rng = random.Random(7)
    for d, lab in ((1,'sub'), (-1,'beau')):
        best_t, best_s, best_k = '', -1, None
        for restart in range(60):
            k = {c: rng.randrange(26) for c in 'BCDE'}
            improved = True
            while improved:
                improved = False
                for c in 'BCDE':
                    cur = k[c]
                    for cand in range(26):
                        k[c] = cand
                        t = ''.join(A[(x-k[cc]) % 26 if d == 1 else (k[cc]-x) % 26]
                                    for x, cc in zip(nums, cls))
                        s = score(t)
                        if s > best_s:
                            best_s, best_t, best_k = s, t, dict(k)
                            if cand != cur:
                                improved = True
                    k[c] = best_k[c] if best_k else cur
        results.append((best_s, miles(best_t), f'{tag} C hill {lab} {best_k}', best_t[:60]))
    return results

real = run_battery(payload, classes, 'REAL')
# control: shuffle payload, keep classes
rng = random.Random(42)
shuf = list(payload); rng.shuffle(shuf)
ctrl = run_battery(''.join(shuf), classes, 'CTRL')

ctrl_best = max(s for s, m, l, t in ctrl)
print(f'CONTROL best score: {ctrl_best:.1f}')
real.sort(key=lambda r: -r[0])
hits = 0
for s, m, lab, snip in real[:12]:
    flag = ' ***MILESTONE ' + str(m) if m else ''
    sig = ' >CTRL' if s > ctrl_best * 1.25 else ''
    print(f'{s:5.1f}{sig}{flag} {lab}: {snip}')
    if m or s > ctrl_best*1.25: hits += 1
print(f'{len(real)} real texts; {hits} above control/milestone')
