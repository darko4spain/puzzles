"""Compare poster-only marker schedules with the prime markers in the original DBBI."""

from collections import Counter
from math import isqrt
from pathlib import Path

from PIL import Image

from fresh_artifact_checks import spiral


DATA = Path(__file__).resolve().parents[1] / "data"
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
BLUE, YELLOW, OFF_WHITE = (63, 72, 204), (255, 242, 0), (254, 254, 254)
URL = b"gsmg.io/theseedisplanted"


def poster_cells():
    image = Image.open(DATA / "repo-full/puzzle.png").convert("RGB")
    colors = []
    for r, c in spiral(14):
        x, y = 75 * c, 75 * r
        tile = image.crop((x, y, min(x + 75, 1047), min(y + 75, 1047)))
        count, color = max(tile.getcolors())
        if color not in (WHITE, BLACK):
            assert count == tile.width * tile.height
        if color == OFF_WHITE:
            print("Off-white: row, column, spiral position, pixels (one-based indices)",
                  r + 1, c + 1, len(colors) + 1, count)
        colors.append(color)
    bits = "".join("1" if p in (BLACK, BLUE) else "0" for p in colors)
    assert bits == "".join(f"{ch:08b}" for ch in URL) + "0000"
    assert [i for i, p in enumerate(colors, 1) if p in (BLUE, YELLOW)] == list(range(8, 193, 8))
    assert Counter(colors)[OFF_WHITE] == 1
    return colors


def byte_signature(colors, ch):
    # Subtract the ideal monochrome rendering of the known URL. Keep the
    # parity of each channel's total change, in the original RGB order.
    baseline = [BLACK if bit == "1" else WHITE for bit in f"{ch:08b}"]
    return tuple(sum(pixel[k] - reference[k] for pixel, reference in
                     zip(colors, baseline, strict=True)) % 2 for k in range(3))


def byte_schedule(colors):
    blue_signature = tuple((b - ref) % 2 for b, ref in zip(BLUE, BLACK))
    yellow_signature = tuple((y - ref) % 2 for y, ref in zip(YELLOW, WHITE))
    labels = {blue_signature: "B", yellow_signature: "Y"}
    return "".join(labels[byte_signature(colors[8*i:8*i+8], ch)] for i, ch in enumerate(URL))


def parse_dbbi():
    page = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    field = "".join(page.partition("<textarea")[2].partition(">")[2].split(None, 91)[:91])
    assert len(field) == 91 and set(field) == set("abcdefghi")

    def read(offset, cell, markers, ordinary):
        if offset == len(field):
            yield cell - 1, markers, ordinary
        elif cell > 1 and all(cell % n for n in range(2, isqrt(cell) + 1)):
            for token, color in [("b", "B"), ("be", "Y")]:
                if field.startswith(token, offset):
                    yield from read(offset + len(token), cell + 1, markers + color, ordinary)
        else:
            yield from read(offset + 1, cell + 1, markers, ordinary + field[offset])

    return sorted(read(0, 1, "", ""))


if __name__ == "__main__":
    cells = poster_cells()
    raw = "".join("B" if p == BLUE else "Y" for p in cells if p in (BLUE, YELLOW))
    parity = byte_schedule(cells)
    # Prior cell-by-cell model. Off-white is an extra B; yellow remains a Y.
    serial = "".join("Y" if p == YELLOW else "B" for p in cells if p not in (BLACK, WHITE))
    schedules = {"bare colors": raw, "RGB parity per byte": parity, "extra cell as B": serial}
    print("Schedules calculated before reading DBBI:")
    for label, sequence in schedules.items():
        print(label, sequence, "unused after 23:", sequence[23:])

    control = cells.copy()
    index = control.index(OFF_WHITE)
    control[index] = WHITE
    assert byte_schedule(control) == raw
    # The other interior white zero in the same byte can carry the departure
    # just as well. This reading cannot locate the anomaly within the byte.
    start = index // 8 * 8
    other = next(i for i in range(start, start + 8) if i != index and control[i] == WHITE)
    control[other] = OFF_WHITE
    assert byte_schedule(control) == parity
    print("Positions with different raw and byte signatures:",
          [i for i, (a, b) in enumerate(zip(raw, parity), 1) if a != b])

    for length, marks, ordinary in parse_dbbi():
        print("DBBI", length, marks, Counter(marks), ordinary)
        for label, sequence in schedules.items():
            print(label, "mismatches:", [i for i, (a, b) in
                  enumerate(zip(marks, sequence[:len(marks)], strict=True), 1) if a != b])
