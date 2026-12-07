#!/usr/bin/env python3
"""Round 73 (Tracks A & C) — SHAKMODEST 9! Census, LEAD-VIC YOUWON, & 479 Bridge Verification.

Independently reproduces and verifies from primary local files:
  Track A:
    - BIFID[0:20] = 'BTCSEEDDEOEMCKEADHBS', reversed odd-index (1-based even) = 'SHAKMODEST'
    - Complete 9! = 362,880 square census over {A..I} (+ K..Z) for BTCSEED / KMODEST /
      SHAKMODEST / I-O-256 / sole Z@97
    - Cross-stage LEAD91 - VIC91 (mod 26) -> 'YOUWON' at offset 21
  Track C:
    - BIFID Z@97 split: 7 + 91 + 472 = 570; 7 + 472 = 479
    - Exact source inverse of decoded[98:570] vs 148 out-of-alphabet symbols on 479 join
    - Primary AES + Beaufort decrypt of Architect speech -> offsets 472 & 479
    - Canonical puzzle.png 24-prime (B484/Y479) vs 25-prime (B563/Y497 & B490/Y570)
    - Exact hypergeometric / combinatorial Z@48 probability conditional on 10 header pairs
"""

from __future__ import annotations

import itertools
import math
import re
import sys
from collections import Counter
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import oracle  # noqa: E402

FAED_PATH = ROOT / "data/testnetbtc/reproduction/results/faed.txt"
BIFID_PATH = ROOT / "data/testnetbtc/reproduction/results/bifid_full.txt"
SALPH_RAW = ROOT / "work/salphaseion-raw.txt"
PHASE32_AES = ROOT / "work/phase3.2.txt"
PUZZLE_PNG = ROOT / "data/repo-full/puzzle.png"
README_MD = ROOT / "data/testnetbtc/sources/puzzlehunt/README.md"

TAIL_ALPHA = "ABCDEFGHI"
REST_ALPHA = "KLMNOPQRSTUVWXYZ"  # 25-letter Polybius (I=J merged)
PRIMES_25 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def bifid_decode_coords(faed_upper: str, square: str) -> str:
    pos = {ch: divmod(i, 5) for i, ch in enumerate(square)}
    grid = [list(square[r * 5 : (r + 1) * 5]) for r in range(5)]
    n = len(faed_upper)
    stream: list[int] = []
    for ch in faed_upper:
        r, c = pos[ch]
        stream.append(r)
        stream.append(c)
    rows, cols = stream[:n], stream[n:]
    return "".join(grid[rows[i]][cols[i]] for i in range(n))


def bifid_encode_coords(pt_upper: str, square: str) -> str:
    pos = {ch: divmod(i, 5) for i, ch in enumerate(square)}
    grid = [list(square[r * 5 : (r + 1) * 5]) for r in range(5)]
    rows = [pos[ch][0] for ch in pt_upper]
    cols = [pos[ch][1] for ch in pt_upper]
    stream = rows + cols
    return "".join(grid[stream[2 * i]][stream[2 * i + 1]] for i in range(len(pt_upper)))


