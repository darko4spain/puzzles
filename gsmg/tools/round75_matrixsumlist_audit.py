#!/usr/bin/env python3
"""Round 75 — The matrixsumlist Consumer Audit (Zero Password Sweeps).

Reconstructs and audits all verified matrix-sum lists, compares matrixsumlist
vs enter placement/scope, tests direct non-modulo consumer compatibility across
verified puzzle artifacts, quantifies reverse-construction sum constraints and
invariance, and executes one pre-specified source-supported hypothesis (H75-1).
"""

from __future__ import annotations

import base64
import math
import random
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SALPH_RAW = ROOT / "work/salphaseion-raw.txt"
BIFID_PATH = ROOT / "data/testnetbtc/reproduction/results/bifid_full.txt"
SPEECH_PATH = ROOT / "data/testnetbtc/reproduction/results/phase32_speech.txt"
PUZZLE_PNG = ROOT / "data/repo-full/puzzle.png"
OUT_PATH = ROOT / "work/round75_audit_output.txt"

URL_BYTES = b"gsmg.io/theseedisplanted"
PT_8446 = (
    "yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyang"
    "wewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingit"
    "verylaststepisatruegiveawaypromised"
)
assert len(PT_8446) == 161

# Word segmentation of Architect[479:1539] (verified against walkthrough 06)
ARCH_WORDS_TAIL = (
    "private key youve earned it but please take this to heart that what a wise man "
    "above hinted at is worth hundred fourty of the investment thats what us guys at "
    "gsmg are trying to accomplish in the end please just help us build it instead of "
    "just waisting your lifetime by hunting for worthless prices and throphies like this "
    "im sorry to tell you that youve come this far but youll never finish the last task "
    "i expect you to say bullshit well denial is the most predictable of all human "
    "responses but rest assured this will not be the last time i have destroyed a "
    "restless soul and i have become exceedingly efficient at it the function of the you "
    "is now to return to the source codes allowing a temporary dissemination of the code "
    "you hopefully carry reinserting the prime basics after which you will be required "
    "to select from over twenty three ciphers sixteen encryptions and or seven intertwined "
    "passwords to find the actual private key note that also brute forcing might be "
    "required failure to comply with this process will result in a cataclysmic system "
    "crash killing your willpower which coupled with the extermination of your will to "
    "live and will ultimately result in the extinction of the entireness of yourself "
    "self good luck nevertheless i really hope youre the one ciao bella o"
).split()


def first_primes(n: int) -> list[int]:
    out, k = [], 2
    while len(out) < n:
        if all(k % d for d in range(2, math.isqrt(k) + 1)):
            out.append(k)
        k += 1
    return out


P24 = first_primes(24)
P25 = first_primes(25)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


def spiral_ccw(n: int = 14) -> list[tuple[int, int]]:
    r = c = 0
    dr, dc = 1, 0
    seen = set()
    order = []
    for _ in range(n * n):
        order.append((r, c))
        seen.add((r, c))
        nr, nc = r + dr, c + dc
        if not (0 <= nr < n and 0 <= nc < n) or (nr, nc) in seen:
            dr, dc = -dc, dr
        r, c = r + dr, c + dc
    return order


def load_poster() -> tuple[list[list[int]], list[list[str]], list[tuple[int, int, int, str]]]:
    img = Image.open(PUZZLE_PNG).convert("RGB")
    BLACK, WHITE, BLUE, YELLOW, FE = (
        (0, 0, 0),
        (255, 255, 255),
        (63, 72, 204),
        (255, 242, 0),
        (254, 254, 254),
    )
    cmap = {BLACK: "K", WHITE: "W", BLUE: "B", YELLOW: "Y", FE: "FE"}
    col_grid = [[""] * 14 for _ in range(14)]
    bin_grid = [[0] * 14 for _ in range(14)]
    w_lim = 1047
    for r in range(14):
        for c in range(14):
            tile = img.crop((75 * c, 75 * r, min(75 * c + 75, w_lim), min(75 * r + 75, w_lim)))
            _, rgb = max(tile.getcolors())
            col_grid[r][c] = cmap[rgb]
            bin_grid[r][c] = 1 if rgb in (BLACK, BLUE) else 0

    sp = spiral_ccw(14)
    bits = "".join(str(bin_grid[r][c]) for r, c in sp)
    assert bits == "".join(f"{b:08b}" for b in URL_BYTES) + "0000"
    flat = [col_grid[r][c] for r in range(14) for c in range(14)]
    assert flat.count("K") == 86 and flat.count("W") == 85
    assert flat.count("B") == 15 and flat.count("Y") == 9 and flat.count("FE") == 1

    markers25 = [
        (s, r, c, col_grid[r][c])
        for s, (r, c) in enumerate(sp)
        if col_grid[r][c] in ("B", "Y", "FE")
    ]
    assert len(markers25) == 25
    return bin_grid, col_grid, markers25


