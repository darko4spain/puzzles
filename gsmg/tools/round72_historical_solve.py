#!/usr/bin/env python3
"""Round 72 (Tracks C & E) — 2023 Literal Operations & Curated Historical Solve Attempt.

Strictly restricted to 2023 artifacts (pre-BTCSEED, pre-1225=35^2):
  1. Operation Family 1: PT #8000 ('primes... zeroed out') + puzzlehunt/README L390
     CyberChef recipe (a..i,o -> 1..9,0 -> To_Base(16) -> From_Hex) on DBBI & FAED.
  2. Operation Family 2: 14x14 poster ('puzzle.png') binary & 25-prime row/col sum
     indexing into DBBI, payload60, FAED, and the decrypted Architect speech.
  3. Operation Family 3 (Track E): Strict small (<60) literal candidate set tested
     via tools/oracle.py (raw + sha256hex, sha256 + md5 EVP) against p32_trailing,
     salph_inner, and cosmic.
"""

from __future__ import annotations

import hashlib
import math
import re
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import oracle  # noqa: E402

PUZZLE_PNG = ROOT / "data/repo-full/puzzle.png"
SALPH_RAW = ROOT / "work/salphaseion-raw.txt"
P32_PATH = ROOT / "work/phase32-trailing-blob.txt"
SALPH_BLOB = ROOT / "work/salphaseion-blob.txt"
COSMIC_BLOB = ROOT / "work/cosmic-duality.txt"
PHASE32_AES = ROOT / "work/phase3.2.txt"

PRIMES_25 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def extract_dbbi_and_faed() -> tuple[str, str]:
    tokens = SALPH_RAW.read_text().split()
    # In salphaseion-raw: DBBI is first 91 tokens, then 104 a/b bits, then 570 FAED tokens
    dbbi = "".join(tokens[:91])
    bits_104 = "".join(tokens[91 : 91 + 104])
    decoded_104 = "".join(
        chr(int(bits_104[i : i + 8].replace("a", "0").replace("b", "1"), 2))
        for i in range(0, 104, 8)
    )
    assert decoded_104 == "matrixsumlist"
    faed = "".join(tokens[91 + 104 : 91 + 104 + 570])
    assert len(dbbi) == 91 and len(faed) == 570
    return dbbi, faed


def extract_poster_14x14() -> tuple[list[list[int]], list[list[str]], list[tuple[int, int]]]:
    """Read URL binary matrix from gsmg.io/theseedisplanted & marker colors from puzzle.png."""
    # Exact 14x14 URL bit matrix (puzzlehunt/README.md L38-51; unaffected by white rabbit art overlay)
    url_bits = "".join(f"{b:08b}" for b in b"gsmg.io/theseedisplanted") + "0000"
    im = Image.open(PUZZLE_PNG).convert("RGB")
    bin_grid = [[0] * 14 for _ in range(14)]
    col_grid = [[""] * 14 for _ in range(14)]
    color_map = {
        (0, 0, 0): "K",
        (63, 72, 204): "B",
        (255, 255, 255): "W",
        (255, 242, 0): "Y",
        (254, 254, 254): "FE",
    }
    for r in range(14):
        for c in range(14):
            rgb = im.getpixel((min(c * 75 + 5, im.width - 1), min(r * 75 + 5, im.height - 1)))
            col_grid[r][c] = color_map[rgb]

    # Counter-clockwise spiral starting (0,0) moving down first
    spiral: list[tuple[int, int]] = []
    seen = [[False] * 14 for _ in range(14)]
    dr, dc = (1, 0, -1, 0), (0, 1, 0, -1)
    r = c = d = 0
    for idx in range(196):
        spiral.append((r, c))
        bin_grid[r][c] = int(url_bits[idx])
        seen[r][c] = True
        nr, nc = r + dr[d], c + dc[d]
        if not (0 <= nr < 14 and 0 <= nc < 14 and not seen[nr][nc]):
            d = (d + 1) % 4
            nr, nc = r + dr[d], c + dc[d]
        r, c = nr, nc
    return bin_grid, col_grid, spiral


def get_architect_speech() -> str:
    """Read the verified Architect speech lines 302-320 from puzzlehunt/README.md (2021)."""
    readme = (ROOT / "data/testnetbtc/sources/puzzlehunt/README.md").read_text(encoding="utf-8")
    lines = readme.splitlines()
    # Lines 302..320 (0-based 301..320) hold the Beaufort plaintext speech
    return "\n".join(lines[301:320])


