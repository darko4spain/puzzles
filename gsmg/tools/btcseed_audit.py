#!/usr/bin/env python3
"""BTCSEED significance audit (prereg: analysis/prereg-btcseed-audit-2026-12-02.md).

Part 0: index reconciliation of the class constraint vs the literal BTCSEED prefix.
Families: A1 exhaustive 9! square orders; A2 MID multiset decoys; B 64-config search
on true+300 decoys; F2 unrelated authenticated material. No AES/passwords/keys, no
decoding of the 563-letter remainder.
"""
import base64, collections, itertools, json, os, random, sys
import numpy as np

random.seed(20261202); np.random.seed(20261202)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(BASE, p)).read()

MID = R('data/testnetbtc/reproduction/results/faed.txt').strip()
HEAD = R('data/testnetbtc/reproduction/results/dbbi.txt').strip()
PIN = R('data/testnetbtc/reproduction/results/bifid_full.txt').strip()
assert len(MID) == 570 and len(HEAD) == 91 and len(PIN) == 570
mid = np.frombuffer(MID.encode(), dtype=np.uint8) - 97          # 0..8
FILL = np.arange(75, 91, dtype=np.uint8)                        # K..Z (no J)

def first_occurrence(s):
    seen, out = set(), []
    for ch in s:
        if ch not in seen:
            seen.add(ch); out.append(ch)
    return out  # list of symbol codes 0..8 (or chars)

TRUE_ORDER = tuple(ord(c) - 97 for c in first_occurrence(HEAD))  # DBIFHCEGA

def decode_full(perm, codes):
    """Full-period Bifid decrypt; perm = tuple of 9 symbol codes in square order."""
    inv = np.empty(9, dtype=np.int64)
    for k, s in enumerate(perm): inv[s] = k
    idx = inv[codes]
    r, c = idx // 5, idx % 5
    D = np.empty(2 * len(codes), dtype=np.int64)
    D[0::2], D[1::2] = r, c
    n = len(codes)
    cell = D[:n] * 5 + D[n:]
    T = np.concatenate([65 + np.array(perm, dtype=np.uint8), FILL])
    return T[cell].tobytes().decode()

# ---------------- Part 0: reconciliation ----------------
out_true = decode_full(TRUE_ORDER, mid)
assert out_true == PIN, 'certified output mismatch!'
print('PART 0 — reconciliation (output matches pinned bifid_full.txt byte-for-byte)')
print('Indexing: plaintext[i] = square[ D[i] ][ D[570+i] ], D = r1,c1,r2,c2,...,r570,c570')
print('  => even i: D[i]=row(MID[i/2]), D[570+i]=row(MID[285+i/2])  (rows are 0/1 for a-i)')
print('  => odd  i: D[i]=col(MID[(i-1)/2]), D[570+i]=col(MID[285+(i-1)/2])')
inv = {s: k for k, s in enumerate(TRUE_ORDER)}
sq = ''.join(chr(65 + s) for s in TRUE_ORDER) + 'KLMNOPQRSTUVWXYZ'
for i in range(7):
    if i % 2 == 0:
        j1, j2 = i // 2, 285 + i // 2
        d1, d2 = inv[ord(MID[j1]) - 97] // 5, inv[ord(MID[j2]) - 97] // 5
        kind = f'rows of MID[{j1}]={MID[j1]!r}, MID[{j2}]={MID[j2]!r}'
    else:
        j1, j2 = (i - 1) // 2, 285 + (i - 1) // 2
        d1, d2 = inv[ord(MID[j1]) - 97] % 5, inv[ord(MID[j2]) - 97] % 5
        kind = f'cols of MID[{j1}]={MID[j1]!r}, MID[{j2}]={MID[j2]!r}'
    ch = sq[d1 * 5 + d2]
    con = 'constrained to {B,C,D,E}' if i % 2 == 0 else 'unconstrained (25 letters)'
    print(f'  out[{i}]={ch}  <- ({d1},{d2}) {kind}  [{con}]')
print('  BTCSEED evens B,C,E,D all in {B,C,D,E}: constraint applies to OUTPUT positions')
print('  (0-based), is on letters (via their coordinate pairs), forced by construction.\n')

