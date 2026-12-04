#!/usr/bin/env python3 -I
"""Analyze the Bifid-decoded 570 plaintext's pair structure + Bifid on HEAD(91).
Usage: pairstruct.py <salphaseion-joined.txt>"""
import sys
from collections import Counter

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
head = joined[:i1].upper()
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
    rows, cols = s[:n], s[n:]
    return ''.join(at[(rows[i], cols[i])] for i in range(n))

# --- HEAD under the same square ---
print('HEAD bifid decrypt:', bifid_decrypt(head, 'DBIFHCEG'))

# --- pair structure of MID plaintext ---
pt = bifid_decrypt(mid, 'DBIFHCEG')
classes = pt[0::2]
payload = pt[1::2]
print('class alphabet:', sorted(set(classes)), ' payload alphabet:', sorted(set(payload)), len(set(payload)))

pairs = [pt[i:i+2] for i in range(0, len(pt), 2)]
cnt = Counter(pairs)
print(f'distinct pairs: {len(cnt)} of {len(pairs)} total')
print('top pairs:', cnt.most_common(15))

# per-class payload alphabets (is it a 4-row checkerboard?)
for cl in 'BCDE':
    sub = sorted(set(p[1] for p in pairs if p[0] == cl))
    n = sum(1 for p in pairs if p[0] == cl)
    print(f'class {cl}: n={n} payload-alphabet({len(sub)}): {"".join(sub)}')

# distribution of distinct-pair counts: if pairs are a substitution cipher for
# English letters, distinct count should be ~26 and frequencies English-like.
freqs = [c for _, c in cnt.most_common()]
print('pair freq spectrum:', freqs)

# index of coincidence of the pair sequence
N = len(pairs)
ic = sum(c*(c-1) for c in cnt.values()) / (N*(N-1)) if N > 1 else 0
print(f'pair IC: {ic:.4f}  (English mono ~0.066 over 26; uniform-92 ~{1/92:.4f}; uniform-26 ~{1/26:.4f})')

# also: class stream as base-4 digits (B=0..E=3) -> bytes via base conversion
for order in ('BCDE', 'DBCE', 'EDCB'):
    m = {c: i for i, c in enumerate(order)}
    digs = [m[c] for c in classes]
    n = 0
    for d in digs: n = n*4 + d
    h = format(n, 'x')
    if len(h) % 2: h = '0'+h
    b = bytes.fromhex(h)
    pr = sum(1 for x in b if 32 <= x < 127)/len(b)
    print(f'class-stream base4[{order}] -> {len(b)} bytes, printable={pr:.2f}, head={b[:40]!r}')