def to_base16_ascii(digit_str: str, base: int = 10) -> tuple[str, float, str]:
    if not digit_str:
        return "", 0.0, ""
    val = int(digit_str, base)
    hx = hex(val)[2:]
    if len(hx) % 2:
        hx = "0" + hx
    raw = bytes.fromhex(hx)
    pr = oracle.printable_ratio(raw)
    preview = "".join(chr(b) if 32 <= b < 127 else "." for b in raw[:48])
    return hx[:36], pr, preview


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, int(math.isqrt(n)) + 1):
        if n % d == 0:
            return False
    return True


def run_family_1(dbbi: str, faed: str) -> None:
    print("=== OPERATION FAMILY 1: PT #8000 ('ZEROED OUT') + README L390 CYBERCHEF ===")
    # Extract DBBI prime slots (23 markers: 15 'b' + 8 'be' -> 31 chars, leaving 60 ordinary)
    p23 = PRIMES_25[:23]
    # Reconstruct 60 non-marker letters + zero markers at prime boundaries
    marker_pos = {p - 1 for p in p23}
    # Variant A: Replace literal 1-based prime positions (2,3,5..89) with '0'
    dbbi_p1_zero = "".join("0" if is_prime(i + 1) else str(ord(ch) - 96) for i, ch in enumerate(dbbi))
    # Variant B: Replace literal 0-based prime indices with '0'
    dbbi_p0_zero = "".join("0" if is_prime(i) else str(ord(ch) - 96) for i, ch in enumerate(dbbi))
    # Variant C: Replace all 'b' in DBBI with '0'
    dbbi_b_zero = "".join("0" if ch == "b" else str(ord(ch) - 96) for ch in dbbi)
    # Variant D: Strip 'b' completely -> only digits for remaining letters
    dbbi_b_strip = "".join(str(ord(ch) - 96) for ch in dbbi if ch != "b")
    # Variant E: Strip only the 23 prime markers (15 b + 8 be = payload60) or zero each marker to '0'
    # Locate the 23 marker spans cleanly by parsing spiral primes 2..83
    dbbi_m_zero_chars = []
    idx = 0
    # Parse greedy using exact 23 prime positions in spiral: Wait — DBBI is length 91, with 'b'/'be' at positions
    # Wait: let's reproduce exact DBBI prime-slot parse from round71/round63 logic:
    # Each marker sits BEFORE/AT spiral prime p? Let's locate the actual 23 b/be slots dynamically:
    # Spiral s = 8k + 7 -> URL bit positions; primes 2..83 wait: DBBI slots mark the 23 primes by color!
    # Wait: in DBBI: 15 single 'b' (Blue) + 8 'be' (Yellow) = 31 marker chars + 60 ordinary chars = 91 chars.
    # Variant E1: Drop all 'b'/'e' markers using known ordinary payload positions? Let's do both literal char ops & prime-pos ops:
    faed_p1_zero = "".join("0" if is_prime(i + 1) else str(ord(ch) - 96) for i, ch in enumerate(faed))
    faed_p1_drop = "".join(str(ord(ch) - 96) for i, ch in enumerate(faed) if not is_prime(i + 1))
    faed_b_zero = "".join("0" if ch == "b" else str(ord(ch) - 96) for ch in faed)
    faed_g_zero = "".join("0" if ch == "g" else str(ord(ch) - 96) for ch in faed)

    cases = [
        ("DBBI raw a-i->1-9 (b10->16)", "".join(str(ord(c) - 96) for c in dbbi), 10),
        ("DBBI 1-based primes -> 0 (b10->16)", dbbi_p1_zero, 10),
        ("DBBI 0-based primes -> 0 (b10->16)", dbbi_p0_zero, 10),
        ("DBBI all 'b' -> 0 (b10->16)", dbbi_b_zero, 10),
        ("DBBI strip 'b' (b10->16)", dbbi_b_strip, 10),
        ("DBBI base-9 a-i->0-8 (b9->16)", "".join(str(ord(c) - 97) for c in dbbi), 9),
        ("FAED raw a-i->1-9 (b10->16)", "".join(str(ord(c) - 96) for c in faed), 10),
        ("FAED 1-based primes -> 0 (b10->16)", faed_p1_zero, 10),
        ("FAED drop 1-based primes (b10->16)", faed_p1_drop, 10),
        ("FAED 'b' -> 0 (b10->16)", faed_b_zero, 10),
        ("FAED 'g' -> 0 (b10->16)", faed_g_zero, 10),
    ]
    for label, digits, base in cases:
        hx, pr, prev = to_base16_ascii(digits, base)
        print(f"  {label:36s} | len={len(digits):3d} | print={pr:.2f} | ascii='{prev[:32]}' | hex={hx[:24]}")