# ---------------- lexicons ----------------
CRYPTO = ('BTC XBT BITCOIN SEED SEEDS KEY KEYS PRIVATE PRIVATEKEY PUBLIC WALLET SATOSHI '
          'NAKAMOTO HASH SHA COIN COINS CRYPTO BLOCK CHAIN BLOCKCHAIN ADDRESS WIF PASS '
          'PASSWORD PHRASE PASSPHRASE MNEMONIC PRIZE WIN WON YINYANG YIN YANG PRIME PRIMES '
          'MATRIX GSMG SALPHASEION CAUSALITY ARCHITECT NEO TRINITY MORPHEUS ZION ORACLE '
          'CIPHER CODE DOOR ENTER FLOWER PLANTED HALVING LEDGER SECRET PUZZLE SOLVE '
          'REWARD').split()
assert 'BTCSEED' not in CRYPTO
words = set()
for w in open('/usr/share/dict/words'):
    w = w.strip().upper()
    if 3 <= len(w) <= 12 and w.isalpha() and w.isascii():
        words.add(w)
LEX = words | set(CRYPTO)
CRY4 = sorted((t for t in CRYPTO if len(t) >= 4), key=len, reverse=True)
D7 = {w for w in words if len(w) >= 7}
print(f'lexicon: {len(words)} dict words + {len(CRYPTO)} crypto terms')

def s1(s24):
    reach = [True] + [False] * len(s24)
    best = 0
    for i in range(1, len(s24) + 1):
        for l in range(3, min(12, i) + 1):
            if reach[i - l] and s24[i - l:i] in LEX:
                reach[i] = True; best = i; break
    return best

def s2(s):
    for t in CRY4:
        if t in s: return len(t)
    return 0

def s3(s):
    best = 0
    for L in range(12, 6, -1):
        for i in range(len(s) - L + 1):
            if s[i:i + L] in D7: return L
    return 0

S1_true, S2_true = s1(out_true[:24]), s2(out_true)
print(f'TRUE output: S1={S1_true} (prefix {out_true[:S1_true]}), S2={S2_true}, S3={s3(out_true)}\n')

# ---------------- A1: exhaustive 9! square orders, fixed config ----------------
print('A1: exhaustive 362,880 square orders on true MID, full-period decrypt ...')
r_mid = np.empty_like(mid); c_mid = np.empty_like(mid)
hits7 = 0; dist = collections.Counter(); best_rows = []
sub_idx = set(random.sample(range(362880), 50000))
sub_S2 = collections.Counter(); sub_S3 = collections.Counter()
CRY4b = [t for t in CRY4]
cnt = 0
for perm in itertools.permutations(range(9)):
    out = decode_full(perm, mid)
    v = s1(out[:24])
    dist[v] += 1
    if v >= 7:
        hits7 += 1
        if len(best_rows) < 40:
            best_rows.append((v, ''.join(chr(65+s) for s in perm), out[:max(v,12)]))
    if cnt in sub_idx:
        sub_S2[s2(out)] += 1
        sub_S3[s3(out)] += 1
    cnt += 1
print(f'A1 S1 distribution: {dict(sorted(dist.items()))}')
print(f'A1 P(S1>=7) = {hits7}/362880 = {hits7/362880:.3e}')
print(f'A1 (50k subsample) S2 dist: {dict(sorted(sub_S2.items()))}')
print(f'A1 (50k subsample) S3 dist: {dict(sorted(sub_S3.items()))}')
print('A1 sample best prefixes:', best_rows[:15], '\n')

# ---------------- A2: 2000 MID multiset decoys, true square ----------------
print('A2: 2000 frequency-matched MID decoys, true square, fixed config ...')
distA2 = collections.Counter(); s2A2 = collections.Counter()
mid_list = list(mid)
for _ in range(2000):
    random.shuffle(mid_list)
    out = decode_full(TRUE_ORDER, np.array(mid_list, dtype=np.uint8))
    distA2[s1(out[:24])] += 1
    s2A2[s2(out)] += 1
