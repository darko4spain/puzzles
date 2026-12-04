#!/usr/bin/env python3 -I
"""Attack the undecoded SalPhaseIon segments with the author's certified decode
conventions.

Segments (from the pinned page, split by the two abba runs, 'z' separators and
known plaintext):
  HEAD : long a-i run before abba1(matrixsumlist)
  MID  : long a-i(+o?) run after abba1, before the first 'z'
  (z-sections and abba runs already decoded by the community)

Conventions tried per segment:
  C1: a=1..i=9,o=0 -> digit string -> decimal int -> hex -> ascii  (certified on z-sections)
  C2: digit string -> split into 2-digit ascii codes
  C3: digit string -> VIC straddling checkerboard, alphabet FUBCDORA.LETHINGKYMVPS.JQZXW,
      header digits 1 and 4 (certified on phase 3.2.2)
  C4: a=0..i=8 variant of C1
  C5: digit pairs base-9 -> ascii
Usage: decode_segments.py <salphaseion-joined.txt>
"""
import sys

joined = open(sys.argv[1]).read().strip()

# --- carve segments ---
i1 = joined.index('abbabbababbaaaab')        # abba1 -> matrixsumlist (104 chars)
head = joined[:i1]
abba1 = joined[i1:i1+104]
rest = joined[i1+104:]
iz = rest.index('z')
mid = rest[:iz]
zpart = rest[iz:]

print(f'HEAD len={len(head)} inventory={sorted(set(head))}')
print(f'MID  len={len(mid)} inventory={sorted(set(mid))}')

def digits(seg, amap):
    try:
        return ''.join(amap[c] for c in seg)
    except KeyError:
        return None

A1 = {c: str(i+1) for i, c in enumerate('abcdefghi')}; A1['o'] = '0'
A0 = {c: str(i) for i, c in enumerate('abcdefghi')}; A0['o'] = '9'

def c1(d):
    try:
        n = int(d)
        h = format(n, 'x')
        if len(h) % 2: h = '0' + h
        b = bytes.fromhex(h)
        return b
    except Exception:
        return None

def c2(d):
    if len(d) % 2: d = d  # try both offsets
    outs = []
    for off in (0, 1):
        s = d[off:]
        if len(s) % 2: s = s[:-1]
        try:
            b = bytes(int(s[i:i+2]) for i in range(0, len(s), 2))
            outs.append(b)
        except Exception:
            pass
    return outs

VIC_ALPHA = 'FUBCDORA.LETHINGKYMVPS.JQZXW'
def vic_decode(d, d1='1', d2='4'):
    # straddling checkerboard: row0 = digits except d1,d2 -> first 8 letters
    # rows d1,d2 -> next 10+10 letters
    row0_digits = [c for c in '0123456789' if c not in (d1, d2)]
    table = {}
    k = 0
    for dig in row0_digits:
        table[dig] = VIC_ALPHA[k]; k += 1
    for prefix in (d1, d2):
        for dig in '0123456789':
            if k < len(VIC_ALPHA):
                table[prefix + dig] = VIC_ALPHA[k]; k += 1
    out = []
    i = 0
    while i < len(d):
        if d[i] in (d1, d2) and i + 1 < len(d):
            out.append(table.get(d[i:i+2], '?')); i += 2
        else:
            out.append(table.get(d[i], '?')); i += 1
    return ''.join(out)

def printable(b):
    return all(32 <= c < 127 or c in (9,10,13) for c in b)

def report(name, seg):
    for label, amap in (('a=1..i=9,o=0', A1), ('a=0..i=8,o=9', A0)):
        d = digits(seg, amap)
        if d is None:
            print(f'{name} {label}: unmappable chars'); continue
        b = c1(d)
        tag = f'{name} C1[{label}]'
        if b is not None:
            ok = printable(b)
            print(f'{tag}: {"PRINTABLE " if ok else ""}{b[:60]!r}{"..." if len(b)>60 else ""}')
        for b2 in c2(d):
            if printable(b2):
                print(f'{name} C2[{label}] PRINTABLE: {b2[:80]!r}')
        v = vic_decode(d)
        print(f'{name} VIC14[{label}]: {v[:80]}{"..." if len(v)>80 else ""}')
        # try all digit-pairs for VIC
        best = None
        for d1 in '0123456789':
            for d2 in '0123456789':
                if d1 == d2: continue
                v2 = vic_decode(d, d1, d2)
                if '?' in v2: continue
                # crude English score
                sc = sum(v2.count(c) for c in 'ETAOINSHR')
                if best is None or sc > best[0]:
                    best = (sc, d1, d2, v2)
        if best:
            print(f'{name} VICbest[{label}] d1={best[1]} d2={best[2]} score={best[0]}: {best[3][:80]}')

report('HEAD', head)
report('MID', mid)
