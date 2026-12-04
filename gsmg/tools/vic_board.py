"""Round-15: VIC-digits -> poster-width board reconstruction.
Verify ChatGPT round-15 claims, then test zero-parameter structural checkpoints.
"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

VIC = '15165943121972409169171213758951813141543131412428154191312181219433121171617137149110916631213131281491109166131412199114371612126021664313711154112'
assert len(VIC) == 149
URL = 'gsmg.io/theseedisplanted'

def isprime(n):
    if n < 2: return False
    return all(n % d for d in range(2, int(n**0.5)+1))

primes192 = [i for i in range(192) if isprime(i)]
print('pi(0..191) =', len(primes192), ' 192-43 =', 192-43)

# poster bit stream: byte k, MSB-first
bits = []
for ch in URL:
    b = ord(ch)
    bits += [(b >> (7-j)) & 1 for j in range(8)]
assert len(bits) == 192

# canonical insertion: zeros at prime positions, VIC digits at nonprime, in order
board = [None]*196
vi = 0
for i in range(192):
    if isprime(i):
        board[i] = 0
    else:
        board[i] = int(VIC[vi]); vi += 1
assert vi == 149
board[192:] = [0,0,0,0]

nonprime = [i for i in range(192) if not isprime(i)]
natz = [i for i in nonprime if board[i] == 0]
print('nonprime native zero positions:', natz)

# Test A: parity agreement
tab = {(0,0):0,(0,1):0,(1,0):0,(1,1):0}
agree = 0
for i in nonprime:
    d, b = board[i] & 1, bits[i]
    tab[(d,b)] += 1
    agree += (d == b)
print('parity table (digitparity,bit):', tab, ' agreement %d/149' % agree)

# Test B: codeword widths and splits
# checkerboard: top-row digit (not 1,4) = 1 char; 1 or 4 = take next digit
widths = []          # per codeword: list of VIC stream index tuples
i = 0
while i < len(VIC):
    if VIC[i] in '14':
        widths.append((i, i+1)); i += 2
    else:
        widths.append((i,)); i += 1
n1 = sum(1 for w in widths if len(w) == 1)
n2 = sum(1 for w in widths if len(w) == 2)
print('codewords: %d total, %d single, %d double' % (len(widths), n1, n2))
# map VIC stream index -> board position
pos = {}; vi = 0
for i in nonprime:
    pos[vi] = i; vi += 1
splits = [w for w in widths if len(w) == 2 and pos[w[1]] != pos[w[0]] + 1]
print('double codewords split by prime insertion:', len(splits))
# which primes split: a prime p splits if pos[w0] < p < pos[w1] for some double
split_primes = set()
for w in splits:
    for p in primes192:
        if pos[w[0]] < p < pos[w[1]]:
            split_primes.add(p)
print('prime 5 splits:', 5 in split_primes, ' prime 163 splits:', 163 in split_primes)

# ---- restore 14x14 geometry via certified CCW spiral ----
def spiral_ccw_from_top_left(n=14):
    top, bottom, left, right = 0, n-1, 0, n-1
    order = []
    while top <= bottom and left <= right:
        for r in range(top, bottom+1): order.append((r, left))
        left += 1
        for c in range(left, right+1): order.append((bottom, c))
        bottom -= 1
        if left <= right:
            for r in range(bottom, top-1, -1): order.append((r, right))
            right -= 1
        if top <= bottom:
            for c in range(right, left-1, -1): order.append((top, c))
            top += 1
    return order
path = spiral_ccw_from_top_left()
grid = [[0]*14 for _ in range(14)]
for si, (r, c) in enumerate(path):
    grid[r][c] = board[si]

rowsums = [sum(row) for row in grid]
colsums = [sum(grid[r][c] for r in range(14)) for c in range(14)]
print('\nrow sums:', rowsums, 'total', sum(rowsums))
print('col sums:', colsums)
print('sum of all VIC digits:', sum(int(d) for d in VIC))
print('main diag sum:', sum(grid[i][i] for i in range(14)),
      ' anti diag:', sum(grid[i][13-i] for i in range(14)))

# checkpoints against known constants
known = {479:'PRIVATEKEY ptr', 484:'LSB ones', 490:'blue', 497:'yellow', 73:'FE',
         169:'13^2', 1225:'35^2', 1060:'partition', 23:'ciphers', 16:'encryptions',
         7:'passwords', 91:'DBBI len', 104:'MSL bits', 570:'FAED len', 963:'prime24 sum'}
hits = [(v,k) for v,k in known.items() if v in rowsums+colsums+[sum(rowsums)]]
print('known-constant hits in sums:', hits)

# digits selected by the 25 special coloured cells (spiral 8k+7 + FE 163)
klass = (ROOT/'work/grid14_klass.txt').read_text().split()
spec = []
for si, (r, c) in enumerate(path):
    k = klass[r*14+c]
    if k in ('blue','yellow','fefe'):
        spec.append((si, k, board[si]))
print('\nspecial-cell digits (spiral order):')
print(' '.join('%s@%d=%d%s' % (k[0], si, d, '*' if isprime(si) else '') for si, k, d in spec))
seq = ''.join(str(d) for _,_,d in spec)
print('digit string:', seq)
# try checkerboard decode of the special-cell digits (author's own table)
TOP = {('0'):'f', ('2'):'u', ('3'):'b', ('5'):'c', ('6'):'d', ('7'):'o', ('8'):'r', ('9'):'a'}
R1 = dict(zip('0123456789', '/lethingky'))
R4 = dict(zip('0123456789', 'mvpszjqwx.'))
def cb_decode(digs):
    out = []; i = 0
    while i < len(digs):
        d = digs[i]
        if d == '1' and i+1 < len(digs): out.append(R1[digs[i+1]]); i += 2
        elif d == '4' and i+1 < len(digs): out.append(R4[digs[i+1]]); i += 2
        elif d in TOP: out.append(TOP[d]); i += 1
        else: out.append('?'); i += 1
    return ''.join(out)
print('checkerboard decode of special digits:', cb_decode(seq))
# nonzero-only variant (primes contribute forced zeros)
seq_nz = ''.join(str(d) for si,_,d in spec if not isprime(si))
print('nonprime-only special digits:', seq_nz, '->', cb_decode(seq_nz))