print(f'A2 S1 dist: {dict(sorted(distA2.items()))}')
print(f'A2 S2 dist: {dict(sorted(s2A2.items()))}\n')

# ---------------- family B: 64-config search ----------------
def bifid(codes9, order, period, encrypt=False):
    """codes9: a-i codes array; returns 570-letter string."""
    invl = {s: k for k, s in enumerate(order)}
    sql = ''.join(chr(65 + s) for s in order) + 'KLMNOPQRSTUVWXYZ'
    out = []
    n = len(codes9)
    for b0 in range(0, n, period):
        blk = codes9[b0:b0 + period]
        rs = [invl[x] // 5 for x in blk]; cs = [invl[x] % 5 for x in blk]
        m = len(blk)
        if not encrypt:
            D = []
            for i in range(m): D += [rs[i], cs[i]]
            nr, nc = D[:m], D[m:]
        else:
            D = rs + cs
            nr, nc = D[0::2], D[1::2]
        out += [sql[nr[i] * 5 + nc[i]] for i in range(m)]
    return ''.join(out)

def fo_order(codes):
    return tuple(first_occurrence(list(codes)))

def freq_order(s):
    c = collections.Counter(s)
    return tuple(ord(ch) - 97 for ch in sorted(c, key=lambda k: (-c[k], k)))

SQ_RULES = {
    'head-fo': TRUE_ORDER,
    'head-fo-rev': TRUE_ORDER[::-1],
    'alpha': tuple(range(9)),
    'head-freq': freq_order(HEAD),
}
PERIODS = [2, 3, 5, 7, 13, 19, 91, 570]

def best_over_configs(codes_list, rules):
    b1 = b2 = 0; argmax = None
    for rn, order in rules.items():
        for p in PERIODS:
            for enc in (False, True):
                out = bifid(codes_list, order, p, enc)
                v1 = s1(out[:24]); v2 = s2(out)
                if v1 > b1: b1, argmax = v1, (rn, p, enc, out[:12])
                b2 = max(b2, v2)
    return b1, b2, argmax

print('B: 64-config search on true MID + 300 decoys ...')
true_b1, true_b2, true_arg = best_over_configs(list(mid), SQ_RULES)
print(f'B true MID: max S1 over 64 configs = {true_b1} at {true_arg}, max S2 = {true_b2}')
excB1 = excB2 = 0; distB = collections.Counter()
for d in range(300):
    random.shuffle(mid_list)
    v1, v2, _ = best_over_configs(mid_list, SQ_RULES)
    distB[v1] += 1
    if v1 >= true_b1: excB1 += 1
    if v2 >= true_b2: excB2 += 1
print(f'B decoy max-S1 dist: {dict(sorted(distB.items()))}')
print(f'B exceedance: maxS1 >= {true_b1}: {excB1}/300; maxS2 >= {true_b2}: {excB2}/300\n')

# ---------------- F2: unrelated authenticated material ----------------
print('F2: speech-570 and cosmic-570 under same procedures ...')
speech = [c for c in R('data/testnetbtc/reproduction/results/phase32_speech.txt').upper()
          if 'A' <= c <= 'Z'][:570]
sp = [(ord(c) - 65) % 9 for c in speech]
cos = base64.b64decode(''.join(R('work/cosmic-duality.txt').split()))[16:]
co = [b % 9 for b in cos[:570]]
for name, codes in [('speech570', sp), ('cosmic570', co)]:
    rules = dict(SQ_RULES)
    rules['own-fo'] = fo_order(codes)
    rules['own-freq'] = freq_order(''.join(chr(97 + x) for x in codes))
    v1, v2, arg = best_over_configs(codes, rules)
    pi_hits = collections.Counter()
    arr = np.array(codes, dtype=np.uint8)
    for _ in range(1000):
        perm = tuple(np.random.permutation(9))
        pi_hits[s1(decode_full(perm, arr)[:24])] += 1
    print(f'F2 {name}: max S1 over {len(rules)*16} configs = {v1} ({arg}), max S2 = {v2}; '
          f'1000 random-square S1 dist: {dict(sorted(pi_hits.items()))}')

print('\nDONE')