def run_family_2(dbbi: str, faed: str) -> dict[str, str]:
    print("\n=== OPERATION FAMILY 2: POSTER 14x14 + 25 PRIMES + MATRIX SUM LIST ===")
    bin_grid, col_grid, spiral = extract_poster_14x14()
    rs_bin = [sum(row) for row in bin_grid]
    cs_bin = [sum(bin_grid[r][c] for r in range(14)) for c in range(14)]
    print(f"  rs_bin = {rs_bin}")
    print(f"  cs_bin = {cs_bin}")

    # Assign 25 primes to colored markers in spiral order (s = 8k + 7? Check every non-K/W cell in spiral!)
    markers = [(idx, r, c, col_grid[r][c]) for idx, (r, c) in enumerate(spiral) if col_grid[r][c] in ("B", "Y", "FE")]
    assert len(markers) == 25, f"Expected 25 markers, got {len(markers)}"
    prime_grid_blue = [[0] * 14 for _ in range(14)]
    prime_grid_yel = [[0] * 14 for _ in range(14)]
    blue_primes, yel_primes = [], []
    for p, (s_idx, r, c, clr) in zip(PRIMES_25, markers):
        if clr == "B":
            prime_grid_blue[r][c] = p
            prime_grid_yel[r][c] = p
            blue_primes.append(p)
        elif clr == "Y":
            prime_grid_blue[r][c] = p
            prime_grid_yel[r][c] = p
            yel_primes.append(p)
        else:  # FE: Blue under FE=Blue, Yellow under FE=Yellow
            prime_grid_blue[r][c] = p
            prime_grid_yel[r][c] = p
    # Wait: separate color-specific row sums for FE=Blue (B=563, Y=497) vs FE=Yellow (B=490, Y=570)
    rs_tot = [sum(prime_grid_blue[r]) for r in range(14)]
    cs_tot = [sum(prime_grid_blue[r][c] for r in range(14)) for c in range(14)]
    print(f"  rs_primes_tot = {rs_tot} (sum={sum(rs_tot)})")
    print(f"  cs_primes_tot = {cs_tot} (sum={sum(cs_tot)})")

    # Separate B/Y under FE=Blue vs FE=Yellow
    rs_b_feB = [sum(p for c, p in enumerate(prime_grid_blue[r]) if col_grid[r][c] in ("B", "FE")) for r in range(14)]
    rs_y_feB = [sum(p for c, p in enumerate(prime_grid_blue[r]) if col_grid[r][c] == "Y") for r in range(14)]
    print(f"  FE=Blue : sumB={sum(rs_b_feB)} rs_B={rs_b_feB} | sumY={sum(rs_y_feB)} rs_Y={rs_y_feB}")
    rs_b_feY = [sum(p for c, p in enumerate(prime_grid_blue[r]) if col_grid[r][c] == "B") for r in range(14)]
    rs_y_feY = [sum(p for c, p in enumerate(prime_grid_blue[r]) if col_grid[r][c] in ("Y", "FE")) for r in range(14)]
    print(f"  FE=Yellow: sumB={sum(rs_b_feY)} rs_B={rs_b_feY} | sumY={sum(rs_y_feY)} rs_Y={rs_y_feY}")

    # Test literal indexing into DBBI, FAED, and Architect speech
    speech_full = get_architect_speech()
    # Clean alphanumeric words of Architect speech
    speech_words = re.findall(r"[A-Za-z0-9']+", speech_full)
    speech_chars = "".join(c for c in speech_full if c.isalpha())

    index_lists = {
        "rs_bin": rs_bin,
        "cs_bin": cs_bin,
        "rs_tot": [x for x in rs_tot if x > 0],
        "cs_tot": [x for x in cs_tot if x > 0],
        "primes25": PRIMES_25,
    }
    print("\n  Literal indexing checks (0-based & 1-based, raw bounds / mod):")
    for iname, ilist in index_lists.items():
        # Index into FAED (1-based) and speech_words (1-based) and DBBI (mod 91)
        faed_1 = "".join(faed[(idx - 1) % len(faed)] for idx in ilist if idx >= 1)
        dbbi_1 = "".join(dbbi[(idx - 1) % len(dbbi)] for idx in ilist if idx >= 1)
        sw_1 = " ".join(speech_words[(idx - 1) % len(speech_words)] for idx in ilist if idx >= 1)
        print(f"    [{iname:9s}] -> DBBI='{dbbi_1}' | FAED='{faed_1}' | SPEECH_WORDS='{sw_1[:65]}'")

    return {
        "rs_tot_cat": "".join(str(x) for x in rs_tot),
        "cs_tot_cat": "".join(str(x) for x in cs_tot),
        "rs_bin_cat": "".join(str(x) for x in rs_bin),
        "cs_bin_cat": "".join(str(x) for x in cs_bin),
        "rs_b_feB": "".join(str(x) for x in rs_b_feB if x > 0),
        "rs_y_feB": "".join(str(x) for x in rs_y_feB if x > 0),
    }


