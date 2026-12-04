#!/usr/bin/env python3
"""ROUND-44 — representation & invariance audit.

Independent re-derivation: fresh reference Bifid decoder written from the walkthrough
prose (10_frontier §3), not from ROUND-42/43 code. Prereg:
analysis/notes-invariance-round44-2026-12-02.md. No passwords/keys/decryptions.
"""
import collections, hashlib, itertools, math, os, random
random.seed(20261203)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(BASE, p)).read()

HEAD = R('data/testnetbtc/reproduction/results/dbbi.txt').strip()
MID = R('data/testnetbtc/reproduction/results/faed.txt').strip()
PIN = R('data/testnetbtc/reproduction/results/bifid_full.txt').strip()
assert hashlib.sha256(HEAD.encode()).hexdigest().startswith('71fe4625')
assert hashlib.sha256(MID.encode()).hexdigest().startswith('066191b4')
assert hashlib.sha256(PIN.encode()).hexdigest().startswith('0c5d984f')

# ---------- fresh reference decoder (literal walkthrough transcription) ----------
def ref_decode(sq25, text_ai):
    """Bifid decrypt, one block. sq25: 25-letter square string (no J).
    Walkthrough: write the 570 (row,col) pairs as one digit stream
    r1 c1 r2 c2 ...; first half = plaintext rows, second half = cols."""
    coord = {ch: (i // 5, i % 5) for i, ch in enumerate(sq25)}
    digits = []
    for ch in text_ai.upper():
        r, c = coord[ch]; digits.append(r); digits.append(c)
    n = len(text_ai)
    rows, cols = digits[:n], digits[n:]
    return ''.join(sq25[rows[i] * 5 + cols[i]] for i in range(n))

def square_from_order(order9):
    rest = [ch for ch in 'ABCDEFGHIKLMNOPQRSTUVWXYZ' if ch not in order9]
    return order9 + ''.join(rest)

def fo_order(s):
    seen, out = set(), []
    for ch in s:
        if ch not in seen:
            seen.add(ch); out.append(ch)
    return ''.join(out).upper()

TRUE = fo_order(HEAD)
assert TRUE == 'DBIFHCEGA'
sq_true = square_from_order(TRUE)
assert sq_true[9:] == 'KLMNOPQRSTUVWXYZ'   # fill is forced: K..Z in order
out_true = ref_decode(sq_true, MID)
print(f'V1a: fresh reference decoder output == pinned bifid_full.txt: {out_true == PIN}')

# ---------- V3: challenge ROUND-43 decomposition on REAL data ----------
def pair_decode(sq25, text_ai):
    coord = {ch: (i // 5, i % 5) for i, ch in enumerate(sq25)}
    n = len(text_ai); h = n // 2; out = []
    for k in range(h):
        (r1, c1), (r2, c2) = coord[text_ai[k].upper()], coord[text_ai[h + k].upper()]
        out.append(sq25[5 * r1 + r2]); out.append(sq25[5 * c1 + c2])
    return ''.join(out)

ok = pair_decode(sq_true, MID) == out_true
for _ in range(50):
    o = ''.join(random.sample('ABCDEFGHI', 9)); s = square_from_order(o)
    ok &= pair_decode(s, MID) == ref_decode(s, MID)
print(f'V3a: digraph-pair decomposition == reference decoder on real MID + 50 random squares: {ok}')

# ---------- V1: exhaustive 9! BTCSEED-prefix scan ----------
in_pairs = [(MID[k], MID[285 + k]) for k in range(4)]
HDR = 'BTCSEED'
hits = []
for permt in itertools.permutations('ABCDEFGHI'):
    o = ''.join(permt); sq = square_from_order(o)
    coord = {ch: (i // 5, i % 5) for i, ch in enumerate(sq)}
    good = True
    for k in range(4):
        (r1, c1), (r2, c2) = coord[in_pairs[k][0].upper()], coord[in_pairs[k][1].upper()]
        if sq[5 * r1 + r2] != HDR[2 * k]: good = False; break
        if 2 * k + 1 < 7 and sq[5 * c1 + c2] != HDR[2 * k + 1]: good = False; break
    if good: hits.append(o)
NIK = ['DBIFGCEHA', 'DBIFHCEGA', 'DCGAHBEIF', 'DCHAGBEIF',
       'EBIFGCDHA', 'EBIFHCDGA', 'ECGAHBDIF', 'ECHAGBDIF']
print(f'V1b: exhaustive 9!: {len(hits)} squares spell BTCSEED; == Nik 2025-06-16 list: '
      f'{sorted(hits) == sorted(NIK)}; historical DBIFHCEGA in set: {TRUE in hits}')

# ---------- V2: equivalence structure ----------
# cell permutation sigma_j: alt order = [true_order[sigma(i)] for i in range(9)]
sigmas = {}
for o in hits:
    sigmas[o] = tuple(TRUE.index(ch) for ch in o)
id9 = tuple(range(9))
def comp(a, b): return tuple(a[b[i]] for i in range(9))
closed = all(comp(s1, s2) in set(sigmas.values())
             for s1 in sigmas.values() for s2 in sigmas.values())
invol = {o: comp(s, s) == id9 for o, s in sigmas.items()}
abelian = all(comp(a, b) == comp(b, a)
              for a in sigmas.values() for b in sigmas.values())
print(f'V2a: the 8 cell-permutations form a group: closed={closed}, abelian={abelian}, '
      f'all non-identity elements involutions={all(v for o, v in invol.items() if o != TRUE)}')
gens = {o: s for o, s in sigmas.items()
        if s != id9 and sum(s[i] != i for i in range(9)) <= 4}
print(f'V2b: minimal-support generators: '
      f'{[(o, tuple(i for i in range(9) if sigmas[o][i] != i)) for o in sorted(gens)]}')

full = {o: ref_decode(square_from_order(o), MID) for o in hits}
print('V2c: each alternative square vs historical full 570 output:')
for o in sorted(hits):
    if o == TRUE: continue
    alt = full[o]
    ev_same = alt[0::2] == out_true[0::2]
    diffmap = sorted({(a, b) for a, b in zip(out_true, alt) if a != b})
    bij = (len({a for a, b in diffmap}) == len(diffmap)
           and {a for a, b in diffmap} == {b for a, b in diffmap})
    iopos = ([i for i, c in enumerate(alt) if c == 'I'] ==
             [i for i, c in enumerate(out_true) if c == 'I'] and
             [i for i, c in enumerate(alt) if c == 'O'] ==
             [i for i, c in enumerate(out_true) if c == 'O'])
    nio = (alt.count('I'), alt.count('O'))
    odd = alt[1::2]
    n_odd_sym = len(set(odd) - {'I', 'O'} | set()) ; rem = sum(1 for c in odd if c not in 'IO')
    print(f'   {o}: evens-identical={ev_same}; diff-pairs={diffmap}; '
          f'global-bijection={bij}; I/O-positions-same={iopos}; '
          f'(I,O) counts={nio}; odd-rem-after-I/O={rem}; odd distinct syms={len(set(odd))}')

# derivability of alternates from HEAD by simple rules
freq = ''.join(sorted(set(HEAD.upper()), key=lambda ch: (-HEAD.upper().count(ch), ch)))
rules = {'fo': TRUE, 'fo-rev': TRUE[::-1], 'fo-of-reversed-head': fo_order(HEAD[::-1]),
         'freq': freq}
print(f'V2d: simple HEAD derivations: '
      f'{ {k: (v, v in hits) for k, v in rules.items()} }')

# ---------- V4: grammar-null battery ----------
PRIMES = {p for p in range(2, 92)
          if p > 1 and all(p % q for q in range(2, int(p ** .5) + 1))}
def parses(s):
    res = []
    def rec(cell, pos, acc):
        if pos == len(s):
            res.append(acc[:]); return
        if cell in PRIMES:
            if s[pos] == 'b':
                if pos + 1 < len(s) and s[pos + 1] == 'e':
                    acc.append('be'); rec(cell + 1, pos + 2, acc); acc.pop()
                acc.append('b'); rec(cell + 1, pos + 1, acc); acc.pop()
        else:
            acc.append(s[pos]); rec(cell + 1, pos + 1, acc); acc.pop()
    rec(1, 0, [])
    return res
allp = parses(HEAD)
lens = sorted(len(p) for p in allp)
p83 = next(p for p in allp if len(p) == 83)
template = [tok if (i + 1 in PRIMES) else None for i, tok in enumerate(p83)]
ordinary = [tok for i, tok in enumerate(p83) if i + 1 not in PRIMES]
nb = sum(1 for i, t in enumerate(p83) if i + 1 in PRIMES and t == 'b')
nbe = sum(1 for i, t in enumerate(p83) if i + 1 in PRIMES and t == 'be')
print(f'V4a: grammar parses of DBBI91: cell-counts {lens} (expect [83,84]); '
      f'83-parse markers: {nb} b + {nbe} be; ordinary letters: {len(ordinary)}')

def be_stat(s):
    f = s.split('be')
    inner = [x for x in f[1:-1] if x]
    return len(inner) >= 8 and all(len(x) in PRIMES for x in inner)
f0 = HEAD.split('be'); inner0 = [x for x in f0[1:-1] if x]
print(f'V4b: real DBBI be-split interior nonempty fields: {len(inner0)} '
      f'lengths {[len(x) for x in inner0]} all prime: '
      f'{all(len(x) in PRIMES for x in inner0)}; gbiha present: {"gbiha" in inner0}')
cov_true = next(i for i in range(1, 92) if len(set(HEAD[:i])) == 9)

HITSET = set(hits)
N = 1_000_000
c_8set = c_exact = c_be = c_b2357 = c_cov = 0
tmpl = template[:]
ordl = ordinary[:]
for _ in range(N):
    random.shuffle(ordl)
    it = iter(ordl)
    s = ''.join(t if t else next(it) for t in tmpl)
    # fo
    seen = 0; order = []
    for ch in s:
        m = 1 << (ord(ch) - 97)
        if not seen & m:
            seen |= m; order.append(ch)
            if seen == 511: break
    fo = ''.join(order).upper()
    if fo in HITSET:
        c_8set += 1
        if fo == TRUE: c_exact += 1
    if be_stat(s): c_be += 1
    if s[1] == 'b' and s[2] == 'b' and s[4] == 'b' and s[6] == 'b': c_b2357 += 1
    if seen == 511:
        cov = next(i for i in range(1, 92) if len(set(s[:i])) == 9)
        if cov <= cov_true: c_cov += 1
print(f'V4c: grammar-null (83-parse skeleton fixed, 60 ordinary shuffled), N={N}:')
print(f'   fo in 8-set (spells BTCSEED on real FAED): {c_8set}/{N} = {c_8set/N:.2e}'
      f'  [Codex: 196/1e6]')
print(f'   fo == DBIFHCEGA exactly: {c_exact}/{N} = {c_exact/N:.2e}')
print(f'   be-split >=8 nonempty interior all-prime: {c_be}/{N} = {c_be/N:.3f}'
      f'  [Codex: 82325/1e6]')
print(f'   b at string positions 2,3,5,7: {c_b2357}/{N} = {c_b2357/N:.3f}')
print(f'   9-letter coverage window <= {cov_true}: {c_cov}/{N} = {c_cov/N:.3f}')

# ---------- V5: fo information accounting ----------
cnt = collections.Counter(ordinary)
disc = math.lgamma(len(ordinary) + 1)
for v in cnt.values(): disc -= math.lgamma(v + 1)
disc /= math.log(2)
fo_pos = []
seen = set()
for i, ch in enumerate(HEAD):
    if ch not in seen: seen.add(ch); fo_pos.append(i)
print(f'V5: preserved by fo-mapping <= log2(9!) = {math.log2(math.factorial(9)):.2f} b '
      f'(uniform); under grammar null: -log2 P(8-set) = {-math.log2(max(c_8set,1)/N):.1f} b, '
      f'-log2 P(exact) ~ {-math.log2(max(c_exact,1)/N):.1f} b')
print(f'   discarded: ordinary-letter arrangements = {disc:.1f} b; fo uses the 9 first-'
      f'occurrence positions {fo_pos} — {91 - 9} of 91 letters play no role in the square')

# ---------- V6: numerology stability across the 8 squares ----------
print('V6: walkthrough 256/23-symbol/16-O counts across header-equivalent squares:')
for o in sorted(hits):
    odd = full[o][1::2]
    rem = [c for c in odd if c not in 'IO']
    print(f'   {o}: I={odd.count("I")} O={odd.count("O")} rem={len(rem)} '
          f'distinct-in-rem={len(set(rem))}')
print('\nDONE')
