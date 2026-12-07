#!/usr/bin/env python3
"""Round 70 Track D: Strictly disjoint OpenSSL cipher/KDF & binary-validator gap check.

Closes ONLY verified untested intersections:
  Gap D1: Untested OpenSSL 1.1.1 ciphers (Camellia-256/128-CBC, SEED-CBC, IDEA-CBC),
          PBKDF2-HMAC-SHA256 (10,000 iters on AES-256/128-CBC, Camellia-256-CBC),
          and sha256hex/sha256raw preimages under {AES-128/192-CBC, BF-CBC, DES-EDE3-CBC}
          across 30 core authenticated puzzle strings on p32_trailing, salph_inner, cosmic.
  Gap D2: Binary-capable validation (strict pad==16 on 80B ciphertexts, magic headers,
          and secp256k1 prize/better-half pubkey/hash160 slice checks) on local candidate
          files added after the 32,297-candidate binary check in tested.md L173.
"""

from __future__ import annotations

import base64
import glob
import hashlib
import os
import secrets
from pathlib import Path

from cryptography.hazmat.decrepit.ciphers import algorithms as decrepit_algorithms
from cryptography.hazmat.primitives import padding as sym_padding, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = Path(__file__).resolve().parents[1]
ENV_DIR = ROOT / "data/testnetbtc/reference/artifacts/envelopes"

PRIZE_PUB_UNCOMP = bytes.fromhex(
    "04f4d1bbd91e65e2a019566a17574e97dae908b784b388891848007e4f55d5a4"
    "649c73d25fc5ed8fd7227cab0be4e576c0c6404db5aa546286563e4be12bf33559"
)
PRIZE_HASH160 = hashlib.new("ripemd160", hashlib.sha256(PRIZE_PUB_UNCOMP).digest()).digest()
BETTER_HASH160 = bytes.fromhex("4bc468447fe1b048ad030a2f9a125478eabc4ed6")
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141

BASE58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"

CIPHER_SPECS = {
    "aes-256-cbc": (algorithms.AES, 32, 16),
    "aes-192-cbc": (algorithms.AES, 24, 16),
    "aes-128-cbc": (algorithms.AES, 16, 16),
    "camellia-256-cbc": (algorithms.Camellia, 32, 16),
    "camellia-128-cbc": (algorithms.Camellia, 16, 16),
    "seed-cbc": (decrepit_algorithms.SEED, 16, 16),
    "idea-cbc": (decrepit_algorithms.IDEA, 16, 8),
    "bf-cbc": (decrepit_algorithms.Blowfish, 16, 8),
    "des-ede3-cbc": (decrepit_algorithms.TripleDES, 24, 8),
}

CORE_STRINGS = [
    # 19 AppleLamps v67 core equivalents + 11 unrepresented core puzzle strings = 30
    "matrixsumlistenterlastwordsbeforearchichoicethispasswordmatrixsumlist",
    "jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple",
    "5K2byJMssxFKuTgnk9YQjpBz5FhkwwF2LaZoAyTus8HjGEpz8AT",
    "yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised",
    "yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyang",
    "yellowblueprimes",
    "matrixsumlist",
    "lastwordsbeforearchichoice",
    "yinyang",
    "wewontgiveawaythepassword",
    "itsinfrontofyoureyesbutyourenotseeingit",
    "verylaststepisatruegiveawaypromised",
    "thispassword",
    "enter",
    "shabefourfirsthintisyourlastcommand",
    "shabefanstoo",
    "HASHTHETEXT",
    "salvation",
    "theflowerblossomsthroughwhatseemstobeaconcretesurface",
    "causality",
    "thematrixhasyou",
    "theseedisplanted",
    "gsmg.io/theseedisplanted",
    "GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe",
    "SalPhaseIon",
    "Cosmic Duality",
    "SalPhaseIonCosmicDuality",
    "incaseyoumanagetocrackthistheprivatekeysbelongtohalfandbetterhalfandtheyalsoneedfundstolive",
    "difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea",
    "BTCSEED",
]


def load_envelope(path: Path) -> tuple[bytes, bytes, str]:
    raw = base64.b64decode("".join(path.read_text().split()), validate=True)
    assert raw.startswith(b"Salted__") and len(raw) >= 32
    return raw[8:16], raw[16:], hashlib.sha256(raw).hexdigest()


