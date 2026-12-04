#!/usr/bin/env python3 -I
"""GSMG.io oracle: OpenSSL-salted AES-256-CBC decrypt in the author's convention.

Convention (certified by selftest known-answer): `openssl enc -aes-256-cbc -a -salt`
i.e. base64 blob starting 'Salted__' + 8-byte salt; key/iv via EVP_BytesToKey.
The md (md5 vs sha256) is resolved by the selftest against the phase-3.2 vector.

Usage:
  oracle.py --selftest <workdir>
  oracle.py --try <blobfile> <password> [--md md5|sha256|both] [--raw]
  oracle.py --sweep <blobfile> <candidates.txt>   # one candidate per line; tries
        raw UTF-8 password, plus sha256-hex of it, with both mds. Prints any hit
        whose plaintext is valid padding + >=90% printable.
"""
import sys, base64, hashlib, os

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def evp_bytes_to_key(password: bytes, salt: bytes, md_name: str, key_len=32, iv_len=16):
    md = getattr(hashlib, md_name)
    d = b''
    prev = b''
    while len(d) < key_len + iv_len:
        prev = md(prev + password + salt).digest()
        d += prev
    return d[:key_len], d[key_len:key_len+iv_len]

def decrypt(blob_b64: str, password: bytes, md_name: str):
    """Return plaintext bytes or None (bad magic / bad padding)."""
    try:
        raw = base64.b64decode(''.join(blob_b64.split()), validate=True)
    except Exception:
        return None
    if not raw.startswith(b'Salted__') or len(raw) < 32 or (len(raw) - 16) % 16:
        return None
    salt, ct = raw[8:16], raw[16:]
    key, iv = evp_bytes_to_key(password, salt, md_name)
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    pt = dec.update(ct) + dec.finalize()
    pad = pt[-1]
    if not (1 <= pad <= 16) or pt[-pad:] != bytes([pad]) * pad:
        return None
    return pt[:-pad]

def printable_ratio(b: bytes) -> float:
    if not b:
        return 0.0
    ok = sum(1 for c in b if 32 <= c < 127 or c in (9, 10, 13))
    return ok / len(b)

def candidates_for(word: str):
    """The author's conventions: raw password, and sha256-hex of it (phases 2/3/3.1)."""
    yield word, 'raw'
    yield hashlib.sha256(word.encode()).hexdigest(), 'sha256hex'

def selftest(workdir: str) -> str:
    # (a) KNOWN-ANSWER: phase 3.2 blob + documented password -> Architect speech.
    vec = open(os.path.join(workdir, 'phase3.2.txt')).read()
    pw = b'250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c'
    md_hit = None
    for md_name in ('md5', 'sha256'):
        pt = decrypt(vec, pw, md_name)
        if pt and b'waiting for you' in pt:
            md_hit = md_name
    if md_hit is None:
        print('SELFTEST FAIL: known-answer vector did not decrypt'); sys.exit(1)
    # (b) PLANT-AND-RECOVER: random plaintext+password, encrypt, re-find via sweep path.
    import secrets
    from cryptography.hazmat.primitives import padding as cpad
    plain = b'planted:' + secrets.token_hex(8).encode()
    pwd = secrets.token_hex(6)
    salt = secrets.token_bytes(8)
    key, iv = evp_bytes_to_key(hashlib.sha256(pwd.encode()).hexdigest().encode(), salt, md_hit)
    padder = cpad.PKCS7(128).padder()
    data = padder.update(plain) + padder.finalize()
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    blob = base64.b64encode(b'Salted__' + salt + enc.update(data) + enc.finalize()).decode()
    found = False
    for word in ['decoy1', pwd, 'decoy2']:
        for cand, kind in candidates_for(word):
            pt = decrypt(blob, cand.encode(), md_hit)
            if pt == plain and word == pwd and kind == 'sha256hex':
                found = True
    if not found:
        print('SELFTEST FAIL: plant-and-recover missed'); sys.exit(1)
    print(f'SELFTEST OK (md={md_hit})')
    return md_hit

def main():
    if sys.argv[1] == '--selftest':
        selftest(sys.argv[2]); return
    if sys.argv[1] == '--try':
        blob = open(sys.argv[2]).read()
        pw = sys.argv[3]
        mds = ['md5', 'sha256']
        if '--md' in sys.argv:
            v = sys.argv[sys.argv.index('--md') + 1]
            mds = ['md5', 'sha256'] if v == 'both' else [v]
        for md_name in mds:
            pt = decrypt(blob, pw.encode(), md_name)
            if pt is not None:
                print(f'[{md_name}] padding-valid, printable={printable_ratio(pt):.2f}')
                print(pt[:400])
        return
    if sys.argv[1] == '--sweep':
        blob = open(sys.argv[2]).read()
        n = hits = 0
        for line in open(sys.argv[3]):
            word = line.rstrip('\n')
            if not word:
                continue
            for cand, kind in candidates_for(word):
                for md_name in ('md5', 'sha256'):
                    n += 1
                    pt = decrypt(blob, cand.encode(), md_name)
                    if pt is not None and printable_ratio(pt) >= 0.9:
                        hits += 1
                        print(f'HIT word={word!r} kind={kind} md={md_name}: {pt[:200]!r}')
        print(f'swept {n} derivations, {hits} hits')
        return
    print(__doc__)

if __name__ == '__main__':
    main()
