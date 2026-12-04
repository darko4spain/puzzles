"""ROUND-51: matrixsumlist on the 84-CELL sequence (disjoint from AppleLamps v48).

v48 ground every forced rectangular sum list of the RAW letter fields S91/S570
(two letter->digit mappings, both axes). The prime-marker grammar yields a NEW
object: the 84-cell sequence, whose cells carry
  ordinary cell -> its letter's a1z26 digit (a=1..i=9)
  prime cell    -> the marker's declared value: b=B(lue)=2, be=Y(ellow)=25
84 = 7x12 is the ONLY matrix-able count in the family (83, 61 prime; 91=7x13
is v48's object). "matrixsumlist" is the page literal immediately following
DBBI. Variants kept minimal and declared up front:
  value models: V1 = (b=2, be=25)  [the grammar's own Roses-line semantics]
                V2 = (markers zeroed to 0)  [msg-8000 'zeroed out' reading]
  shapes: 7x12 and 12x7, row-major fill; row sums and column sums.
Acceptance: an exact match against a certified constant/object, else NEGATIVE.
No passwords, no AES, no searching.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DBBI = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()[:91]
assert len(DBBI) == 91

def isprime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))

# ---- handover verification ----
digs = [ord(c) - 96 for c in DBBI]
print('digit sum of DBBI91:', sum(digs), '(claim: 422)')
print('first three digits:', ''.join(str(d) for d in digs[:3]), '(claim: 422)')
print("letter counts:", {c: DBBI.count(c) for c in sorted(set(DBBI))})

# ---- the unique 84-cell parse (final marker = b@83, ordinary e@84) ----
cells = []          # (kind, value-char or marker)
pos, cell = 0, 1
while pos < len(DBBI):
    if isprime(cell):
        # 84-cell branch: 'be' only where the 83-model would not close;
        # deterministic replay of the known parse: markers at the 23 primes,
        # 'be' at cells 11,23,29,47,61,67 and 79; 'b' at the rest.
        if DBBI[pos:pos+2] == 'be' and cell in (11, 23, 29, 47, 61, 67, 79):
            cells.append(('be', None)); pos += 2
        else:
            assert DBBI[pos] == 'b', (pos, cell)
            cells.append(('b', None)); pos += 1
    else:
        cells.append(('ord', DBBI[pos])); pos += 1
    cell += 1
assert len(cells) == 84
assert sum(1 for k, _ in cells if k == 'b') == 16
assert sum(1 for k, _ in cells if k == 'be') == 7
ordinary = ''.join(v for k, v in cells if k == 'ord')
assert ordinary == 'difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeeae'
print('\n84-cell parse replayed: 16 b, 7 be, 61 ordinary  OK')

def values(model):
    out = []
    for k, v in cells:
        if k == 'ord':
            out.append(ord(v) - 96)
        elif model == 'V1':
            out.append(2 if k == 'b' else 25)
        else:
            out.append(0)
    return out

KNOWN = {479, 484, 490, 497, 570, 73, 91, 149, 23, 16, 7, 422, 227, 1539,
         104, 169, 1225, 963, 141, 61, 84, 24, 196, 874}

for model in ('V1', 'V2'):
    vals = values(model)
    print(f'\n== model {model} total={sum(vals)}')
    for rows, colsn in ((7, 12), (12, 7)):
        m = [vals[i*colsn:(i+1)*colsn] for i in range(rows)]
        rs = [sum(r) for r in m]
        cs = [sum(m[r][c] for r in range(rows)) for c in range(colsn)]
        print(f'{rows}x{colsn} rowsums {rs}')
        print(f'{rows}x{colsn} colsums {cs}')
        for tag, lst in (('rows', rs), ('cols', cs)):
            hits = [x for x in lst if x in KNOWN]
            if hits:
                print(f'   note: {tag} contain known constants {hits}')
            tot_pairs = [(a, b) for a in lst for b in lst if a + b in KNOWN and a <= b]
            # only report exact full-list structures, no cherry-picking:
            if len(set(lst)) == 1:
                print(f'   note: {tag} constant list!')
        # concatenations as digit strings (recognition only, printed for eye)
        print('   rows concat:', ''.join(str(x) for x in rs),
              '| cols concat:', ''.join(str(x) for x in cs))

# marker-position matrix structure: where do the 23 primes land in 7x12?
print('\nprime-cell coordinates in 7x12 (row,col 1-based):')
coords = [((i)//12 + 1, (i) % 12 + 1) for i in range(84) if isprime(i + 1)]
print(coords)
rowcount = [sum(1 for r, _ in coords if r == rr) for rr in range(1, 8)]
colcount = [sum(1 for _, c in coords if c == cc) for cc in range(1, 13)]
print('primes per row:', rowcount, 'per col:', colcount)