def pyr_sums(s: str, n_layers: int, char_map: dict[str, int], reverse_layers: bool = False) -> list[int]:
    sizes = [k * k for k in range(1, n_layers + 1)]
    if reverse_layers:
        sizes = list(reversed(sizes))
    idx = 0
    out = []
    for sz in sizes:
        seg = s[idx : idx + sz]
        idx += sz
        out.append(sum(char_map[c] for c in seg))
    assert idx == len(s)
    return out


def rect_sums(s: str, rows: int, cols: int, char_map: dict[str, int]) -> tuple[list[int], list[int]]:
    assert len(s) == rows * cols
    vals = [char_map[c] for c in s]
    rsums = [sum(vals[r * cols : (r + 1) * cols]) for r in range(rows)]
    csums = [sum(vals[r * cols + c] for r in range(rows)) for c in range(cols)]
    return rsums, csums


def pearson_r(xs: list[float], ys: list[float]) -> float:
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0


def rank_vec(xs: list[float]) -> list[float]:
    n = len(xs)
    idx = sorted(range(n), key=lambda i: xs[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[idx[j + 1]] == xs[idx[i]]:
            j += 1
        avg_r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[idx[k]] = avg_r
        i = j + 1
    return ranks


def spearman_r(xs: list[float], ys: list[float]) -> float:
    return pearson_r(rank_vec(xs), rank_vec(ys))


def printable_ratio(b: bytes) -> float:
    return sum(32 <= x < 127 for x in b) / len(b) if b else 0.0


def bits_to_bytes(bits: list[int], msb_first: bool = True) -> bytes:
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        val = 0
        chunk = bits[i : i + 8]
        if not msb_first:
            chunk = list(reversed(chunk))
        for bit in chunk:
            val = (val << 1) | bit
        out.append(val)
    return bytes(out)


def parse_dbbi_83(dbbi: str) -> tuple[list[int], list[str], str]:
    """Reproduce certified 83-cell prime-slot parse of DBBI (15 b + 8 be + 60 ordinary)."""
    parses: list[list[tuple[str, int, int]]] = []

    def dfs(pos: int, cell: int, markers: list[tuple[str, int, int]]) -> None:
        if pos == len(dbbi):
            parses.append(list(markers))
            return
        if is_prime(cell):
            if dbbi[pos] == "b":
                if dbbi[pos : pos + 2] == "be":
                    markers.append(("be", cell, pos))
                    dfs(pos + 2, cell + 1, markers)
                    markers.pop()
                markers.append(("b", cell, pos))
                dfs(pos + 1, cell + 1, markers)
                markers.pop()
        else:
            dfs(pos + 1, cell + 1, markers)

    dfs(0, 1, [])
    target = [p for p in parses if sum(1 if m[0] == "b" else 2 for m in p) == 31]
    assert len(target) == 1
    p83 = target[0]
    used = set()
    for tok, _, pos in p83:
        used.add(pos)
        if tok == "be":
            used.add(pos + 1)
    assert len(used) == 31
    payload = "".join(c for i, c in enumerate(dbbi) if i not in used)
    assert len(payload) == 60
    return [m[2] for m in p83], [m[0] for m in p83], payload


def main() -> None:
    lines: list[str] = []

    def log(msg: str = "") -> None:
        print(msg)
        lines.append(msg)

    raw_tokens = SALPH_RAW.read_text().strip().split()
    assert len(raw_tokens) == 1075
    dbbi = "".join(raw_tokens[:91])
    msl_bits = "".join(raw_tokens[91:195])
    faed = "".join(raw_tokens[195:765])
    bifid = BIFID_PATH.read_text().strip()
    speech = SPEECH_PATH.read_text().strip()
    assert len(dbbi) == 91 and len(faed) == 570 and len(bifid) == 570 and len(speech) == 1539

    bin_grid, col_grid, markers25 = load_poster()

    # Exact maps
    a1 = {chr(97 + i): i + 1 for i in range(9)}
    a0 = {chr(97 + i): i for i in range(9)}
    kw0 = {c: i for i, c in enumerate("dbifhcega")}
    kw1 = {c: i + 1 for i, c in enumerate("dbifhcega")}

    # =====================================================================
    # SECTION 1: EXACT MATRIXSUMLIST OUTPUT RECOVERY
    # =====================================================================
    log("=" * 96)
    log("SECTION 1 — RECOVER EVERY VERIFIED MATRIXSUMLIST OUTPUT")
    log("=" * 96)

    d6_a1 = pyr_sums(dbbi, 6, a1)
    h1_a1 = pyr_sums(faed[:285], 9, a1)
    h2_a1 = pyr_sums(faed[285:], 9, a1)
    all24_a1 = d6_a1 + h1_a1 + h2_a1

    d6_a0 = pyr_sums(dbbi, 6, a0)
    h1_a0 = pyr_sums(faed[:285], 9, a0)
    h2_a0 = pyr_sums(faed[285:], 9, a0)
    all24_a0 = d6_a0 + h1_a0 + h2_a0

    d6_rev = pyr_sums(dbbi, 6, a1, reverse_layers=True)
    h1_rev = pyr_sums(faed[:285], 9, a1, reverse_layers=True)
    h2_rev = pyr_sums(faed[285:], 9, a1, reverse_layers=True)

    d6_kw0 = pyr_sums(dbbi, 6, kw0)
    h1_kw0 = pyr_sums(faed[:285], 9, kw0)
    h2_kw0 = pyr_sums(faed[285:], 9, kw0)
    d6_kw1 = pyr_sums(dbbi, 6, kw1)
    h1_kw1 = pyr_sums(faed[:285], 9, kw1)
    h2_kw1 = pyr_sums(faed[285:], 9, kw1)

    ev_a1 = pyr_sums(faed[0::2], 9, a1)
    od_a1 = pyr_sums(faed[1::2], 9, a1)

    assert d6_a1 == [4, 15, 38, 87, 117, 161] and sum(d6_a1) == 422
    assert h1_a1 == [6, 17, 37, 79, 128, 184, 242, 318, 475] and sum(h1_a1) == 1486
    assert h2_a1 == [1, 19, 57, 95, 154, 197, 284, 361, 425] and sum(h2_a1) == 1593
    assert sum(all24_a1) == 3501 and sum(h1_a1) + sum(h2_a1) == 3079

    log(f"Pyramid a=1..i=9 DBBI (6)   : {d6_a1}  sum={sum(d6_a1)}")
    log(f"Pyramid a=1..i=9 FAED H1 (9): {h1_a1}  sum={sum(h1_a1)}")
    log(f"Pyramid a=1..i=9 FAED H2 (9): {h2_a1}  sum={sum(h2_a1)}")
    log(f"Pyramid a=1..i=9 ALL24      : {all24_a1}  sum={sum(all24_a1)}  distinct={len(set(all24_a1))}/24")
    log(f"Pyramid a=0..i=8 DBBI (6)   : {d6_a0}  sum={sum(d6_a0)}")
    log(f"Pyramid a=0..i=8 FAED H1 (9): {h1_a0}  sum={sum(h1_a0)}")
    log(f"Pyramid a=0..i=8 FAED H2 (9): {h2_a0}  sum={sum(h2_a0)}  ALL24_sum={sum(all24_a0)}")
    log(f"Pyramid REV-layer (a=1) DBBI: {d6_rev}  H1: {h1_rev}  H2: {h2_rev}")
    log(f"Pyramid DBIFHCEGA 0..8      : DBBI={d6_kw0} H1={h1_kw0} H2={h2_kw0}")
    log(f"Pyramid DBIFHCEGA 1..9      : DBBI={d6_kw1} H1={h1_kw1} H2={h2_kw1}")
    log(f"Pyramid FAED even/odd (a=1) : even={ev_a1} ({sum(ev_a1)})  odd={od_a1} ({sum(od_a1)})")

    # Poster 14x14 lists
    rs_bin = [sum(bin_grid[r]) for r in range(14)]
    cs_bin = [sum(bin_grid[r][c] for r in range(14)) for c in range(14)]
    rows25 = [sum(p for p, (s, r, c, k) in zip(P25, markers25) if r == j) for j in range(14)]
    cols25 = [sum(p for p, (s, r, c, k) in zip(P25, markers25) if c == j) for j in range(14)]
    markers24 = [m for m in markers25 if m[3] != "FE"]
    rows24 = [sum(p for p, (s, r, c, k) in zip(P24, markers24) if r == j) for j in range(14)]
    cols24 = [sum(p for p, (s, r, c, k) in zip(P24, markers24) if c == j) for j in range(14)]
    assert rows25 == [24, 68, 53, 71, 100, 164, 106, 104, 96, 120, 61, 43, 42, 8]
    assert cols25 == [2, 36, 81, 59, 144, 102, 176, 114, 43, 106, 103, 47, 29, 18]
    assert sum(rows25) == 1060 and sum(rows24) == 963 and sum(rs_bin) == 101

    log(f"\nPoster 14x14 binary rows/cols (sum=101) : rows={rs_bin}  cols={cs_bin}")
    log(f"Poster 25-prime rows (sum=1060)         : {rows25}")
    log(f"Poster 25-prime cols (sum=1060)         : {cols25}")
    log(f"Poster 24-prime rows (sum=963)          : {rows24}")
    log(f"Poster 24-prime cols (sum=963)          : {cols24}")

    # Rectangular DBBI & FAED & even256 lists
    dbbi_7x13_r, dbbi_7x13_c = rect_sums(dbbi, 7, 13, a1)
    dbbi_6x14_r, dbbi_6x14_c = rect_sums(dbbi[:84], 6, 14, a1)
    faed_9x63_r, faed_9x63_c = rect_sums(faed[3:], 9, 63, a1)
    faed_10x57_r, faed_10x57_c = rect_sums(faed, 10, 57, a1)
    faed_15x38_r, faed_15x38_c = rect_sums(faed, 15, 38, a1)
    faed_19x30_r, faed_19x30_c = rect_sums(faed, 19, 30, a1)
    even256 = [c for c in bifid[1::2] if c not in ("I", "O")]
    assert len(even256) == 256
    e256_r, e256_c = rect_sums("".join(even256), 16, 16, {chr(65 + i): i + 1 for i in range(26)})
    log(f"DBBI 7x13 (a=1): rows={dbbi_7x13_r} cols={dbbi_7x13_c}")
    log(f"even256 16x16 (A=1): rows={e256_r} cols={e256_c}")

    # =====================================================================
    # SECTION 2: INSTRUCTION SCOPE (matrixsumlist vs enter)
    # =====================================================================
    log("\n" + "=" * 96)
    log("SECTION 2 — INSTRUCTION SCOPE: MATRIXSUMLIST vs ENTER")
    log("=" * 96)

    def ab_ascii(s: str) -> str:
        assert set(s) <= {"a", "b"} and len(s) % 8 == 0
        return "".join(chr(int(s[i : i + 8].replace("a", "0").replace("b", "1"), 2)) for i in range(0, len(s), 8))

    assert ab_ascii("".join(raw_tokens[91:195])) == "matrixsumlist"
    assert ab_ascii("".join(raw_tokens[959:999])) == "enter"

    fields = [
        ("DBBI", 0, 91, "a-i"),
        ("matrixsumlist", 91, 195, "a/b (13B ASCII)"),
        ("FAED", 195, 765, "a-i"),
        ("z_sep1", 765, 766, "z"),
        ("lastwordsbeforearchichoice", 766, 829, "a-i,o decimal"),
        ("z_sep2", 829, 830, "z"),
        ("thispassword", 830, 859, "a-i,o decimal"),
        ("z_sep3", 859, 860, "z"),
        ("shabef...", 860, 895, "plain ASCII"),
        ("blob1", 895, 959, "base64 (64 chars)"),
        ("enter", 959, 999, "a/b (5B ASCII)"),
        ("blob2", 999, 1063, "base64 (64 chars)"),
        ("shabefanstoo", 1063, 1075, "plain ASCII"),
    ]
    for name, s, e, reg in fields:
        tok_s = "".join(raw_tokens[s:e])
        alph = "".join(sorted(set(tok_s)))
        log(f"  [{s:4d}:{e:4d}] len={e-s:3d}  {name:<27s} reg={reg:<18s} uniq={len(alph):2d}")

    blob_bytes = base64.b64decode("".join(raw_tokens[895:959]) + "".join(raw_tokens[999:1063]))
    assert len(blob_bytes) == 96 and blob_bytes[:8] == b"Salted__"
    log(f"  blob1 + blob2 -> {len(blob_bytes)} bytes, header={blob_bytes[:8]!r}, salt={blob_bytes[8:16].hex()}")

    # =====================================================================
    # SECTION 3: CONSUMER COMPATIBILITY MATRIX & 24 MATRICES <-> 24 MARKERS
    # =====================================================================
    log("\n" + "=" * 96)
    log("SECTION 3 — CONSUMER COMPATIBILITY (ZERO MODULO / HASHING / INVENTED CONSTANTS)")
    log("=" * 96)

    artifact_lens = {
        "URL_bytes": 24,
        "DBBI": 91,
        "VIC_digits": 149,
        "PT_8446": 161,
        "Poster_14x14": 196,
        "even256": 256,
        "H1_or_H2": 285,
        "FAED_or_BIFID": 570,
        "Speech_tail479": 1060,
        "SalPhaseIon_tok": 1075,
        "Cosmic_raw_bytes": 1344,
        "Speech_full": 1539,
    }

    lists_catalog = {
        "DBBI6_a1": d6_a1,
        "DBBI6_a0": d6_a0,
        "H1_9_a1": h1_a1,
        "H2_9_a1": h2_a1,
        "ALL24_a1": all24_a1,
        "ALL24_a0": all24_a0,
        "ALL24_kw0": d6_kw0 + h1_kw0 + h2_kw0,
        "ALL24_kw1": d6_kw1 + h1_kw1 + h2_kw1,
        "Poster_rs_bin": rs_bin,
        "Poster_cs_bin": cs_bin,
        "Poster_rows25": rows25,
        "Poster_cols25": cols25,
        "Poster_rows24": rows24,
        "Poster_cols24": cols24,
        "DBBI_7x13_r": dbbi_7x13_r,
        "DBBI_7x13_c": dbbi_7x13_c,
        "DBBI_6x14_r": dbbi_6x14_r,
        "DBBI_6x14_c": dbbi_6x14_c,
        "FAED_9x63_r": faed_9x63_r,
        "FAED_9x63_c": faed_9x63_c,
        "even256_16x16_r": e256_r,
        "even256_16x16_c": e256_c,
    }

    log("\n[3A] Exact sum == artifact length & direct max-in-bounds check (no modulo):")
    for lname, vals in lists_catalog.items():
        tot = sum(vals)
        mn, mx = min(vals), max(vals)
        exact_len_hits = [k for k, L in artifact_lens.items() if L == tot]
        small_fits = [k for k, L in artifact_lens.items() if mx < L]
        uniq = len(set(vals))
        mono = vals == sorted(vals)
        log(
            f"  {lname:<16s} n={len(vals):2d} uniq={uniq:2d} min={mn:3d} max={mx:4d} "
            f"sum={tot:4d} len_hits={exact_len_hits} fits_0b={small_fits[:4]} mono={mono}"
        )

    log("\n[3B] Unexamined Direct Indexing Checks (0-based & 1-based, ZERO modulo):")
    faed_str = faed
    salph_str = "".join(raw_tokens)
    even256_str = "".join(even256)
    poster_bin_str = "".join(str(bin_grid[r][c]) for r in range(14) for c in range(14))

    def idx_extract(target: str, idxs: list[int], one_based: bool = False) -> str:
        off = 1 if one_based else 0
        return "".join(target[i - off] if 0 <= i - off < len(target) else "." for i in idxs)

    idx_tests = [
        ("ALL24_a1 -> BIFID(570)", bifid, all24_a1),
        ("ALL24_a1 -> FAED(570)", faed_str, all24_a1),
        ("ALL24_a1 -> SalPhaseIon(1075)", salph_str, all24_a1),
        ("ALL24_a0 -> BIFID(570)", bifid, all24_a0),
        ("ALL24_kw0 -> BIFID(570)", bifid, d6_kw0 + h1_kw0 + h2_kw0),
        ("ALL24_kw1 -> BIFID(570)", bifid, d6_kw1 + h1_kw1 + h2_kw1),
        ("DBBI6_a1 -> PT_8446(161) [1b]", PT_8446, d6_a1),
        ("DBBI6_a1 -> Poster_bin(196)", poster_bin_str, d6_a1),
        ("DBBI6_a1 -> even256(256)", even256_str, d6_a1),
        ("Poster_rows25 -> BIFID(570)", bifid, rows25),
        ("Poster_cols25 -> BIFID(570)", bifid, cols25),
        ("Poster_rows25 -> FAED(570)", faed_str, rows25),
        ("Poster_cols25 -> FAED(570)", faed_str, cols25),
        ("Poster_rows25 -> Poster_bin(196)", poster_bin_str, rows25),
        ("Poster_cols25 -> Poster_bin(196)", poster_bin_str, cols25),
    ]
    for label, tgt, idxs in idx_tests:
        s0 = idx_extract(tgt, idxs, one_based=False)
        s1 = idx_extract(tgt, idxs, one_based=True)
        log(f"  {label:<34s} | 0b: {s0}  | 1b: {s1}")

    # Check boundary / landmark alignments
    log("\n[3C] Boundary & Structural Landmark Alignment Check:")
    landmarks_faed = {17: "DBBI_kw_end", 49: "Z@97_pair", 63: "dh49_start", 112: "dh49_end", 285: "H1_end", 538: "tail32_start"}
    landmarks_salph = {91, 195, 765, 766, 829, 830, 859, 860, 895, 959, 999, 1063}
    for lname in ("DBBI6_a1", "H1_9_a1", "H2_9_a1", "ALL24_a1", "Poster_rows25", "Poster_cols25"):
        vals = lists_catalog[lname]
        cs = []
        acc = 0
        for v in vals:
            acc += v
            cs.append(acc)
        hits_f = [v for v in vals if v in landmarks_faed]
        hits_fc = [v for v in cs if v in landmarks_faed]
        hits_s = [v for v in vals if v in landmarks_salph]
        hits_sc = [v for v in cs if v in landmarks_salph]
        log(f"  {lname:<14s}: faed_val={hits_f} faed_cum={hits_fc} salph_val={hits_s} salph_cum={hits_sc}")

    # 24 matrices <-> 24 colored poster markers + FEFEFE
    log("\n[3D] 24 Pyramid Matrices (6+9+9) vs 24 Colored Markers (15B+9Y) + #FEFEFE:")
    mk24_spiral = [m[0] for m in markers24]
    mk24_color = [m[3] for m in markers24]
    mk24_primes = P24
    url_ords = list(URL_BYTES)
    log(f"  24 markers spiral pos: {mk24_spiral}")
    log(f"  24 markers colors    : {''.join(mk24_color)} (B={mk24_color.count('B')}, Y={mk24_color.count('Y')})")
    log(f"  24 pyramids vs markers: DBBI(6)+H1(9)=15 matrices, H2(9)=9 matrices (15 vs 9 matches 15B vs 9Y count)")
    # Compare within-class pairings too
    d6h1_15 = d6_a1 + h1_a1
    sp_15B = [m[0] for m in markers24 if m[3] == "B"]
    sp_9Y = [m[0] for m in markers24 if m[3] == "Y"]
    p24_15B = [p for p, m in zip(P24, markers24) if m[3] == "B"]
    p24_9Y = [p for p, m in zip(P24, markers24) if m[3] == "Y"]
    corrs = [
        ("ALL24_a1 vs mk24_spiral", pearson_r(all24_a1, mk24_spiral), spearman_r(all24_a1, mk24_spiral)),
        ("ALL24_a1 vs P24", pearson_r(all24_a1, mk24_primes), spearman_r(all24_a1, mk24_primes)),
        ("ALL24_a1 vs URL_ASCII", pearson_r(all24_a1, url_ords), spearman_r(all24_a1, url_ords)),
        ("sorted(ALL24_a1) vs P24", pearson_r(sorted(all24_a1), mk24_primes), spearman_r(sorted(all24_a1), mk24_primes)),
        ("DBBI6+H1_9 (15) vs 15B spiral", pearson_r(d6h1_15, sp_15B), spearman_r(d6h1_15, sp_15B)),
        ("H2_9 (9) vs 9Y spiral", pearson_r(h2_a1, sp_9Y), spearman_r(h2_a1, sp_9Y)),
        ("DBBI6+H1_9 (15) vs 15B primes", pearson_r(d6h1_15, p24_15B), spearman_r(d6h1_15, p24_15B)),
        ("H2_9 (9) vs 9Y primes", pearson_r(h2_a1, p24_9Y), spearman_r(h2_a1, p24_9Y)),
    ]
    for cname, pr, sr in corrs:
        log(f"  {cname:<32s}: Pearson r={pr:+.4f}, Spearman rho={sr:+.4f}")

    # Exact matches between ALL24_a1 and P24 / mk24_spiral / URL_ASCII
    log(f"  Direct overlap ALL24_a1 & P24       : {sorted(set(all24_a1) & set(P24))}")
    log(f"  Direct overlap ALL24_a1 & URL_ASCII : {sorted(set(all24_a1) & set(url_ords))}")
    log(f"  Direct overlap ALL24_a1 & mk24_sp   : {sorted(set(all24_a1) & set(mk24_spiral))}")
    log(f"  #FEFEFE checks: row7_25sum={rows25[7]} == len(msl)={len(msl_bits)}; 91+104={91+104}=196-1; Yellow497+FE73={497+73}=len(FAED)")

    # =====================================================================
    # SECTION 4: REVERSE-CONSTRUCTION STATISTICAL & INVARIANCE AUDIT
    # =====================================================================
    log("\n" + "=" * 96)
    log("SECTION 4 — REVERSE-CONSTRUCTION CAPACITY, RANDOMNESS TEST & INVARIANCE")
    log("=" * 96)

    def stream_chi2_mc(name: str, s: str, n_layers: int, n_mc: int = 10000, seed: int = 75) -> tuple[float, float, float, float]:
        vals = [a1[c] for c in s]
        mu = sum(vals) / len(vals)
        var = sum((v - mu) ** 2 for v in vals) / len(vals)
        obs = pyr_sums(s, n_layers, a1)
        chi2_obs = sum(((o - k * k * mu) ** 2) / (k * k * var) for k, o in enumerate(obs, 1))
        max_z_obs = max(abs(o - k * k * mu) / math.sqrt(k * k * var) for k, o in enumerate(obs, 1))

        rng = random.Random(seed + len(s) + (1 if s == faed[:285] else 0))
        ge_chi2 = 0
        ge_maxz = 0
        tmp = list(vals)
        for _ in range(n_mc):
            rng.shuffle(tmp)
            idx = 0
            c2 = 0.0
            mz = 0.0
            for k in range(1, n_layers + 1):
                n = k * k
                seg_sum = sum(tmp[idx : idx + n])
                idx += n
                z = (seg_sum - n * mu) / math.sqrt(n * var)
                c2 += z * z
                if abs(z) > mz:
                    mz = abs(z)
            if c2 >= chi2_obs - 1e-12:
                ge_chi2 += 1
            if mz >= max_z_obs - 1e-12:
                ge_maxz += 1
        return chi2_obs, ge_chi2 / n_mc, max_z_obs, ge_maxz / n_mc

    for sname, s, nl in [("DBBI", dbbi, 6), ("FAED H1", faed[:285], 9), ("FAED H2", faed[285:], 9)]:
        c2, pc2, mz, pmz = stream_chi2_mc(sname, s, nl)
        log(f"  {sname:<8s} (df={nl-1}): chi2={c2:6.3f} (MC p={pc2:.4f}), max|z|={mz:5.3f} (MC p={pmz:.4f})")

    # Capacity per layer
    max_bits = [math.log2(8 * k * k + 1) for k in range(1, 10)]
    nat_bits_9 = sum(math.log2(max(1.0, 4.0 * 2.5 * k)) for k in range(1, 10))
    nat_bits_6 = sum(math.log2(max(1.0, 4.0 * 2.5 * k)) for k in range(1, 7))
    log(f"  Theoretical max sum-bits (log2(8k^2+1)): P6={sum(max_bits[:6]):.1f} bits, P9={sum(max_bits):.1f} bits, ALL24={sum(max_bits[:6])+2*sum(max_bits):.1f} bits")
    log(f"  Natural +-2sd sum-bits under uniform a..i: P6~{nat_bits_6:.1f} bits, P9~{nat_bits_9:.1f} bits, ALL24~{nat_bits_6+2*nat_bits_9:.1f} bits")

    # Over-determination inside DBBI & FAED layers
    mpos_dbbi, mtok_dbbi, _ = parse_dbbi_83(dbbi)
    mindices_dbbi = set()
    for p, t in zip(mpos_dbbi, mtok_dbbi):
        mindices_dbbi.add(p)
        if t == "be":
            mindices_dbbi.add(p + 1)
    assert len(mindices_dbbi) == 31
    log("\n  DBBI layer-by-layer forced constraints (first-17 keyword + 31 prime-slot marker chars):")
    idx = 0
    for k in range(1, 7):
        n = k * k
        kw_cnt = sum(1 for i in range(idx, idx + n) if i < 17)
        mk_cnt = sum(1 for i in range(idx, idx + n) if i in mindices_dbbi)
        both_cnt = sum(1 for i in range(idx, idx + n) if (i < 17 or i in mindices_dbbi))
        log(f"    DBBI k={k} [{idx:2d}:{idx+n:2d}] len={n:2d}: sum={d6_a1[k-1]:3d}, kw17={kw_cnt:2d}, markers={mk_cnt:2d}, union_forced={both_cnt:2d}")
        idx += n

    log("\n  FAED layer-by-layer forced constraints (BTCSEED [0:4]+[285:289], SHAKMODEST [0:10]+[285:295], tail32 [538:570]):")
    # Union in 570 indices: H1 [0:10] + H2 [285:295] + tail32 [538:570]
    for half_name, off, sl in [("FAED H1", 0, h1_a1), ("FAED H2", 285, h2_a1)]:
        idx = 0
        for k in range(1, 10):
            n = k * k
            g0, g1 = off + idx, off + idx + n
            sh_cnt = sum(1 for i in range(g0, g1) if (0 <= i < 10 or 285 <= i < 295))
            tl_cnt = sum(1 for i in range(g0, g1) if 538 <= i < 570)
            dh_cnt = sum(1 for i in range(g0, g1) if 63 <= i < 112)
            log(f"    {half_name} k={k} [{idx:3d}:{idx+n:3d}] len={n:2d}: sum={sl[k-1]:3d}, header10={sh_cnt:2d}, dh49={dh_cnt:2d}, tail32={tl_cnt:2d}")
            idx += n

    # =====================================================================
    # SECTION 5: H75-1 — EXECUTABLE HYPOTHESIS (ZERO PASSWORD SWEEPS)
    # =====================================================================
    log("\n" + "=" * 96)
    log("SECTION 5 — H75-1: YELLOWBLUEPRIMES -> MATRIXSUMLIST -> ARCHITECT / POSTER")
    log("=" * 96)

    # Part 1: Verify exact Architect[479:1539] word-boundary match
    tail_speech = speech[479:1539]
    joined_words = "".join(ARCH_WORDS_TAIL)
    assert joined_words == tail_speech, f"Mismatch len {len(joined_words)} vs {len(tail_speech)}"
    word_bounds = set()
    cur = 0
    for w in ARCH_WORDS_TAIL[:-1]:
        cur += len(w)
        word_bounds.add(cur)
    assert cur + len(ARCH_WORDS_TAIL[-1]) == 1060

    rng_h = random.Random(75)
    N_MC_H = 10000

    log("\n[H75-1 Part 1] Partitioning Architect[479:1539] (len=1060) by rows25 / cols25 (13 cuts each):")
    # Null expectation for 13 cuts over 1..1059:
    exp_hits = 13 * len(word_bounds) / 1059.0
    log(f"  Word boundaries in [1..1059]: {len(word_bounds)}/1059 ({len(word_bounds)/1059:.4f}); expected random cuts = {exp_hits:.2f}/13")

    for name, seq in [
        ("rows25", rows25),
        ("rev(rows25)", list(reversed(rows25))),
        ("cols25", cols25),
        ("rev(cols25)", list(reversed(cols25))),
    ]:
        cuts = []
        acc = 0
        for v in seq[:-1]:
            acc += v
            cuts.append(acc)
        hits = sum(1 for c in cuts if c in word_bounds)
        anchor_hits = []
        for off_abs, label in [
            (607, "gsmg@607"),
            (1118, "twentythree_block@1118"),
            (1141, "selectfrom@1141"),
            (1238, "privatekey@1238"),
            (1529, "ciaobellao@1529"),
        ]:
            rel = off_abs - 479
            if rel in cuts:
                anchor_hits.append(f"{label}(rel={rel})")
        # Monte Carlo permutations of seq
        mc_ge = 0
        perm = list(seq)
        for _ in range(N_MC_H):
            rng_h.shuffle(perm)
            ac = 0
            h_mc = 0
            for v in perm[:-1]:
                ac += v
                if ac in word_bounds:
                    h_mc += 1
            if h_mc >= hits:
                mc_ge += 1
        p_emp = mc_ge / N_MC_H
        segs = []
        prev = 0
        for c in cuts + [1060]:
            segs.append(tail_speech[prev:c])
            prev = c
        first_chars = "".join(sg[0] for sg in segs)
        last_chars = "".join(sg[-1] for sg in segs)
        log(f"  {name:<12s}: wb_hits={hits:2d}/13 (MC p={p_emp:.4f}) anchor_hits={anchor_hits} | cuts={cuts}")
        log(f"    first14={first_chars}  last14={last_chars}")

    # Part 2: 14x14 binary poster self-permutation by argsort(rows25) / argsort(cols25)
    log("\n[H75-1 Part 2] 14x14 Poster Binary Self-Permutation by argsort(rows25) & argsort(cols25):")
    sp14 = spiral_ccw(14)

    def perm_indices(vals: list[int], desc: bool = False) -> list[int]:
        return sorted(range(len(vals)), key=lambda i: (-vals[i] if desc else vals[i], i))

    row_asc = perm_indices(rows25, False)
    row_desc = perm_indices(rows25, True)
    col_asc = perm_indices(cols25, False)
    col_desc = perm_indices(cols25, True)
    ident = list(range(14))

    def eval_grid_readouts(g: list[list[int]]) -> tuple[float, list[tuple[str, float, str]]]:
        orders = {
            "rm": [g[r][c] for r in range(14) for c in range(14)][:192],
            "cm": [g[r][c] for c in range(14) for r in range(14)][:192],
            "sp": [g[r][c] for r, c in sp14][:192],
        }
        best_pr = 0.0
        hits = []
        for oname, b192 in orders.items():
            for inv in (False, True):
                bb = [1 - b if inv else b for b in b192]
                for msb in (True, False):
                    raw_b = bits_to_bytes(bb, msb_first=msb)
                    pr = printable_ratio(raw_b)
                    if pr > best_pr:
                        best_pr = pr
                    if pr >= 0.70:
                        txt = raw_b.decode("latin1")
                        hits.append((f"{oname}/inv={int(inv)}/msb={int(msb)}", pr, repr(txt)))
        return best_pr, hits

    perm_configs = [
        ("rows_asc", row_asc, ident),
        ("rows_desc", row_desc, ident),
        ("cols_asc", ident, col_asc),
        ("cols_desc", ident, col_desc),
        ("rows_asc+cols_asc", row_asc, col_asc),
        ("rows_desc+cols_desc", row_desc, col_desc),
        ("rows_asc+cols_desc", row_asc, col_desc),
        ("rows_desc+cols_asc", row_desc, col_asc),
    ]

    max_obs_pr = 0.0
    for pname, rp, cp in perm_configs:
        pg = [[bin_grid[rp[r]][cp[c]] for c in range(14)] for r in range(14)]
        bpr, ghits = eval_grid_readouts(pg)
        if bpr > max_obs_pr:
            max_obs_pr = bpr
        log(f"  {pname:<20s}: best_printable={bpr:.4f} ({int(round(bpr*24))}/24 ASCII bytes), hits>=0.70={len(ghits)}")
        for tag, pr, txt in ghits:
            log(f"    -> {tag}: {pr:.4f} {txt}")

    # Baseline calibration: 1,000 random (row_perm, col_perm)
    mc_prs = []
    for _ in range(1000):
        rp = list(range(14))
        cp = list(range(14))
        rng_h.shuffle(rp)
        rng_h.shuffle(cp)
        pg = [[bin_grid[rp[r]][cp[c]] for c in range(14)] for r in range(14)]
        bpr, _ = eval_grid_readouts(pg)
        mc_prs.append(bpr)
    mc_ge_pr = sum(1 for x in mc_prs if x >= max_obs_pr - 1e-12)
    log(
        f"  MC random row+col perm (N=1000) best_printable: mean={sum(mc_prs)/len(mc_prs):.4f}, "
        f"max={max(mc_prs):.4f}, p(>=obs {max_obs_pr:.4f})={mc_ge_pr/1000:.4f}"
    )

    OUT_PATH.write_text("\n".join(lines) + "\n")
    log(f"\nSaved audit output to {OUT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
