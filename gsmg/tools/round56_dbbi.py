"""Audit the archived DBBI marker model, separating poster predictions from matrix deductions."""
import argparse
from hashlib import sha256
from itertools import accumulate
import re

from fresh_artifact_checks import prime
from marker21_rgb import BLACK, DATA, WHITE, YELLOW, OFF_WHITE, byte_schedule, parse_dbbi, poster_cells

ROOT = DATA.parent
ABC = "abcdefghi"
SOURCES = DATA / "testnetbtc/sources"


def scaffold(labels, n):
    """Produce logical cells from the poster labels and a supplied raw field length."""
    markers = iter(labels)
    cells = []
    size = 0
    while size < n:
        cell = len(cells) + 1
        word = "?"
        if prime(cell):
            label = next(markers, None)
            if label is None:
                raise ValueError(f"No poster marker for prime {cell}")
            word = "be" if label == "Y" else "b"
        cells.append(word)
        size += len(word)
    if size != n:
        raise ValueError("Field ends inside a marker")
    return cells


def width_only(template, size, dictionary):
    """All reachable internal gaps with only codeword widths and the total size supplied."""
    starts = [{0}]
    widths = [(1, 2, 3) if c == "?" else (len(dictionary[c]),) for c in template]
    for choices in widths:
        starts.append({i+w for i in starts[-1] for w in choices if i+w <= size})
    ends = {size}
    hits, crosses = set(), set()
    for prefix, choices in reversed(list(zip(starts[:-1], widths, strict=True))):
        edges = [(i, i+w) for i in prefix for w in choices if i+w in ends]
        ends = {i for i, _ in edges}
        hits.update(ends)
        for i, j in edges:
            crosses.update(range(i+1, j))
    assert ends == {0}
    gaps = set(range(1, size))
    return gaps - crosses, gaps - hits


def matrix_result(matrix, template, dictionary):
    """Count paths forward, carrying unions and intersections over all paths to each node."""
    edges = [[(i+len(word), c, ABC.index(c)) for c, word in dictionary.items()
              if matrix.startswith(word, i)] for i in range(len(matrix)+1)]
    # Each prefix stores count, possible cuts, mandatory cuts and possible (ordinal,letter) pairs.
    layer = {0: (1, 0, 0, 0)}
    for k, required in enumerate(template):
        layer_next = {}
        for i, (n, possible, mandatory, seen) in layer.items():
            for j, char, digit in edges[i]:
                if required != "?" and required != char:
                    continue
                hit = 1 << j
                letters_used = seen | (1 << (9*k + digit))
                if j in layer_next:
                    count, may, must, options = layer_next[j]
                    layer_next[j] = (count+n, may | possible | hit,
                                     must & (mandatory | hit), options | letters_used)
                else:
                    layer_next[j] = (n, possible | hit, mandatory | hit, letters_used)
        layer = layer_next
    total, may, must, options = layer[len(matrix)]
    cuts = {i for i in range(1, len(matrix)) if must & (1 << i)}
    misses = {i for i in range(1, len(matrix)) if not may & (1 << i)}
    letters = []
    for k in range(len(template)):
        mask = (options >> (9*k)) & 511
        assert mask
        letters.append(ABC[mask.bit_length()-1] if mask.bit_count() == 1 else "?")
    return total, cuts, misses, "".join(letters)


def verify_dictionary():
    post = (SOURCES / "discussions/naddiseo/issues/014.md").read_text()
    published = dict(re.findall(r"^\x60?([a-i]) → ([abc]+)", post, re.M))
    minimal = {"a": "a"}
    for n, char in enumerate(ABC[1:], 2):
        width = (n+2)//3
        minimal[char] = "b"*(3*width-n) + "c"*(n-2*width)
    assert minimal == published
    return published


