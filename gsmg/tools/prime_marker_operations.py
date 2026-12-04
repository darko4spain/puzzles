"""Test the two existing DBBI marker schedules against fixed page and poster controls."""

from collections import Counter
from math import factorial, isqrt, prod
import re

from marker21_rgb import (
    BLACK, DATA, URL, WHITE, YELLOW, byte_schedule, parse_dbbi, poster_cells,
)


TOKENS = {"B": "b", "Y": "be"}
DIGITS = str.maketrans("abcdefghio", "1234567890")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def integer_bytes(letters):
    value = int(letters.translate(DIGITS))
    return value.to_bytes((value.bit_length() + 7) // 8, "big")


def marked_cells(source, size, schedule):
    """Keep offsets into the original characters even when a logical cell is be."""
    cursor = 0
    colors = iter(schedule)
    for cell in range(1, size + 1):
        marked = prime(cell)
        token = TOKENS[next(colors)] if marked else source[cursor]
        assert source.startswith(token, cursor)
        yield marked, cursor, token
        cursor += len(token)
    assert cursor == len(source)


def compare(field, next_field, size, schedule, ordinary):
    cells = list(marked_cells(field, size, schedule))
    gaps = [[]]
    for marked, offset, _ in cells:
        if marked:
            gaps.append([])
        else:
            gaps[-1].append(offset)
    words = ["".join(field[i] for i in gap) for gap in gaps]
    assert len(words) == len(URL) and "".join(words) == ordinary
    print(f"\n{size} cells, remainder {ordinary}")
    print("Gap sums:", [sum(map(int, word.translate(DIGITS))) for word in words])
    for j in (4, 21):
        print("Gap", j, schedule[j-2], words[j-1], schedule[j-1], "URL", chr(URL[j-1]))

    # Keep every b and e in place, the known prefix intact, and every gap sum.
    # Count distinct within-gap permutations, without generating candidate strings.
    alternatives = 1
    for gap in gaps:
        movable = [field[i] for i in gap if i >= 17 and field[i] not in "be"]
        alternatives *= factorial(len(movable)) // prod(factorial(k) for k in Counter(movable).values())
    print("Distinct fields preserving these constraints (including original):", alternatives)

    for label, letters in (
        ("drop", ordinary),
        ("zero logical cells", "".join("o" if marked else t for marked, _, t in cells)),
        ("zero raw characters", "".join("o" * len(t) if marked else t for marked, _, t in cells)),
    ):
        data = integer_bytes(letters)
        print(label, len(letters), data[:6].hex(" "), "printable ASCII", all(32 <= x < 127 for x in data))

    source = field + next_field
    cursor = len(field)
    cell = size
    for color in schedule[len(gaps)-1:]:
        cell += 1
        while not prime(cell):
            cursor += 1
            cell += 1
        token = TOKENS[color]
        print("Continuation at prime", cell, "raw", cursor + 1, "expects", token,
              "observed", source[cursor:cursor + 2])
        if not source.startswith(token, cursor):
            break
        cursor += len(token)


def main():
    page = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    textarea = page.partition("<textarea")[2].partition(">")[2].partition("</textarea>")[0]
    source = "".join(textarea.split())
    field, next_field = source[:91], source[91:195]
    binary = next_field.translate(str.maketrans("ab", "01"))
    assert bytes(int(binary[i:i+8], 2) for i in range(0, 104, 8)) == b"matrixsumlist"
    controls = re.search(r"z([a-io]+)z([a-io]+)z", source)
    for letters, known in zip(controls.groups(), (b"lastwordsbeforearchichoice", b"thispassword"), strict=True):
        assert integer_bytes(letters) == known
        print(known.decode(), "one-based zero positions", [i for i, t in enumerate(letters, 1) if t == "o"])

    colors = poster_cells()
    schedules = {
        83: "".join("Y" if p == YELLOW else "B" for p in colors if p not in (BLACK, WHITE)),
        84: byte_schedule(colors),
    }
    parses = parse_dbbi()
    assert [n for n, _, _ in parses] == [83, 84]
    print("Poster byte sums:", [byte.bit_count() for byte in URL])
    for size, markers, ordinary in parses:
        schedule = schedules[size]
        assert schedule[:23] == markers
        compare(field, next_field, size, schedule, ordinary)


if __name__ == "__main__":
    main()
