"""Round-27: regression-test published acceptance criteria against KNOWN-GENUINE
stage outputs of the solved GSMG chain. No decryption, no passwords: the inputs
are the certified plaintexts/strings already in this repo; the predicates are
verbatim re-implementations of AppleLamps/puzle solver/salphaseion_blind_eval.py
(_readable, _formats) pinned 2026-12-02 in data/applelamps/. The two-oracle
audit (witteveen_chain4_two_oracle_audit.py) accepts ONLY exact prize-address
ownership, so by construction it rejects every intermediate: noted, not run.
"""
import base64, binascii, gzip, hashlib, io, json, re, string, zlib, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

def _base58check(value: bytes) -> bool:
    try:
        number = 0
        for byte in value:
            number = number * 58 + BASE58.index(chr(byte))
    except ValueError:
        return False
    decoded = number.to_bytes((number.bit_length() + 7) // 8, "big") if number else b""
    decoded = b"\0" * (len(value) - len(value.lstrip(b"1"))) + decoded
    return len(decoded) >= 5 and hashlib.sha256(hashlib.sha256(decoded[:-4]).digest()).digest()[:4] == decoded[-4:]

def _readable(value: bytes):
    if len(value) < 16:
        return False, {"length": len(value)}
    try:
        text = value.decode("utf-8")
    except UnicodeDecodeError:
        return False, {"length": len(value), "utf8": False}
    printable = sum(c in string.printable or c.isspace() for c in text) / len(text)
    words = re.findall(r"[A-Za-z]{3,}", text)
    accepted = printable >= 0.95 and len(words) >= 3
    return accepted, {"length": len(value), "utf8": True,
                      "printable": round(printable, 4), "words3": len(words)}

def _formats(value: bytes, *, nested: bool = False):
    formats = []
    try:
        json.loads(value.decode("utf-8")); formats.append("JSON")
    except (UnicodeDecodeError, json.JSONDecodeError):
        pass
    try:
        if value[:2] == b"\x1f\x8b" and gzip.decompress(value) is not None:
            formats.append("gzip")
    except (OSError, EOFError):
        pass
    try:
        if len(value) >= 2 and zlib.decompress(value) is not None:
            formats.append("zlib")
    except zlib.error:
        pass
    try:
        with zipfile.ZipFile(io.BytesIO(value)) as archive:
            if archive.testzip() is None and archive.infolist():
                formats.append("ZIP")
    except (zipfile.BadZipFile, OSError):
        pass
    if value.startswith(b"\x89PNG\r\n\x1a\n"):
        formats.append("PNG?")
    if value.startswith(b"-----BEGIN ") and b"-----END " in value:
        formats.append("PEM")
    if value.startswith(b"Salted__") and len(value) >= 32 and (len(value) - 16) % 16 == 0:
        formats.append("nested-OpenSSL-envelope")  # structural check only
    if 26 <= len(value) <= 60 and _base58check(value):
        formats.append("Base58Check")
    if not nested:
        compact = b"".join(value.split())
        if len(compact) >= 24 and len(compact) % 2 == 0 and re.fullmatch(rb"[0-9A-Fa-f]+", compact):
            decoded = bytes.fromhex(compact.decode("ascii"))
            readable, _ = _readable(decoded)
            inner = _formats(decoded, nested=True)
            if readable or inner:
                formats.append("hex->" + (",".join(inner) if inner else "readable-text"))
        if len(compact) >= 24 and len(compact) % 4 == 0 and re.fullmatch(rb"[A-Za-z0-9+/]+={0,2}", compact):
            try:
                decoded = base64.b64decode(compact, validate=True)
                readable, _ = _readable(decoded)
                inner = _formats(decoded, nested=True)
                if readable or inner:
                    formats.append("Base64->" + (",".join(inner) if inner else "readable-text"))
            except (ValueError, binascii.Error):
                pass
    return formats

R = ROOT / "data/testnetbtc/reproduction/results"
cases = []
for name, path in [
    ("phase2_plaintext (genuine AES output)", R / "phase2_plaintext.bin"),
    ("phase3_plaintext (genuine AES output)", R / "phase3_plaintext.bin"),
    ("phase32_plaintext RAW (pre-EBCDIC-conversion)", R / "phase32_plaintext.bin"),
    ("phase32 speech (post-conversion, pre/with Beaufort layer)", R / "phase32_speech.txt"),
    ("chain1 (SalPhaseIon decrypt output)", R / "chain1.bin"),
    ("chain2 output", R / "chain2.bin"),
    ("chain4 output", R / "chain4.bin"),
    ("cosmic_output", R / "cosmic_output.bin"),
    ("dbbi.txt stream", R / "dbbi.txt"),
    ("faed.txt stream", R / "faed.txt"),
]:
    if path.exists():
        cases.append((name, path.read_bytes()))

# key stage STRINGS (what a solver had to recognize as the next input)
soup = (ROOT / "work/salphaseion-joined.txt").read_bytes().strip()
cases += [
    ("SalPhaseIon letter soup (joined a-i/markers stream)", soup),
    ("VIC 149-digit string", b"".join(c.encode() for c in open(ROOT / "data/testnetbtc/walkthrough/06_phase3_2_speech_and_vic.md").read().split() if c.isdigit() and len(c) > 60) or b"MISSING"),
]

print(f"{'case':58s} {'bytes':>7s}  readable  formats")
for name, data in cases:
    ok, m = _readable(data)
    fm = _formats(data)
    verdict = "ACCEPT" if (ok or fm) else "REJECT"
    print(f"{name[:58]:58s} {len(data):7d}  {str(ok):5s}  {fm if fm else '-'}   => {verdict}   {m}")
