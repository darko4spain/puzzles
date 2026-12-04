#!/usr/bin/env python3
"""ROUND-46 — BTCSEED as backward reference. Prereg: notes-backref-round46-2026-12-03.md.
No passwords/AES/keys."""
import itertools, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MID = open(os.path.join(BASE, 'data/testnetbtc/reproduction/results/faed.txt')).read().strip().upper()
PIN = open(os.path.join(BASE, 'data/testnetbtc/reproduction/results/bifid_full.txt')).read().strip()
AI = set('ABCDEFGHI'); CORNER = (0, 1, 5, 6); FILL = 'KLMNOPQRSTUVWXYZ'

# ---------- B1: representability of seed references ----------
def representable(w):
    if 'J' in w: return False
    ev = set(w[0::2])
    if not ev <= AI or len(ev) > 4: return False
    oddonly = sorted((set(w) & AI) - ev)
    fillpos = {ch: 9 + FILL.index(ch) for ch in set(w) - AI}
    for evassign in itertools.permutations(CORNER, len(ev)):
        base = dict(zip(sorted(ev), evassign))
        rem = [p for p in range(9) if p not in evassign]
        for oassign in itertools.permutations(rem, len(oddonly)):
            pos = {**base, **dict(zip(oddonly, oassign)), **fillpos}
            ok = True
            for j in range(0, len(w) - 1, 2):
                e, o = pos[w[j]], pos[w[j + 1]]
                if (e // 5 == 1 and o // 5 == 4) or (e % 5 == 1 and o % 5 == 4):
                    ok = False; break
            if ok: return True
    return False

cands = ['SEED', 'THESEED', 'SEEDPLANTED', 'THESEEDISPLANTED', 'SEEDISPLANTED',
         'BITCOINSEED', 'GENESISSEED', 'SEEDBTC', 'BTCSEED', 'ASEED', 'THEBTCSEED',
         'SOURCECODE', 'SOURCECODES', 'THESOURCE', 'BTCKEY', 'PRIVATEKEY', 'THEKEY']
print('B1 representability as Bifid output prefix:')
for w in cands:
    print('   %-18s %s' % (w, representable(w)))

# ---------- B2: pinned letters ----------
def sq_from(o): return o + ''.join(c for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ' if c not in o)
TRUE = 'DBIFHCEGA'; sq = sq_from(TRUE)
pos = {ch: i for i, ch in enumerate(sq)}
# invert BTCSEED + out[7] pair by pair (bijection on digraphs)
def invert_pair(E, O):
    e, o = pos[E], pos[O]
    i1, i2 = 5 * (e // 5) + o // 5, 5 * (e % 5) + o % 5
    assert i1 <= 8 and i2 <= 8
    return sq[i1], sq[i2]
out8 = PIN[:8]
pins = [invert_pair(out8[2 * k], out8[2 * k + 1]) for k in range(4)]
first4 = ''.join(p[0] for p in pins); second4 = ''.join(p[1] for p in pins)
print('\nB2 pinned by BTCSEED+out[7]=%r: MID[0:4]=%s MID[285:289]=%s '
      '(actual: %s / %s) match=%s; free letters = %d/570'
      % (out8, first4, second4, MID[:4], MID[285:289],
         (first4, second4) == (MID[:4], MID[285:289]), 570 - 8))
# with out[7] free: how many 8-tuples spell BTCSEED under the TRUE square?
row0 = {sq[i] for i in range(5)}
n7 = 0
for a in row0:
    for b in row0:
        n7 += 1
print('   under true square, 8-tuples spelling BTCSEED (out[7] free): %d '
      '(pair 3 letters each from row0=%s)' % (25 * 1, sorted(row0 & AI | (row0 - AI))))

# ---------- B3: P(random stream admits a BTCSEED square) ----------
HDR = 'BTCSEED'
adm = set()
n_sq_ok = 0
for perm in itertools.permutations('ABCDEFGHI'):
    s = ''.join(perm) + ''.join(c for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ' if c not in perm)
    p = {ch: i for i, ch in enumerate(s)}
    # pairs 0-2 fully determined by BTCSEE; pair 3 row-determined by D
    tup = []
    ok = True
    for k in range(3):
        e, o = p[HDR[2 * k]], p[HDR[2 * k + 1]]
        if e not in CORNER: ok = False; break
        i1, i2 = 5 * (e // 5) + o // 5, 5 * (e % 5) + o % 5
        if i1 > 8 or i2 > 8: ok = False; break
        tup.append((ord(s[i1]) - 65, ord(s[i2]) - 65))
    if not ok: continue
    e6 = p[HDR[6]]
    if e6 not in CORNER: continue
    r1, r2 = e6 // 5, e6 % 5
    n_sq_ok += 1
    base = 0
    for (x, y) in tup: base = ((base * 26 + x) * 26 + y)
    cand1 = [ord(s[5 * r1 + c]) - 65 for c in range(5) if 5 * r1 + c <= 8]
    cand2 = [ord(s[5 * r2 + c]) - 65 for c in range(5) if 5 * r2 + c <= 8]
    for x in cand1:
        for y in cand2:
            adm.add((base * 26 + x) * 26 + y)
tot = 9 ** 8
print('\nB3: squares whose geometry permits BTCSEED on SOME stream: %d/362880' % n_sq_ok)
print('   distinct admissible 8-letter configurations: %d; P(random stream admits '
      'a BTCSEED square) = %d/%d = %.3f' % (len(adm), len(adm), tot, len(adm) / tot))

# ---------- B4: pinned positions vs ROUND-10 zero-class blocks ----------
bounds = [0, 11, 34, 63, 110, 171, 238, 311, 390, 473, 570]
def blk(i): return next(j for j in range(10) if bounds[j] <= i < bounds[j + 1])
print('\nB4: pinned FAED positions 0-3 in zero-block %d [0,11); 285-288 in block %d '
      '[%d,%d) — the FE/instructions block (post-hoc observation, flagged)'
      % (blk(0), blk(285), bounds[blk(285)], bounds[blk(285) + 1]))
print('DONE')