def check_page():
    page = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    area = re.search(r"<textarea\b[^>]*>(.*?)</textarea>", page, re.S)[1]
    soup = "".join(area.split())
    divider = "".join(f"{c:08b}" for c in b"matrixsumlist").translate(str.maketrans("01", "ab"))
    assert soup.count(divider) == 1
    dbbi, tail = soup.split(divider)
    saved = DATA / "testnetbtc/reproduction/results"
    assert dbbi == (saved / "dbbi.txt").read_text()
    assert tail.split("z", 1)[0] == (saved / "faed.txt").read_text()
    return dbbi, tail[:2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--poster-only", action="store_true",
                        help="read only the poster, accepting the public field length 91 as input")
    args = parser.parse_args()
    digest = sha256((DATA / "repo-full/puzzle.png").read_bytes()).hexdigest()
    assert digest == "38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830"
    colors = poster_cells()
    serial = "".join("Y" if p == YELLOW else "F" if p == OFF_WHITE else "B"
                     for p in colors if p not in (BLACK, WHITE))
    labels = {"serial": serial.replace("F", "B"), "per-byte": byte_schedule(colors)}
    plain = "".join("Y" if p == YELLOW else "B" for p in colors if p not in (BLACK, WHITE, OFF_WHITE))
    print("Selected spiral cells:", serial, "ordinary colors only:", plain)
    cells = {key: scaffold(value, 91) for key, value in labels.items()}
    templates = {key: "".join(value) for key, value in cells.items()}
    for key, template in templates.items():
        print(key, labels[key], "logical cells", len(cells[key]), "fixed raw letters",
              len(template)-template.count("?"), "template", template)
    if args.poster_only:
        return

    dictionary = verify_dictionary()
    record = (ROOT / "analysis/evidence-package-r8.md").read_text()
    rows = record.split("DBBI 13x13 (row-major):\n")[1].splitlines()[:13]
    assert all(re.fullmatch("[abc]{13}", row) for row in rows)
    matrix = "".join(rows)
    blank = "?" * 91
    totals, cuts, misses, letters = matrix_result(matrix, blank, dictionary)
    print("Matrix and length only:", totals, "forced cut/noncut", len(cuts), len(misses),
          "raw letters", letters)
    results = {}
    for key, template in templates.items():
        width_cuts, width_misses = width_only(template, len(matrix), dictionary)
        count, certain, impossible, fixed = matrix_result(matrix, template, dictionary)
        new_cuts, new_misses = certain - cuts, impossible - misses
        results[key] = (count, new_cuts, new_misses, fixed)
        print(key, "widths only, fixed cut/noncut", sorted(width_cuts), sorted(width_misses))
        print(key, "matrix parses", count, "fixed raw letters", 91-fixed.count("?"), fixed)
        print(key, "new cuts", sorted(new_cuts), "new noncuts", sorted(new_misses))
        print(key, "previously discretionary statuses already forced by lengths:",
              sorted(new_cuts & width_cuts), sorted(new_misses & width_misses))
    # The 2023 report singled out the first twenty successful markers, ending at prime 71.
    prefix = "".join(cells["serial"][:71]).ljust(91, "?")
    prefix_count, prefix_cuts, prefix_misses, _ = matrix_result(matrix, prefix, dictionary)
    print("First 20 historical markers + matrix: parses, new cuts/noncuts", prefix_count,
          len(prefix_cuts - cuts), len(prefix_misses - misses))
    assert templates["per-byte"] == templates["serial"][:-1] + "?"
    # The serial parse set is a subset of the per-byte set. Equal sizes prove equality.
    assert results["serial"] == results["per-byte"]

    # Reveal the original field only after all predictions have been calculated.
    source, faed_prefix = check_page()
    assert len(source) == 91 and "".join(dictionary[c] for c in source) == matrix
    decoded = parse_dbbi()
    assert [(n, marks) for n, marks, _ in decoded] == [
        (len(cells[key]), labels[key][:23]) for key in ("serial", "per-byte")]
    observed = set(accumulate(len(dictionary[c]) for c in source))
    for key, template in templates.items():
        count, certain, impossible, fixed = results[key]
        for prediction in (template, fixed):
            assert all(p in ("?", actual) for p, actual in zip(prediction, source, strict=True))
        assert certain <= observed and impossible.isdisjoint(observed)
        ordinary = "".join(c for p, c in zip(template, source) if p == "?")
        payload = iter(ordinary)
        assert "".join(next(payload) if c == "?" else c for c in template) == source
        print(key, "ordinary letters recovered FROM source:", ordinary)
        print(key, "matches plain/serial/per-byte, first 23:",
              [sum(a == b for a, b in zip(labels[key][:23], s[:23], strict=True))
               for s in (plain, labels["serial"], labels["per-byte"])])
    assert (totals, len(cuts), len(misses)) == (3275681815859172405428203770, 48, 0)
    count, certain, impossible, _ = results["serial"]
    assert (count, len(certain), len(impossible)) == (7979472, 20, 51)
    chat = (SOURCES / "puzzlehunt/_pr93/_work/chat_transcript.txt").read_text()
    highlighted = re.search(r"here is dbbi with highlighted primes : ([a-iA-I]{91})", chat)[1]
    assert highlighted.lower() == source
    assert "".join(c.lower() if c.isupper() else "?" for c in highlighted) == templates["serial"]
    post = (SOURCES / "discussions/puzzlehunt/issues/021.md").read_text()
    groups = re.search(r"^d bb ib fb [a-i ]+$", post, re.M)[0].split()
    assert "".join(groups) == source
    group_ends = list(accumulate(map(len, groups)))
    cell_ends = list(accumulate(map(len, cells["serial"])))
    assert group_ends == [cell_ends[0]] + [cell_ends[k-1] for k in range(3, 84) if prime(k)]
    assert faed_prefix == "fa" and all(c[1] == "b" for c in cells.values())
    print("January 2025 groups and April 2026 uppercase marker positions verified.",
          "FAED raw position 2:", faed_prefix[1], "required: b")


if __name__ == "__main__":
    main()