def evp_bytes_to_key(password: bytes, salt: bytes, md_name: str, key_len: int, iv_len: int) -> tuple[bytes, bytes]:
    md = getattr(hashlib, md_name)
    d = b""
    prev = b""
    while len(d) < key_len + iv_len:
        prev = md(prev + password + salt).digest()
        d += prev
    return d[:key_len], d[key_len : key_len + iv_len]


def pbkdf2_key_iv(password: bytes, salt: bytes, key_len: int, iv_len: int, iters: int = 10000) -> tuple[bytes, bytes]:
    dk = hashlib.pbkdf2_hmac("sha256", password, salt, iters, key_len + iv_len)
    return dk[:key_len], dk[key_len:]


def decrypt_cbc(salt: bytes, ct: bytes, password: bytes, cipher_id: str, kdf: str) -> tuple[bytes, int] | None:
    alg_cls, key_len, blk = CIPHER_SPECS[cipher_id]
    if len(ct) % blk:
        return None
    if kdf in ("md5", "sha256"):
        key, iv = evp_bytes_to_key(password, salt, kdf, key_len, blk)
    elif kdf == "pbkdf2-10k":
        key, iv = pbkdf2_key_iv(password, salt, key_len, blk, 10000)
    else:
        raise ValueError(kdf)
    dec = Cipher(alg_cls(key), modes.CBC(iv)).decryptor()
    pt = dec.update(ct) + dec.finalize()
    pad = pt[-1]
    if not (1 <= pad <= blk) or pt[-pad:] != bytes([pad]) * pad:
        return None
    return pt[:-pad], pad


def b58check_ok(val: bytes) -> bool:
    try:
        num = 0
        for ch in val.decode("ascii"):
            num = num * 58 + BASE58.index(ch)
    except Exception:
        return False
    raw = num.to_bytes((num.bit_length() + 7) // 8, "big") if num else b""
    raw = b"\x00" * (len(val) - len(val.lstrip(b"1"))) + raw
    return len(raw) >= 5 and hashlib.sha256(hashlib.sha256(raw[:-4]).digest()).digest()[:4] == raw[-4:]


def hash160_of_scalar(scalar_bytes: bytes) -> tuple[bytes, bytes] | None:
    k = int.from_bytes(scalar_bytes, "big")
    if not (1 <= k < SECP256K1_N):
        return None
    priv = ec.derive_private_key(k, ec.SECP256K1())
    pub = priv.public_key()
    h_comp = hashlib.new(
        "ripemd160",
        hashlib.sha256(pub.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint)).digest(),
    ).digest()
    h_uncomp = hashlib.new(
        "ripemd160",
        hashlib.sha256(pub.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint)).digest(),
    ).digest()
    return h_comp, h_uncomp


def check_payload(pt: bytes, pad: int, check_printable: bool = True) -> list[str]:
    reasons: list[str] = []
    if len(pt) >= 16:
        pr = sum(1 for c in pt if 32 <= c < 127 or c in (9, 10, 13)) / len(pt)
        if check_printable and pr >= 0.85:
            reasons.append(f"printable={pr:.2f}")
    if pad == 16:
        reasons.append("pad==16")
    for prefix in (b"Salted__", b"gsmg.io", b"http://", b"https://"):
        if prefix in pt:
            reasons.append(f"magic:{prefix.decode()}")
    stripped = pt.strip()
    if 51 <= len(stripped) <= 52 and b58check_ok(stripped):
        reasons.append("valid_wif")
    if len(pt) >= 32:
        slices = [pt[0:32], pt[-32:]]
        if len(pt) >= 64:
            slices.append(pt[32:64])
        for idx, sl in enumerate(slices):
            hs = hash160_of_scalar(sl)
            if hs is not None:
                hc, hu = hs
                if hc == PRIZE_HASH160 or hu == PRIZE_HASH160:
                    reasons.append(f"PRIZE_KEY_SLICE_{idx}")
                if hc == BETTER_HASH160 or hu == BETTER_HASH160:
                    reasons.append(f"BETTER_KEY_SLICE_{idx}")
    return reasons


