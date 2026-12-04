"""Round-16 task 1: lossless byte accounting of PT-phase32 (2,422 bytes)."""
import hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
raw = (ROOT/'data/testnetbtc/reproduction/results/phase32_plaintext.bin').read_bytes()
print('total bytes:', len(raw), 'sha256:', hashlib.sha256(raw).hexdigest()[:16])

# region map
intro = raw[:447]
speech = raw[447:1986]
tail = raw[1986:]
print('\n--- intro [0:447] ---')
print(repr(intro.decode('latin-1'))[:400])
print('intro printable+ws only:', all(32 <= b < 127 or b in (9,10,13) for b in intro))
print('\n--- speech [447:1986] len', len(speech), '---')
print('bytes >0x7F:', sum(1 for b in speech if b > 0x7f))
# roundtrip: latin-1 chars -> cp273 encode -> all lowercase ascii?
letters = speech.decode('latin-1').encode('cp273')
print('cp273 encode -> all lowercase a-z:', all(97 <= b <= 122 for b in letters), 'len', len(letters))
# beaufort decode and re-encode roundtrip
key = 'thematrixhasyou'
pt = bytes((ord(key[i % len(key)]) - b) % 26 + 97 for i, b in enumerate(letters))
print('speech head:', pt[:30].decode(), 'sha256:', hashlib.sha256(pt).hexdigest()[:16])
# re-encipher and decode back to original bytes
ct2 = bytes((ord(key[i % len(key)]) - (b - 97)) % 26 + 97 for i, b in enumerate(pt))
back = ct2.decode('cp273').encode('latin-1')
print('ROUNDTRIP speech bytes identical:', back == speech)

print('\n--- tail [1986:%d] len %d ---' % (len(raw), len(tail)))
print(repr(tail.decode('latin-1')))
