#!/usr/bin/env python3
"""L6 closure: can ANY assignment of the 16 non-keyword letters to nibble
values 0..15 make the 182-nibble stream (91 bytes) reproduce either known
91-object?  Targets: DBBI digits (byte≡d-1 mod 9; byte mod 10 == d) and the
VIC sentence (byte == ord(ch); byte mod 26 == ch index).  Variants: stream
forward/reversed, nibble order (hi,lo)/(lo,hi).  Search: backtracking over
bijective assignments with forward constraint propagation; also reports the
non-injective relaxation (per-position possibility sets, arc consistency).
Selftest: a planted bijection generating a synthetic target must be found.
Plus: I/O-as-binary candidates written to work/cands_iobits.txt.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segment_checks import decode

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEXL = 'AKLMNPQRSTUVWXYZ'


def pairs_of(stream):
    return [(stream[i], stream[i+1]) for i in range(0, len(stream)-1, 2)]


def solve(pairs, targets_ok, bijective=True):
    """pairs: list of (hiLetter, loLetter); targets_ok[i](byte)->bool.
    Returns a satisfying assignment dict or None."""
    letters = sorted(set(l for p in pairs for l in p))
    # order letters by number of constraints they appear in (most first)
    cnt = {l: 0 for l in letters}
    for a, b in pairs:
        cnt[a] += 1; cnt[b] += 1
    letters.sort(key=lambda l: -cnt[l])
    pos_by_letter = {l: [] for l in letters}
    for i, (a, b) in enumerate(pairs):
        pos_by_letter[a].append(i); pos_by_letter[b].append(i)

    assign = {}
    used = set()

    def consistent(i):
        a, b = pairs[i]
        va, vb = assign.get(a), assign.get(b)
        if va is None or vb is None:
            # check there exists some completion for the free letter(s)
            for x in range(16):
                if va is None and (bijective and x in used and x != vb):
                    continue
                for y in range(16):
                    if vb is None and (bijective and y in used and y != x):
                        continue
                    xa = va if va is not None else x
                    yb = vb if vb is not None else y
                    if a == b and xa != yb:
                        continue
                    if targets_ok[i](16*xa + yb):
                        return True
                    if vb is not None:
                        break
                if va is not None:
                    break
            return False
        return targets_ok[i](16*va + vb)

    def bt(k):
        if k == len(letters):
            return all(targets_ok[i](16*assign[a] + assign[b])
                       for i, (a, b) in enumerate(pairs))
        L = letters[k]
        for v in range(16):
            if bijective and v in used:
                continue
            assign[L] = v
            if bijective:
                used.add(v)
            if all(consistent(i) for i in pos_by_letter[L]):
                if bt(k + 1):
                    return True
            if bijective:
                used.discard(v)
            del assign[L]
        return False

    return dict(assign) if bt(0) else None


def relaxed_sat(pairs, targets_ok):
    """Non-injective relaxation: arc-consistency on per-letter domains."""
    dom = {l: set(range(16)) for p in pairs for l in p}
    changed = True
    while changed:
        changed = False
        for i, (a, b) in enumerate(pairs):
            na = {x for x in dom[a] if any(targets_ok[i](16*x + y) for y in dom[b])}
            nb = {y for y in dom[b] if any(targets_ok[i](16*x + y) for x in dom[a])}
            if na != dom[a]: dom[a] = na; changed = True
            if nb != dom[b]: dom[b] = nb; changed = True
            if not na or not nb:
                return False
    return True


def main():
    soup = open(f'{ROOT}/work/salphaseion-joined.txt').read().strip()
    head, faed, decoded = decode(soup)
    payload = decoded[1::2]
    syms = [c for c in payload if c in HEXL]
    assert len(syms) == 182
    dbbi = [int(c, 36) - 9 for c in head]           # a->1 .. i->9
    assert all(1 <= d <= 9 for d in dbbi) and len(dbbi) == 91
    sent = 'incaseyoumanagetocrackthistheprivatekeysbelongtohalfandbetterhalfandtheyalsoneedfundstolive'
    assert len(sent) == 91

    # --- selftest: plant a bijection, build syms that encode dbbi via mod 9
    import random
    rng = random.Random(7)
    perm = list(range(16)); rng.shuffle(perm)
    val = {l: perm[i] for i, l in enumerate(HEXL)}
    inv = {v: l for l, v in val.items()}
    plant = []
    for d in dbbi:
        while True:
            x, y = rng.randrange(16), rng.randrange(16)
            if (16*x + y) % 9 == (d - 1) % 9:
                plant += [inv[x], inv[y]]
                break
    ok_plant = [lambda bb, d=d: bb % 9 == (d - 1) % 9 for d in dbbi]
    got = solve(pairs_of(plant), ok_plant)
    assert got is not None, 'selftest: planted mod-9 encoding not recovered'
    print('SELFTEST OK (planted bijection recovered)')

    streams = {'fwd': syms, 'rev': syms[::-1]}
    nibs = {'hi-lo': lambda s: pairs_of(s), 'lo-hi': lambda s: [(b, a) for a, b in pairs_of(s)]}
    tgts = {
        'dbbi-mod9':  [lambda bb, d=d: bb % 9 == (d - 1) % 9 for d in dbbi],
        'dbbi-mod10': [lambda bb, d=d: bb % 10 == d for d in dbbi],
        'sent-ord':   [lambda bb, c=c: bb == ord(c) for c in sent],
        'sent-mod26': [lambda bb, c=c: bb % 26 == ord(c) - 97 for c in sent],
    }
    for sname, s in streams.items():
        for nname, nf in nibs.items():
            P = nf(s)
            for tname, ok in tgts.items():
                a = solve(P, ok, bijective=True)
                r = relaxed_sat(P, ok)
                tag = 'SAT ' + str(sorted(a.items())) if a else ('relaxed-only' if r else 'UNSAT')
                print(f'{sname:3} {nname:5} {tname:11}: {tag}')

    # --- I/O as binary (unlogged axis) ---
    io = ''.join('1' if c == 'I' else '0' for c in payload if c in 'IO')
    cands = set()
    for bits in (io, io[::-1], io.replace('1','x').replace('0','1').replace('x','0')):
        cands.add(bits)
        cands.add(str(int(bits, 2)))
        n = int(bits, 2)
        if n.bit_length() <= 32: cands.add(format(n, 'x'))
    ipos = [i for i, c in enumerate(payload) if c == 'I']
    opos = [i for i, c in enumerate(payload) if c == 'O']
    cands.add(''.join(map(str, ipos))); cands.add(''.join(map(str, opos)))
    cands.add('-'.join(map(str, ipos))); cands.add('-'.join(map(str, opos)))
    with open(f'{ROOT}/work/cands_iobits.txt', 'w') as f:
        f.write('\n'.join(sorted(cands)) + '\n')
    print(f'{len(cands)} I/O-binary candidates written (29 I/O symbols: {io})')


if __name__ == '__main__':
    main()