def run_selftests() -> None:
    # 1. Phase 3.2 KAT
    salt, ct, env_sha = load_envelope(ENV_DIR / "phase32.b64.txt")
    assert salt.hex() == "eefc4c5befc1656a"
    pw = b"250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c"
    res = decrypt_cbc(salt, ct, pw, "aes-256-cbc", "sha256")
    assert res is not None and b"waiting for you" in res[0], "KAT phase32 failed"

    # 2. Plant-and-recover Camellia-256-CBC (64B binary -> pad==16) & PBKDF2-10k (64B binary)
    binary64 = b"\x00\xff" + secrets.token_bytes(62)
    padder = sym_padding.PKCS7(128).padder()
    padded = padder.update(binary64) + padder.finalize()
    for cid, kdf in [("camellia-256-cbc", "sha256"), ("aes-256-cbc", "pbkdf2-10k")]:
        alg_cls, kl, blk = CIPHER_SPECS[cid]
        slt = secrets.token_bytes(8)
        pwd = b"selftest_pw"
        key, iv = (
            evp_bytes_to_key(pwd, slt, "sha256", kl, blk)
            if kdf == "sha256"
            else pbkdf2_key_iv(pwd, slt, kl, blk, 10000)
        )
        enc = Cipher(alg_cls(key), modes.CBC(iv)).encryptor()
        ctxt = enc.update(padded) + enc.finalize()
        out = decrypt_cbc(slt, ctxt, pwd, cid, kdf)
        assert out is not None and out[0] == binary64 and out[1] == 16, f"Plant failed {cid}/{kdf}"

    # 3. secp256k1 k=1 known address verification
    hc, hu = hash160_of_scalar((1).to_bytes(32, "big"))
    assert hc.hex() == "751e76e8199196d454941c45d1b3a323f1433bd6", "secp256k1 comp k=1 mismatch"
    assert hu.hex() == "91b24bf9f5288532960ac687abb035127b1d28a5", "secp256k1 uncomp k=1 mismatch"
    print("SELFTEST OK: phase32 KAT, Camellia-256-CBC 64B plant, PBKDF2-10k 64B plant, secp256k1 k=1.")


