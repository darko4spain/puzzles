"""One fixed poster-to-DBBI prediction and two necessary conditions for a triangle model."""

from collections import Counter
from itertools import combinations
from math import isqrt
from pathlib import Path

from PIL import Image

from fresh_artifact_checks import spiral


DATA = Path(__file__).resolve().parents[1] / "data"
EDGES = tuple(combinations(range(14), 2))  # Strict upper triangle, row-major.
BLACK, WHITE = (0, 0, 0), (255, 255, 255)
BLUE, YELLOW = (63, 72, 204), (255, 242, 0)


def poster_prediction():
    image = Image.open(DATA / "repo-full/puzzle.png").convert("RGB")
    plain = {}
    marked = set()
    for r, c in spiral(14):
        x, y = 75 * c, 75 * r
        # Stay inside the grid. The last column/row has slightly less painted area.
        colors = image.crop((x, y, min(x + 75, 1047), min(y + 75, 1047))).getcolors()
        if len(colors) == 1:
            rgb = colors[0][1]
            if rgb in (BLACK, WHITE):
                plain[r, c] = "K" if rgb == BLACK else "W"
            if rgb in (BLUE, YELLOW):
                marked.add((r, c))
    primes = [n for n in range(2, 100) if all(n % d for d in range(2, isqrt(n) + 1))]
    ordered_marks = [cell for cell in spiral(14) if cell in marked]
    assert len(ordered_marks) == 24 and all(r != c for r, c in marked)
    labels = dict(zip(ordered_marks, primes[:len(marked)], strict=True))
    prediction = tuple(labels.get((r, c), 0) + labels.get((c, r), 0) for r, c in EDGES)
    ordinary = Counter(plain[r, c] + plain[c, r] for r, c in EDGES
                       if (r, c) in plain and (c, r) in plain)
    return prediction, ordinary


def published_target():
    html = (DATA / "gsmg.io/salphaseion-page.html").read_text()
    tokens = html.partition("<textarea")[2].partition(">")[2].split(None, 91)[:91]
    assert len(tokens) == 91 and all(len(t) == 1 and t in "abcdefghi" for t in tokens)
    return tuple(ord(t) - ord("a") + 1 for t in tokens)


if __name__ == "__main__":
    prediction, ordinary = poster_prediction()
    print("Forward prediction:", ",".join(map(str, prediction)))
    print("Prediction total, zero entries:", sum(prediction), prediction.count(0))
    target = published_target()
    matches = [i for i, (p, t) in enumerate(zip(prediction, target, strict=True), 1) if p == t]
    print("Exact, matching positions (one-based):", prediction == target, matches)
    print("Position 14 (prediction, target):", prediction[13], target[13])
    print("Target sum, multiplicities:", sum(target), Counter(target))
    print("Ordered pairs of uniformly black/white tiles:", ordinary)

    labels = dict(zip(EDGES, target, strict=True))
    # This identity follows from a cancellative endpoint sum, independently of
    # the values on the 14 vertices. Target comparisons only falsify the model.
    print("Edges (1,3), (1,4), (2,3), (2,4):",
          [labels[edge] for edge in [(0, 2), (0, 3), (1, 2), (1, 3)]])
