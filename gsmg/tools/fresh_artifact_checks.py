"""Reproduce the visual, record-layout, and quotation checks using archived artifacts."""

import base64
import re
from collections import Counter
from hashlib import sha256
from itertools import combinations, groupby
from math import isqrt
from pathlib import Path

from PIL import Image


DATA = Path(__file__).resolve().parents[1] / "data"
ARCHIVE = DATA / "repo-full"
DIGITS = str.maketrans("abcdefghio", "1234567890")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def spiral(n):
    row, col = 0, 0
    dr, dc = 1, 0
    seen = set()
    for _ in range(n * n):
        yield row, col
        seen.add((row, col))
        nr, nc = row + dr, col + dc
        if not (0 <= nr < n and 0 <= nc < n) or (nr, nc) in seen:
            dr, dc = -dc, dr
        row, col = row + dr, col + dc


def opening_image():
    image = Image.open(ARCHIVE / "puzzle.png").convert("RGB")
    palette = {
        (0, 0, 0): "K", (255, 255, 255): "W", (254, 254, 254): "W",
        (63, 72, 204): "B", (255, 242, 0): "Y",
    }
    grid = []
    for r in range(14):
        row = []
        for c in range(14):
            # The rightmost column is cropped and the red rule starts below the grid.
            box = (75*c, 75*r, min(75*c + 75, 1047), min(75*r + 75, 1047))
            counts = image.crop(box).getcolors()
            row.append(palette[max(counts)[1]])
        grid.append(row)
    colors = "".join(grid[r][c] for r, c in spiral(14))
    bits = "".join("1" if c in "KB" else "0" for c in colors)
    url = bytes(int(bits[i:i+8], 2) for i in range(0, 192, 8))
    print("Spiral", url.decode(), "trailing bits", bits[192:])
    marked = {i: c for i, c in enumerate(colors, 1) if c in "BY"}
    predicted = {8*i: ("B" if v % 2 else "Y") for i, v in enumerate(url, 1)}
    assert marked == predicted
    print("Predicted color marks", Counter(marked.values()))
    print("Marked spiral positions that are prime", sum(map(prime, marked)))
    for label, selection in [
        ("Prime byte positions", [i for i in range(1, len(url)+1) if prime(i)]),
        ("Prime ASCII values", [i for i, v in enumerate(url, 1) if prime(v)]),
    ]:
        print(label, selection, Counter(marked[8*i] for i in selection))
    pair_types = Counter("".join(sorted((grid[i][j], grid[j][i])))
                         for i, j in combinations(range(14), 2))
    print("Main-diagonal unordered color pairs", pair_types)
    # Public footer transcription. This is the known page route on the archived screenshot.
    footer = "GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe"
    print("Public caption/address route", sha256(footer.encode()).hexdigest())


def integer_bytes(n):
    return n.to_bytes((n.bit_length() + 7) // 8, "big")


def records():
    html = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    top, cosmic = ("".join(box.split())
                   for box in re.findall(r"<textarea[^>]*>(.*?)</textarea>", html, re.S))
    binary = list(re.finditer(r"[ab]{32,}", top))
    assert len(binary) == 2
    for run in binary:
        bits = run[0].translate(str.maketrans("ab", "01"))
        assert len(bits) % 8 == 0
        print("Binary field", run.span(), bytes(int(bits[i:i+8], 2)
                                                for i in range(0, len(bits), 8)))
    lead, field1, field2, tail = top[binary[0].end():].split("z", 3)
    # Later z characters occur in Base64, so split only at the first three.
    for field in (field1, field2):
        number = int(field.translate(DIGITS))
        raw = integer_bytes(number)
        assert str(int.from_bytes(raw, "big")) == field.translate(DIGITS)
        print("Decimal field", len(field), raw)
    for field in (top[:binary[0].start()], lead):
        digits = field.translate(DIGITS)
        lo, hi = 10**(len(field)-1), 10**len(field)-1
        low_bytes, high_bytes = integer_bytes(lo), integer_bytes(hi)
        assert len(low_bytes) == len(high_bytes)
        print("Unresolved field", len(field), "bytes", len(low_bytes),
              "first-byte interval", (low_bytes[0], high_bytes[0]),
              "observed", integer_bytes(int(digits))[0])
    envelope = top.index("U2Fsd")
    left = top[envelope:binary[1].start()]
    right, marker, end = top[binary[1].end():].rpartition("shabef")
    assert marker and tail.startswith(marker) and end == "anstoo"
    print("Repeated marker", marker, "contexts", tail.split("U2Fsd")[0], marker + end)
    earlier = (ARCHIVE / "phase3-assets/phase3.2.txt").read_bytes().split(b"\r\n\r\n")
    for label, lines in [
        ("Phase 3.2 tail", earlier[-1].splitlines()),
        ("SalPhaseIon", [left.encode(), right.encode()]),
        ("Cosmic Duality", [cosmic.encode()]),
    ]:
        raw = base64.b64decode(b"".join(lines), validate=True)
        assert raw.startswith(b"Salted__")
        print(label, "encoded lengths", list(map(len, lines)), "total bytes", len(raw),
              "salt", raw[8:16].hex(), "16-byte payload blocks", divmod(len(raw)-16, 16))
    print("SalPhaseIon retaining a/b insertion, bytes after header, divmod by 16",
          divmod(len(base64.b64decode(left + binary[1][0] + right, validate=True))-16, 16))
    encoded = earlier[2].decode("latin1").encode("cp273").decode("ascii")
    known_key = "thematrixhasyou"
    dialogue = "".join(chr((ord(known_key[i % len(known_key)])-ord(c)) % 26 + 97)
                       for i, c in enumerate(encoded))
    print("Recovered Phase 3.2 dialogue", len(dialogue), "letters, ending", dialogue[-65:])
    for anchor in ("reinsertingtheprimebasics", "extinctionofthe", "therearetwodoors",
                   "salvationofzion", "wewont"):
        print("Dialogue offset", anchor, dialogue.find(anchor))


def screenshot_hint():
    # Recognize the two glyphs in the pictured message directly. In this rendering
    # a one occupies 3–4 dark columns and a zero occupies 6–7.
    image = Image.open(ARCHIVE / "hints/2023-02-23.png").convert("RGB")
    bits = []
    for row in range(33):
        y = 62 + 21*row
        right = 142 if row == 32 else 445
        ink = [any(max(image.getpixel((x, yy))) < 145 for yy in range(y, y+12))
               for x in range(64, right)]
        widths = [len(list(run)) for dark, run in groupby(ink) if dark]
        assert len(widths) == (8 if row == 32 else 40)
        assert set(widths) <= {3, 4, 6, 7}
        bits.extend("1" if w <= 4 else "0" for w in widths)
    stream = "".join(reversed(bits))
    hint = bytes(int(stream[i:i+8], 2) for i in range(0, len(stream), 8)).decode("ascii")
    print("Screenshot", len(hint), "bytes")
    for term in ("yellowblueprimes", "matrixsumlist", "lastwordsbeforearchichoice",
                 "yinyang", "wewont", "giveaway"):
        print("Hint offsets", term, [m.start() for m in re.finditer(term, hint)])


if __name__ == "__main__":
    opening_image()
    records()
    screenshot_hint()