def main() -> None:
    run_selftests()

    envelopes = {}
    for name, fn, exp_salt in [
        ("p32_trailing", "p32_trailing.b64.txt", "b45a5e3d827593ca"),
        ("salph_inner", "salph_inner.b64.txt", "3ab585348552415d"),
        ("cosmic", "cosmic.b64.txt", "2d3f6fe06dc950e6"),
    ]:
        salt, ct, h = load_envelope(ENV_DIR / fn)
        assert salt.hex() == exp_salt, f"{name} salt mismatch"
        envelopes[name] = (salt, ct)
        print(f"Loaded {name}: ct={len(ct)}B salt={salt.hex()} sha256={h[:16]}...")

    # Gap D1
    assert len(CORE_STRINGS) == 30
    preimages: list[tuple[str, str, bytes]] = []
    for idx, s in enumerate(CORE_STRINGS):
        b = s.encode("utf-8")
        digest = hashlib.sha256(b).digest()
        preimages.append((f"S{idx:02d}_raw", s[:32], b))
        preimages.append((f"S{idx:02d}_sha256hex", s[:32], digest.hex().encode("ascii")))
        preimages.append((f"S{idx:02d}_sha256raw", s[:32], digest))

    d1_trials = 0
    d1_pads = 0
    d1_hits = []

    # D1a: Camellia/SEED/IDEA x EVP-{sha256, md5} x 90 preimages x 3 envelopes = 2,160
    for cid in ("camellia-256-cbc", "camellia-128-cbc", "seed-cbc", "idea-cbc"):
        for kdf in ("sha256", "md5"):
            for env_name, (salt, ct) in envelopes.items():
                for tag, label, pw in preimages:
                    d1_trials += 1
                    res = decrypt_cbc(salt, ct, pw, cid, kdf)
                    if res is not None:
                        d1_pads += 1
                        reasons = check_payload(res[0], res[1], check_printable=True)
                        if reasons:
                            d1_hits.append((env_name, cid, kdf, tag, label, res[1], reasons))

    # D1b: PBKDF2-10k x {aes-256-cbc, aes-128-cbc, camellia-256-cbc} x 90 preimages x 3 = 810
    for cid in ("aes-256-cbc", "aes-128-cbc", "camellia-256-cbc"):
        for env_name, (salt, ct) in envelopes.items():
            for tag, label, pw in preimages:
                d1_trials += 1
                res = decrypt_cbc(salt, ct, pw, cid, "pbkdf2-10k")
                if res is not None:
                    d1_pads += 1
                    reasons = check_payload(res[0], res[1], check_printable=True)
                    if reasons:
                        d1_hits.append((env_name, cid, "pbkdf2-10k", tag, label, res[1], reasons))

    # D1c: sha256hex & sha256raw (60 preimages) x {aes-128-cbc, aes-192-cbc, bf-cbc, des-ede3-cbc} x {sha256, md5} x 3 = 1,440
    hash_preimages = [p for p in preimages if not p[0].endswith("_raw")]
    for cid in ("aes-128-cbc", "aes-192-cbc", "bf-cbc", "des-ede3-cbc"):
        for kdf in ("sha256", "md5"):
            for env_name, (salt, ct) in envelopes.items():
                for tag, label, pw in hash_preimages:
                    d1_trials += 1
                    res = decrypt_cbc(salt, ct, pw, cid, kdf)
                    if res is not None:
                        d1_pads += 1
                        reasons = check_payload(res[0], res[1], check_printable=True)
                        if reasons:
                            d1_hits.append((env_name, cid, kdf, tag, label, res[1], reasons))

    print(f"\nGAP D1 SUMMARY: trials={d1_trials}, valid_padding={d1_pads}, hits={len(d1_hits)}")
    for h in d1_hits:
        print("  D1 HIT:", h)

    # Gap D2: Disjoint candidates added after Dec 1 11:00 (22-file 32,297 binary sweep)
    all_files = sorted(glob.glob(str(ROOT / "work/cands*.txt")) + glob.glob(str(ROOT / "tools/cands*.txt")))
    early_set = set()
    late_set = set()
    # Partition by mtime < vs >= Dec 1 11:00 (cands_selfhash.txt is Dec 1 11:14, cands_tcio is Dec 1 11:19)
    # Use cands_grid14sums.txt? Wait: check exact boundary count
    early_files = []
    late_files = []
    cutoff_names = {
        "cands1.txt", "cands2.txt", "cands3.txt", "cands4.txt", "cands479.txt",
        "cands_91bytes.txt", "cands_addendum.txt", "cands_dbbisums.txt", "cands_disc29.txt",
        "cands_fresco.txt", "cands_fresco2.txt", "cands_frescoquote.txt", "cands_iobits.txt",
        "cands_movingforward.txt", "cands_primeconsumer.txt", "cands_primeselect.txt",
        "cands_typos.txt", "cands_zeitgeist.txt",
    }
    for f in all_files:
        bn = os.path.basename(f)
        lines = [ln.rstrip("\r\n") for ln in open(f, errors="ignore") if ln.rstrip("\r\n")]
        if bn in cutoff_names:
            early_files.append(bn)
            early_set.update(lines)
        else:
            late_files.append(bn)
            late_set.update(lines)

    disjoint_late = sorted(late_set - early_set)
    print(
        f"\nGAP D2 CANDIDATES: early_files={len(early_files)} ({len(early_set)} uniq), "
        f"late_files={len(late_files)}, disjoint_late={len(disjoint_late)} uniq"
    )

    d2_trials = 0
    d2_pads = 0
    d2_hits = []
    target_80 = [("p32_trailing", *envelopes["p32_trailing"]), ("salph_inner", *envelopes["salph_inner"])]
    for s in disjoint_late:
        b = s.encode("utf-8", "ignore")
        h = hashlib.sha256(b).hexdigest().encode("ascii")
        for form_name, pw in (("raw", b), ("sha256hex", h)):
            for kdf in ("sha256", "md5"):
                for env_name, salt, ct in target_80:
                    d2_trials += 1
                    res = decrypt_cbc(salt, ct, pw, "aes-256-cbc", kdf)
                    if res is not None:
                        d2_pads += 1
                        reasons = check_payload(res[0], res[1], check_printable=False)
                        if reasons:
                            d2_hits.append((env_name, kdf, form_name, s[:60], res[1], reasons))

    print(f"GAP D2 SUMMARY: trials={d2_trials}, valid_padding={d2_pads}, binary/magic/key hits={len(d2_hits)}")
    for h in d2_hits:
        print("  D2 HIT:", h)


if __name__ == "__main__":
    main()