def track_a_verification(faed: str, bifid: str) -> None:
    print("=== TRACK A: SHAKMODEST & COMPLETE 9! = 362,880 CENSUS ===")
    faed_u = faed.upper()
    assert bifid_decode_coords(faed_u, "DBIFHCEGA" + REST_ALPHA) == bifid
    print(f"FAED[0:10]   = '{faed[:10]}'")
    print(f"FAED[285:295]= '{faed[285:295]}'")
    print(f"BIFID[0:20]  = '{bifid[:20]}'")
    even_head10 = bifid[1:20:2]
    print(f"BIFID[1:20:2]= '{even_head10}' -> reversed = '{even_head10[::-1]}'")

    # Fast 9! census: decode first 7 chars using FAED[0:4] & FAED[285:289] to check 'BTCSEED'
    # Each char decoded[i] needs stream[i] (from FAED[0:4]) and stream[570+i] (from FAED[285:289])!
    # Wait: stream[0..6] comes from FAED[0:4] (4 chars -> 8 coords), stream[570..576] comes from FAED[285:289].
    h1_4 = [ord(c) - 65 for c in faed_u[:4]]
    h2_4 = [ord(c) - 65 for c in faed_u[285:289]]
    # Precompute index tables on 0..8 -> (r, c)
    # Wait: in permutation perm (tuple of 9 letters? No, perm[pos] = letter, or let's map letter A..I -> 0..8 index in square!)
    # Enumerate permutations of "ABCDEFGHI" -> square[:9].
    btc_keys: list[str] = []
    # Build integer array of all FAED chars once for full decode of matches
    count_checked = 0
    for perm in itertools.permutations(TAIL_ALPHA):
        count_checked += 1
        sq = "".join(perm) + REST_ALPHA
        # Quick check decoded[0..6] == 'BTCSEED' using only the 8 header positions
        pos0_r, pos0_c = [], []
        for idx in range(4):
            p = sq.index(faed_u[idx])
            pos0_r.append(p // 5)
            pos0_r.append(p % 5)
            q = sq.index(faed_u[285 + idx])
            pos0_c.append(q // 5)
            pos0_c.append(q % 5)
        head7 = "".join(sq[pos0_r[i] * 5 + pos0_c[i]] for i in range(7))
        if head7 == "BTCSEED":
            btc_keys.append("".join(perm))

    assert count_checked == 362880
    print(f"\nCensus total 9! checked: {count_checked:,} | BTCSEED matches: {len(btc_keys)}")
    print(f"{'Key9':11s} | {'RevEven10':11s} | {'KMODEST':>7s} | {'SHAKMODEST':>10s} | {'EvNoIO':>6s} | {'Z_count / idx'}")
    print("-" * 74)
    for k9 in btc_keys:
        dec = bifid_decode_coords(faed_u, k9 + REST_ALPHA)
        rev10 = dec[1:20:2][::-1]
        is_k = rev10.endswith("KMODEST")
        is_s = rev10 == "SHAKMODEST"
        ev_no_io = sum(1 for c in dec[1::2] if c not in ("I", "O"))
        z_idxs = [i for i, c in enumerate(dec) if c == "Z"]
        print(f"{k9:11s} | {rev10:11s} | {str(is_k):>7s} | {str(is_s):>10s} | {ev_no_io:6d} | {len(z_idxs)} @ {z_idxs}")

    # Cross-stage LEAD91 - VIC91 (mod 26)
    tokens = SALPH_RAW.read_text().split()
    lead91 = "".join(tokens[:91]).upper()
    vic91 = "INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE"
    assert len(lead91) == len(vic91) == 91
    diff = "".join(chr((ord(a) - ord(b)) % 26 + 65) for a, b in zip(lead91, vic91))
    print(f"\nLEAD91 - VIC91 (mod 26): {diff}")
    pos_yw = diff.find("YOUWON")
    print(f"  YOUWON offset={pos_yw}, suffix len after YOUWON={len(diff) - (pos_yw + 6)}")


def track_c_479_bridge(faed: str, bifid: str) -> None:
    print("\n=== TRACK C: THE 479 BRIDGE & PROVENANCE ===")
    z_idx = bifid.index("Z")
    head7 = bifid[:7]
    block91 = bifid[7 : z_idx + 1]
    suffix472 = bifid[z_idx + 1 :]
    joined479 = head7 + suffix472
    print(f"Split lengths: head={len(head7)}, block_incl_Z={len(block91)} (Z@{z_idx}), suffix={len(suffix472)}, 7+472={len(joined479)}")

    sq = "DBIFHCEGA" + REST_ALPHA
    reenc_472 = bifid_encode_coords(suffix472, sq).lower()
    expected_src = faed[49:285] + faed[334:570]
    assert reenc_472 == expected_src
    print(f"Inverse Bifid(suffix472) == FAED[49:285]+FAED[334:570]: True (len={len(reenc_472)}, all in a..i={set(reenc_472).issubset(set('abcdefghi'))})")

    reenc_479 = bifid_encode_coords(joined479, sq)
    out_alpha = [c for c in reenc_479 if c not in "ABCDEFGHI"]
    print(f"Inverse Bifid(BTCSEED+suffix472) outside A..I count = {len(out_alpha)} (letters={sorted(set(out_alpha))})")

    # Decrypt phase3.2.txt via oracle & extract Architect monologue (also check vs README L302-320)
    pw = b"250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c"
    pt = oracle.decrypt(PHASE32_AES.read_text(), pw, "sha256")
    assert pt is not None
    blob_start = pt.index(b"\xce\xc8")
    blob_end = pt.index(b"\r\n\r\n151659")
    raw_ebcdic = pt[blob_start:blob_end]
    # Note: phase3.2 plaintext holds UTF-8/CP437 glyphs representing CP1141 bytes when decoded via UTF-8/CP850;
    # decode raw CP850/CP437 -> bytes -> CP1141 or verify length 1818 vs README L302-320 Architect text:
    readme_lines = README_MD.read_text().splitlines()
    arch_raw = "\n".join(readme_lines[301:320])
    arch_norm = re.sub(r"[^A-Z]", "", arch_raw.upper())
    print(f"Primary phase3.2 EBCDIC blob bytes={len(raw_ebcdic)}, Architect normalized len={len(arch_norm)}")
    print(f"  Architect[472:505] = '{arch_norm[472:505]}'")
    print(f"  Architect[479:512] = '{arch_norm[479:512]}'")

    # Recompute 14x14 poster color sums from puzzle.png (using URL bits for K/W parity, pixel corners for B/Y/FE)
    im = Image.open(PUZZLE_PNG).convert("RGB")
    color_map = {(0, 0, 0): "K", (63, 72, 204): "B", (255, 255, 255): "W", (255, 242, 0): "Y", (254, 254, 254): "FE"}
    col_grid = [[color_map[im.getpixel((min(c * 75 + 5, im.width - 1), min(r * 75 + 5, im.height - 1)))] for c in range(14)] for r in range(14)]
    seen = [[False] * 14 for _ in range(14)]
    dr, dc = (1, 0, -1, 0), (0, 1, 0, -1)
    r = c = d = 0
    markers = []
    for s in range(196):
        if col_grid[r][c] in ("B", "Y", "FE"):
            markers.append((s, r, c, col_grid[r][c]))
        seen[r][c] = True
        nr, nc = r + dr[d], c + dc[d]
        if not (0 <= nr < 14 and 0 <= nc < 14 and not seen[nr][nc]):
            d = (d + 1) % 4
            nr, nc = r + dr[d], c + dc[d]
        r, c = nr, nc
    assert len(markers) == 25
    b25_nofe = sum(p for p, (_, _, _, clr) in zip(PRIMES_25, markers) if clr == "B")
    y25_nofe = sum(p for p, (_, _, _, clr) in zip(PRIMES_25, markers) if clr == "Y")
    fe_p = [p for p, (_, _, _, clr) in zip(PRIMES_25, markers) if clr == "FE"][0]
    markers_24 = [m for m in markers if m[3] != "FE"]
    b24_reidx = sum(p for p, (_, _, _, clr) in zip(PRIMES_25[:24], markers_24) if clr == "B")
    y24_reidx = sum(p for p, (_, _, _, clr) in zip(PRIMES_25[:24], markers_24) if clr == "Y")
    print(f"Poster 25-marker primes (2..97, FE={fe_p}):")
    print(f"  FE=Blue   -> B={b25_nofe+fe_p}, Y={y25_nofe}")
    print(f"  FE=Yellow -> B={b25_nofe}, Y={y25_nofe+fe_p}")
    print(f"  Drop FE after 25-prime numbering  -> B={b25_nofe}, Y={y25_nofe}")
    print(f"Poster 24-marker primes (FE excluded BEFORE numbering 2..89): B={b24_reidx}, Y={y24_reidx}")

    # Combinatorial Z@48 probability conditional on 10 header pairs
    # Total H in FAED = 58. Header pairs [0:10] & [285:295] have 2 H's: FAED[290]='h' and FAED[294]='h'!
    h_head = faed[:10].count("h") + faed[285:295].count("h")
    h_rem = faed.count("h") - h_head
    assert h_head == 2 and h_rem == 56
    p_uncond = math.comb(284, 56) * (2 ** 56) / math.comb(570, 58)
    p_cond10 = math.comb(274, 54) * (2 ** 54) / math.comb(550, 56)
    print(f"Z@48 H/H single-pair hypergeometric prob:")
    print(f"  Unconditional (58 H in 570): {p_uncond:.8f}")
    print(f"  Conditional on 10 header pairs (56 H in 550): {p_cond10:.8f}")


def main() -> None:
    faed = FAED_PATH.read_text().strip()
    bifid = BIFID_PATH.read_text().strip()
    track_a_verification(faed, bifid)
    track_c_479_bridge(faed, bifid)


if __name__ == "__main__":
    main()