def run_family_3_oracle(derived: dict[str, str]) -> None:
    print("\n=== OPERATION FAMILY 3 (TRACK E): STRICT CURATED 2023 LITERAL SOLVE ATTEMPT ===")
    # Strictly <60 curated literal strings from 2023 state (NO BTCSEED, NO Bifid, NO 1225)
    cands = [
        # Matrix Reloaded "last words before archi choice"
        "hope",
        "thechoiceisyours",
        "theproblemischoice",
        "therearetwodoors",
        "choice",
        "whichbringsusatlasttothemomentoftruth",
        "alreadyknowwhatiamgoingtodo",
        "shewont",
        "justonesec",
        "justonesecond",
        "giveitjustonesecond",
        # Architect ending / speech literal commands
        "ciaobellao",
        "ciaobella",
        "enter",
        "shabefanstoo",
        "ourfirsthintisyourlastcommand",
        "fourfirsthintisyourlastcommand",
        "followthewhiterabbit",
        "follow_the_white_rabbit",
        "hashthetext",
        "thispassword",
        "lastwordsbeforearchichoice",
        "lastwordsbeforearchichoicethispassword",
        # Literal yellowblueprimes / matrixsumlist / FE values
        "497563",
        "563497",
        "490570",
        "570490",
        "479484",
        "484479",
        "497",
        "563",
        "570",
        "1060",
        "963",
        "fefefe",
        "254254254",
        "163",
        "40585734329412479690520338541901772425587069158131163878976",
        # Combined matrixsumlist + lastwordsbeforearchichoice phrases
        "497563hope",
        "563497hope",
        "497563theproblemischoice",
        "563497theproblemischoice",
        "497563thispassword",
        "563497thispassword",
        "490570hope",
        "1060hope",
        # Yinyang / Cosmic Duality literals
        "yinyang",
        "yingyang",
        "cosmicduality",
        "salphaseion",
        "halfandbetterhalf",
        # Matrix sum list row/col sums from poster
        derived["rs_tot_cat"],
        derived["cs_tot_cat"],
        derived["rs_tot_cat"] + derived["cs_tot_cat"],
        derived["rs_bin_cat"] + derived["cs_bin_cat"],
        derived["rs_y_feB"] + derived["rs_b_feB"],
    ]
    # Deduplicate preserving order
    cands = list(dict.fromkeys(cands))
    assert len(cands) <= 60, f"Too many candidates: {len(cands)}"

    blobs = {
        "p32_trailing": P32_PATH.read_text(),
        "salph_inner": SALPH_BLOB.read_text(),
        "cosmic": COSMIC_BLOB.read_text(),
    }

    trials = 0
    pad_passes = 0
    printable_hits = []
    for bname, btext in blobs.items():
        for w in cands:
            for pw_str, kind in oracle.candidates_for(w):
                for md_name in ("sha256", "md5"):
                    trials += 1
                    pt = oracle.decrypt(btext, pw_str.encode("utf-8"), md_name)
                    if pt is not None:
                        pad_passes += 1
                        pr = oracle.printable_ratio(pt)
                        if pr >= 0.75:
                            printable_hits.append((bname, w, kind, md_name, pr, pt[:80]))

    print(f"  Curated literals: {len(cands)} | Blobs: {len(blobs)} | Total AES trials: {trials} | Pad passes: {pad_passes} | Printable>=0.75 hits: {len(printable_hits)}")
    for hit in printable_hits:
        print("  HIT:", hit)


def main() -> None:
    dbbi, faed = extract_dbbi_and_faed()
    run_family_1(dbbi, faed)
    derived = run_family_2(dbbi, faed)
    run_family_3_oracle(derived)


if __name__ == "__main__":
    main()
