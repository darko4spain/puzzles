"""Test whether SalPhaseIon sums can hide a second bitmap over the poster QR."""

import re
from math import isqrt
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]


def main():
    page = (ROOT / "data/gsmg.io/salphaseion-page.html").read_text()
    textarea = re.search(r"<textarea\b[^>]*>(.*?)</textarea>", page, re.S)[1]
    marker = "".join(f"{n:08b}" for n in b"matrixsumlist").translate(str.maketrans("01", "ab"))
    field = "".join(textarea.split()).split(marker)[1].split("z", 1)[0]
    values = ["abcdefghi".index(c) + 1 for c in field]
    # Shortest expansion of each letter into cells valued 1, 2, or 3.
    area = sum((v + 2) // 3 for v in values)
    side = isqrt(area)
    assert side**2 == area

    with Image.open(ROOT / "data/gsmg.io/puzzle.html") as poster:
        image = poster.convert("RGB")
    # First QR module begins at x=1, y=1289. Each module is 7 pixels square.
    qr_side = 33
    dark = 0
    for r in range(qr_side):
        for c in range(qr_side):
            x, y = 1 + 7*c, 1289 + 7*r
            colors = image.crop((x, y, x + 7, y + 7)).getcolors()
            bits = {max(rgb) < 128 for _, rgb in colors}
            assert len(bits) == 1
            dark += bits.pop()
    assert side == qr_side + 2
    print(f"{len(values)} letters, sum {sum(values)}, {side} x {side} cells")
    print(f"Framed QR has {dark} dark and {area - dark} light cells")

    # Each 'a' consumes exactly one cell in which both input bits are zero.
    min_zeros = values.count(1)
    print(f"The field requires at least {min_zeros} zero bits in each input")
    for name, ones in (("white", area - dark), ("black", dark)):
        other_ones = sum(values) - area - ones
        other_zeros = area - other_ones
        print(f"If {name} = 1, second image needs {other_ones} ones and {other_zeros} zeros")


if __name__ == "__main__":
    main()
