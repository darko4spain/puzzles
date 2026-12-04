"""Yinyang gap-closure: 1-bit light/dark classifiers of the 256-letter payload
that testnetbtc family C did NOT cover.

Context (Zeitgeist lens, user-driven 2026-12-01): yinyang = Horus(LIGHT)/Set(DARK).
The most literal light/dark coloring of the certified 5x5 Bifid square is the
CHECKERBOARD (row+col parity) — absent from family C (which had rowpar and colpar
separately, never their XOR). Also absent: diagonal triangle split, cols01,
ASCII-ordinal parity, DBIFHCEG-keyword membership.

256 letters -> 256 bits -> scalar -> exact public-point compare (no false positives).
Variants: x polarity x {fwd,rev} stream x {msb,lsb,byteswap} x {raw, sha256(bytes)}.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data/testnetbtc/research/2026-10-15_btcseed_bits'))
from btclib import N, matches_prize, scalar_mul, pubkey_bytes, hash160, PRIZE_PT

SQUARE = 'DBIFHCEGAKLMNOPQRSTUVWXYZ'
POS = {c: i for i, c in enumerate(SQUARE)}
ROW = {c: i // 5 for i, c in enumerate(SQUARE)}
COL = {c: i % 5 for i, c in enumerate(SQUARE)}
KEYWORD = set('DBIFHCEG')

S = (ROOT / 'data/testnetbtc/reproduction/results/bifid_full.txt').read_text().strip()
assert len(S) == 570 and S.startswith('BTCSEED')
odd_noio = ''.join(c for c in S[1::2] if c not in 'IO')
assert len(odd_noio) == 256

CLASSIFIERS = {
    'checker': lambda c: (ROW[c] + COL[c]) & 1,      # the literal black/white board
    'ordpar': lambda c: ord(c) & 1,                  # ASCII ordinal parity
    'tri_diag0': lambda c: 1 if ROW[c] > COL[c] else 0,   # lower triangle, diag->0
    'tri_diag1': lambda c: 0 if ROW[c] < COL[c] else 1,   # lower triangle, diag->1
    'cols01': lambda c: 0 if COL[c] <= 1 else 1,     # left 2 cols vs right 3
    'inkeyword': lambda c: 1 if c in KEYWORD else 0, # 7/16 keyword split
}


def bits_to_scalars(bits):
    """All byte/bit-order readings of a 256-bit vector, plus sha256 forms."""
    msb = int(''.join(map(str, bits)), 2)
    lsb = int(''.join(map(str, bits[::-1])), 2)
    out = {'msb': msb, 'lsb': lsb}
    bs = msb.to_bytes(32, 'big')
    out['byteswap'] = int.from_bytes(bs[::-1], 'big')
    for name, k in list(out.items()):
        out[name + '.sha256'] = int.from_bytes(
            hashlib.sha256(k.to_bytes(32, 'big')).digest(), 'big')
    return out


def run(stream_name, stream):
    hits = []
    tried = 0
    for cname, fn in CLASSIFIERS.items():
        for pol in (0, 1):
            bits = [fn(c) ^ pol for c in stream]
            for vname, k in bits_to_scalars(bits).items():
                k %= N
                if k == 0:
                    continue
                tried += 1
                if matches_prize(k):
                    hits.append((f'{cname}.pol{pol}.{stream_name}.{vname}', k))
    return tried, hits


def selftest():
    # known-answer: scalar 1 -> genesis-era known address hash160 of G
    pt = scalar_mul(1)
    assert hash160(pubkey_bytes(pt, False)).hex() == '91b24bf9f5288532960ac687abb035127b1d28a5'
    # plant-and-recover: feed the pipeline a bit vector equal to a planted key
    planted = int.from_bytes(hashlib.sha256(b'plant').digest(), 'big') % N
    target_pt = scalar_mul(planted)
    bits = [int(b) for b in format(planted, '0256b')]
    found = any(scalar_mul(k % N) == target_pt
                for k in bits_to_scalars(bits).values() if k % N)
    assert found
    print('SELFTEST OK')


def main():
    selftest()
    total = 0
    all_hits = []
    cands = []
    for sname, stream in (('fwd', odd_noio), ('rev', odd_noio[::-1])):
        tried, hits = run(sname, stream)
        total += tried
        all_hits += hits
        # also emit hex forms as AES-password candidates
        for cname, fn in CLASSIFIERS.items():
            for pol in (0, 1):
                bits = [fn(c) ^ pol for c in stream]
                v = int(''.join(map(str, bits)), 2)
                cands.append(v.to_bytes(32, 'big').hex())
                cands.append(''.join(map(str, bits)))
    (ROOT / 'work/cands_yinyang_bits.txt').write_text('\n'.join(dict.fromkeys(cands)) + '\n')
    print(f'scalars tried: {total}')
    print('PRIZE HITS:', all_hits if all_hits else 'NONE')
    print(f'password candidates written: work/cands_yinyang_bits.txt ({len(set(cands))})')


if __name__ == '__main__':
    main()
