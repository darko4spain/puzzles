#!/usr/bin/env python3 -I
"""Extract the three unsolved AES blobs + salphaseion segments from pinned pages.

Usage: python3 -I extract_blobs.py <salphaseion-page.html> <repo-README.md> <outdir>
"""
import sys, re, hashlib

page_path, readme_path, outdir = sys.argv[1], sys.argv[2], sys.argv[3]

page = open(page_path, encoding='utf-8').read()
readme = open(readme_path, encoding='utf-8').read()

# --- SalPhaseIon raw text (first textarea) ---
tas = re.findall(r'<textarea[^>]*>(.*?)</textarea>', page, re.S)
assert len(tas) == 2, f"expected 2 textareas, got {len(tas)}"
sal_raw = tas[0].strip()
cosmic = tas[1].strip()

open(f'{outdir}/salphaseion-raw.txt', 'w').write(sal_raw)
open(f'{outdir}/cosmic-duality.txt', 'w').write(cosmic + '\n')

# tokens of salphaseion are space-separated single chars (and some multi like '+' '/')
toks = sal_raw.split(' ')
joined = ''.join(toks)
open(f'{outdir}/salphaseion-joined.txt', 'w').write(joined)

# AES blob inside salphaseion: between 'U2FsdGVkX1' start and end, with the abba(enter)
# run spliced in the middle. Per repo: blob = line1 + line2 where the abba run between
# them decodes to 'enter' and is NOT part of base64 (abba chars are a/b which ARE valid
# base64 alphabet, so we must split by the documented layout).
m = re.search(r'(U2FsdGVkX1.*)$', joined)
tail = m.group(1)
# split out trailing 'shabefanstoo'
assert tail.endswith('shabefanstoo'), tail[-30:]
tail2 = tail[:-len('shabefanstoo')]
# the 'enter' abba run: 40 chars of pure a/b after the base64 line1 (which ends '...drd9z')
i = tail2.index('drd9z') + len('drd9z')
line1 = tail2[:i]
abba = tail2[i:i+40]
line2 = tail2[i+40:]
assert set(abba) <= {'a','b'} and len(abba) == 40, abba
enter = ''.join(chr(int(abba[j:j+8].replace('a','0').replace('b','1'),2)) for j in range(0,40,8))
blob = line1 + line2
open(f'{outdir}/salphaseion-blob.txt', 'w').write(line1 + '\n' + line2 + '\n')

# --- phase 3.2 ciphertext (known-answer vector) from README ---
lines = readme.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('U2FsdGVkX1/u/Exb78Flah0'))
end = start
while end < len(lines) and re.fullmatch(r'[A-Za-z0-9+/=]{10,}', lines[end]):
    end += 1
p32 = '\n'.join(lines[start:end])
open(f'{outdir}/phase3.2.txt', 'w').write(p32 + '\n')

# --- phase 3.2 trailing blob (unsolved target #3) from README ---
m = re.search(r'(U2FsdGVkX1\+0Wl49[^\n]*\n[^\n]*)', readme)
trail = m.group(1)
open(f'{outdir}/phase32-trailing-blob.txt', 'w').write(trail + '\n')

# --- the head a-i segments of salphaseion (undecoded material) ---
print("salphaseion joined length:", len(joined))
print("abba->", repr(enter))
print("blob line1:", line1[:20], "... len", len(line1))
print("blob line2:", line2[:20], "... len", len(line2))
print("cosmic lines:", cosmic.count('\n')+1)
print("phase3.2 KA vector lines:", p32.count('\n')+1)
print("trailing blob:", trail.replace(chr(10),'|'))
print("sha256(page textarea1):", hashlib.sha256(sal_raw.encode()).hexdigest())
