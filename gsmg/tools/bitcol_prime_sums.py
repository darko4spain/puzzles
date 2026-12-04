"""Round-14 verification: 24x8 prime-weighted ASCII bit-column sums of the URL."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
URL = 'gsmg.io/theseedisplanted'
assert len(URL) == 24
def primes(n):
    out, k = [], 2
    while len(out) < n:
        if all(k % d for d in range(2, int(k**0.5)+1)):
            out.append(k)
        k += 1
    return out
P = primes(24)
print('24 primes:', P, 'sum', sum(P))
ones = [0]*8; zeros = [0]*8
for ch, p in zip(URL, P):
    b = ord(ch)
    for j in range(8):          # j=0 -> MSB (weight 128)
        if (b >> (7-j)) & 1: ones[j] += p
        else: zeros[j] += p
print('one sums  MSB->LSB:', ones)
print('zero sums MSB->LSB:', zeros)
# drop prime 5 (third prime, URL byte index 2 = 'm')
o5 = list(ones); z5 = list(zeros)
m = ord(URL[2])
for j in range(8):
    if (m >> (7-j)) & 1: o5[j] -= 5
    else: z5[j] -= 5
print('after prime-5 zeroing: ones', o5)
print('                      zeros', z5)
print('complementary 958 all cols:', all(a+b == 958 for a,b in zip(o5,z5)),
      ' LSB balanced:', o5[7] == z5[7] == 479)
# speech pointer spot checks
speech = (ROOT/'data/testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
for pos in [30,228,262,282,326,479,632,676,696,730,928,958]:
    print(pos, speech[pos:pos+22] if pos < len(speech) else 'OUT OF RANGE (len %d)' % len(speech))
