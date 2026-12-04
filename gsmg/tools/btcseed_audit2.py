#!/usr/bin/env python3
"""Registered supplementary quantity (prereg 'Reported quantities' #1):
rank of BTC+SEED-equivalent crypto-compound prefixes. Crypto-only DP segmentation
of the output prefix (tokens from LEX-CRYPTO only, len>=3); statistic = prefix
length fully segmentable; observed = 7 (BTC+SEED)."""
import base64, collections, itertools, os, random
import numpy as np
random.seed(20261202); np.random.seed(20261202)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(BASE, p)).read()
MID = R('data/testnetbtc/reproduction/results/faed.txt').strip()
HEAD = R('data/testnetbtc/reproduction/results/dbbi.txt').strip()
mid = np.frombuffer(MID.encode(), dtype=np.uint8) - 97
FILL = np.arange(75, 91, dtype=np.uint8)
def first_occurrence(s):
    seen, out = set(), []
    for ch in s:
        if ch not in seen: seen.add(ch); out.append(ch)
    return out
TRUE_ORDER = tuple(ord(c)-97 for c in first_occurrence(HEAD))
def decode_full(perm, codes):
    inv = np.empty(9, dtype=np.int64)
    for k, s in enumerate(perm): inv[s] = k
    idx = inv[codes]; r, c = idx//5, idx%5
    D = np.empty(2*len(codes), dtype=np.int64); D[0::2], D[1::2] = r, c
    n = len(codes); cell = D[:n]*5 + D[n:]
    T = np.concatenate([65+np.array(perm, dtype=np.uint8), FILL])
    return T[cell].tobytes().decode()
CRYPTO = set(('BTC XBT BITCOIN SEED SEEDS KEY KEYS PRIVATE PRIVATEKEY PUBLIC WALLET SATOSHI '
 'NAKAMOTO HASH SHA COIN COINS CRYPTO BLOCK CHAIN BLOCKCHAIN ADDRESS WIF PASS '
 'PASSWORD PHRASE PASSPHRASE MNEMONIC PRIZE WIN WON YINYANG YIN YANG PRIME PRIMES '
 'MATRIX GSMG SALPHASEION CAUSALITY ARCHITECT NEO TRINITY MORPHEUS ZION ORACLE '
 'CIPHER CODE DOOR ENTER FLOWER PLANTED HALVING LEDGER SECRET PUZZLE SOLVE REWARD').split())
MAXT = max(len(t) for t in CRYPTO)
def c1(s24):
    reach = [True]+[False]*len(s24); best = 0
    for i in range(1, len(s24)+1):
        for l in range(3, min(MAXT, i)+1):
            if reach[i-l] and s24[i-l:i] in CRYPTO:
                reach[i] = True; best = i; break
    return best
out_true = decode_full(TRUE_ORDER, mid)
print('true crypto-only prefix:', c1(out_true[:24]), repr(out_true[:7]))
# A1 exhaustive
hits = collections.Counter(); examples = []
for perm in itertools.permutations(range(9)):
    v = c1(decode_full(perm, mid)[:24])
    hits[v] += 1
    if v >= 7 and len(examples) < 30:
        examples.append((''.join(chr(65+s) for s in perm), decode_full(perm, mid)[:12], v))
n = sum(hits.values())
ge7 = sum(v for k, v in hits.items() if k >= 7)
ge6 = sum(v for k, v in hits.items() if k >= 6)
print(f'A1 crypto-prefix dist: {dict(sorted(hits.items()))}')
print(f'A1 P(>=7) = {ge7}/{n} = {ge7/n:.3e};  P(>=6) = {ge6}/{n} = {ge6/n:.3e}')
print('A1 examples >=7:', examples)
# A2
mid_list = list(mid); h2 = collections.Counter()
for _ in range(2000):
    random.shuffle(mid_list)
    h2[c1(decode_full(TRUE_ORDER, np.array(mid_list, dtype=np.uint8))[:24])] += 1
print('A2 crypto-prefix dist:', dict(sorted(h2.items())))
# B config search (crypto-only max over 64 configs)
def bifid(codes9, order, period, encrypt=False):
    invl = {s: k for k, s in enumerate(order)}
    sql = ''.join(chr(65+s) for s in order) + 'KLMNOPQRSTUVWXYZ'
    out = []
    for b0 in range(0, len(codes9), period):
        blk = codes9[b0:b0+period]; m = len(blk)
        rs = [invl[x]//5 for x in blk]; cs = [invl[x]%5 for x in blk]
        if not encrypt:
            D = []
            for i in range(m): D += [rs[i], cs[i]]
            nr, nc = D[:m], D[m:]
        else:
            D = rs+cs; nr, nc = D[0::2], D[1::2]
        out += [sql[nr[i]*5+nc[i]] for i in range(m)]
    return ''.join(out)
def freq_order(s):
    c = collections.Counter(s)
    return tuple(ord(ch)-97 for ch in sorted(c, key=lambda k: (-c[k], k)))
SQ = {'head-fo': TRUE_ORDER, 'head-fo-rev': TRUE_ORDER[::-1],
      'alpha': tuple(range(9)), 'head-freq': freq_order(HEAD)}
PERIODS = [2,3,5,7,13,19,91,570]
def bestc(codes_list, rules):
    b = 0; arg = None
    for rn, o in rules.items():
        for p in PERIODS:
            for e in (False, True):
                v = c1(bifid(codes_list, o, p, e)[:24])
                if v > b: b, arg = v, (rn, p, e)
    return b, arg
tb, targ = bestc(list(mid), SQ)
print('B true max crypto-prefix over 64 configs:', tb, targ)
exc = 0; db = collections.Counter()
for _ in range(300):
    random.shuffle(mid_list)
    v, _ = bestc(mid_list, SQ)
    db[v] += 1
    if v >= tb: exc += 1
print('B decoy dist:', dict(sorted(db.items())), f'exceedance >= {tb}: {exc}/300')
