#!/usr/bin/env python3
"""Replay the source material, enumerate marker parses, and relocate the off-white tile.

Run with Python 3.10+ and Pillow. No network or generated input files are needed.
All bounds printed as [start,end) are zero-based. Marker ranks are one-based.
"""
from collections import Counter
from hashlib import sha256
from itertools import accumulate, groupby
from math import isqrt
from pathlib import Path
import re

from PIL import Image

DATA = Path(__file__).resolve().parents[1] / "data"
ARCHIVE = DATA / "testnetbtc/reference/artifacts"
SAVED = DATA / "testnetbtc/reproduction/results"
COLORS = {(255, 255, 255): "W", (0, 0, 0): "K", (63, 72, 204): "B",
          (255, 242, 0): "Y", (254, 254, 254): "F"}
PINS = {
    "puzzle.png": "38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830",
    "phase3.2.txt": "b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34",
    "phase32_speech.txt": "90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281",
    "dbbi.txt": "71fe46259e270c113529dfaded4b59c59a9dffd826a7202ab07fc498b6a2c5ca",
    "faed.txt": "066191b4aafc114fbca7f0d168382f40129c4ff18490375b689741081d5ef3c2",
    "bifid_full.txt": "0c5d984f90e9baefc09f1d3888e62acbd101f9b0194887e2ae88fc6c9967745e",
}
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"


def checked(path):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == PINS[path.name], path
    return data


def spiral():
    path = []
    r = c = direction = 0
    steps = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for _ in range(196):
        path.append((r, c))
        dr, dc = steps[direction]
        if not (0 <= r+dr < 14 and 0 <= c+dc < 14) or (r+dr, c+dc) in path:
            direction = (direction + 1) % 4
            dr, dc = steps[direction]
        r, c = r+dr, c+dc
    assert len(set(path)) == 196
    return path


def poster():
    path = DATA / "repo-full/puzzle.png"
    assert checked(path) == (ARCHIVE / "images/puzzle.png").read_bytes()
    with Image.open(path) as source:
        assert source.size == (1048, 1556)
        image = source.convert("RGB")
    tiles = []
    for r, c in spiral():
        x, y = 75*c, 75*r
        tile = image.crop((x, y, min(x+75, 1047), min(y+75, 1047)))
        n, rgb = max(tile.getcolors(tile.width*tile.height))
        label = COLORS[rgb]
        if label in "BYF":
            assert n == tile.width*tile.height
        tiles.append(label)
    tiles = "".join(tiles)
    bits = "".join("1" if t in "BK" else "0" for t in tiles)
    url = bytes(int(bits[i:i+8], 2) for i in range(0, 192, 8))
    assert url == b"gsmg.io/theseedisplanted" and bits[192:] == "0000"
    assert [i for i,t in enumerate(tiles) if t in "BY"] == list(range(7, 192, 8))
    assert Counter(tiles) == dict(K=86, W=85, B=15, Y=9, F=1)
    return tiles, url


def fields():
    captures = [DATA / "gsmg.io/salphaseion-page.html",
                *sorted((ARCHIVE / "pages").glob("salphaseion_page_*.html"))]
    bodies = []
    for path in captures:
        area, = re.findall(rb"<textarea\b[^>]*>(.*?)</textarea>", path.read_bytes(), re.S)
        bodies.append(area)
    assert len(bodies) == 3 and len(set(bodies)) == 1
    tokens = bodies[0].split(b" ")
    assert len(tokens) == 1075 and all(len(t) == 1 for t in tokens)
    joined = b"".join(tokens)
    divider = "".join(format(x, "08b") for x in b"matrixsumlist").translate(str.maketrans("01","ab"))
    head, tail = joined.split(divider.encode())
    mid, _, _ = tail.partition(b"z")
    assert head == checked(SAVED / "dbbi.txt") and mid == checked(SAVED / "faed.txt")
    return head.decode(), mid.decode()


def speech_text():
    raw = checked(DATA / "repo-full/phase3-assets/phase3.2.txt")
    assert raw == (ARCHIVE / "plaintexts/phase32_plaintext.bin").read_bytes()
    _, sep, rest = raw.partition(b"One for one, four for one.\r\n\r\n")
    region = rest.split(b"\r\n\r\n", 1)[0]
    assert sep and raw[447:1986] == region and len(region) == 1539
    coded = region.decode("latin1").encode("cp273")
    assert re.fullmatch(b"[a-z]+", coded)
    key = b"thematrixhasyou"
    plain = bytes(97+(key[i % len(key)]-c) % 26 for i,c in enumerate(coded))
    assert plain == checked(SAVED / "phase32_speech.txt")
    return plain.decode()


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


PRIMES = tuple(n for n in range(2, 98) if prime(n))


def parses(raw, first_cell=1):
    """Enumerate to EOF without imposing an endpoint or reading the poster."""
    def visit(i, cell, words):
        if i == len(raw):
            yield words
            return
        choices = ("b", "be") if prime(cell) else (raw[i],)
        for word in choices:
            if raw.startswith(word, i):
                yield from visit(i+len(word), cell+1, words+(word,))
    return list(visit(0, first_cell, ()))


def markers(words):
    return "".join("B" if w == "b" else "Y" for k,w in enumerate(words, 1) if prime(k))


def schedule(tiles):
    return "".join(t for t in tiles if t in "BYF")


def spans(marks, start):
    rows = []
    packed = 0
    for p,t in zip(PRIMES, marks, strict=True):
        end = start+p
        span = None if t == "B" else (packed, packed+p)
        rows.append((p, t, start, end, span))
        start = end
        if span:
            packed += p
    return rows


def bifid(head, mid):
    square = "".join(dict.fromkeys(head.upper()+ALPHABET))
    coords = [divmod(square.index(c), 5) for c in mid.upper()]
    half = len(coords)//2
    pairs = [square[5*r+s]+square[5*c+d]
             for (r,c),(s,d) in zip(coords[:half], coords[half:], strict=True)]
    return square, "".join(pairs)


def dbbi_details(head, mid, marks):
    solutions = sorted(parses(head), key=len)
    assert [len(w) for w in solutions] == [83,84]
    print("Logical cells, marker string, ordinary payload, ordinary b raw offsets")
    for words in solutions:
        occupied = [prime(i) for i in range(1, len(words)+1)]
        payload = "".join(w for w,p in zip(words,occupied) if not p)
        offsets = list(accumulate([0]+[len(w) for w in words]))
        ordinary_b = [o for o,w,p in zip(offsets,words,occupied) if not p and w=="b"]
        print(len(words), markers(words), payload, ordinary_b, "final cells", words[-2:])
        assert "".join(words) == head and len(ordinary_b) == 2
    assert not parses(head, 0) and not parses(mid)
    serial = marks.replace("F","B")
    plain = marks.replace("F","")
    idx = marks.index("F")
    per_byte = plain[:idx]+("B" if plain[idx]=="Y" else "Y")+plain[idx+1:]
    for name, labels in [("plain",plain),("serial",serial),("per-byte",per_byte)]:
        print(name, "matches/23 for 83,84", [sum(a==b for a,b in zip(labels,markers(w))) for w in solutions])
    assert [serial[:23], per_byte[:23]] == [markers(w) for w in solutions]
    return [markers(w) for w in solutions]


def relocation(tiles, speech, mid, targets, start):
    """Keep regular markers and their order. Label F separately for the length statistic."""
    base = schedule(tiles).replace("F", "")
    clean = tiles.replace("F", "W")
    original = tiles.index("F")
    i0 = 8*(original//8)
    byte_sites = [i for i in range(i0,i0+8) if clean[i] == "W"]
    path = spiral()
    neighbors = {path[i] for i,t in enumerate(clean) if t in "BY"}
    print("In-byte sites: offset, (row,col), row-major, spiral parity, adjacent, split widths")
    for i in byte_sites:
        r,c = path[i]
        print(i, (r,c), 14*r+c, i%2, any(abs(r-x)+abs(c-y)==1 for x,y in neighbors),
              (i-i0+1, i0+7-i))
    assert byte_sites == [160,163]
    rows = []
    for gap in range(25):
        seq = base[:gap]+"F"+base[gap:]
        blocks = spans(seq, start)
        p,_,a,b,(u,v) = blocks[gap]
        z = sum(n for n,t,*_ in blocks if t!="B")
        serial = seq.replace("F","B")[:23]
        one_word = [w for w in ("twentythree","sixteen","seven") if w in speech[a:b]]
        rows.append((gap+1,p,z,a,b,u,v,serial==targets[0],serial==targets[1],one_word))
    print("Rank prime zero-total speech[a:b] packed[u:v] fits83 fits84 whole-number-words")
    for row in rows:
        print(*row)
    z_ranks = {r for r,p,z,*_ in rows if z == len(mid)}
    fit_ranks = {row[0] for row in rows if row[7]}
    both = z_ranks & fit_ranks
    print("Ranks giving 570, serial 83, both", sorted(z_ranks), sorted(fit_ranks), sorted(both))
    # Every physical relocation on a modal white tile preserves the binary image.
    sites = [i for i,t in enumerate(clean) if t=="W"]
    rank = lambda i: 1 + sum(t in "BY" for t in clean[:i])
    print("Physical cells, incl 4 pad bits, giving 570 / serial83 / both:",
          len(sites), *[ [i for i in sites if rank(i) in rs] for rs in (z_ranks,fit_ranks,both)])
    assert both == {21} and [i for i in sites if rank(i) in both] == byte_sites
    for k,target in enumerate(targets):
        for label in "BY":
            hits = [g+1 for g in range(25) if (base[:g]+label+base[g:])[:23] == target]
            print("Insertion as", label, "endpoint", 83+k, "ranks", hits)
    print("Ordinal 479, versus after 479 letters:", speech[start-1:start+9], speech[start:start+10])
    print("Physical FE weights in traversal, display-row and display-column order:",
          *[PRIMES[sorted(neighbors | {path[original]}, key=key).index(path[original])]
            for key in (path.index,lambda rc:rc,lambda rc:rc[::-1])])


def main():
    tiles,url = poster()
    head,mid = fields()
    speech = speech_text()
    marks = schedule(tiles)
    plain = marks.replace("F","")
    start = sum(p for p,t in zip(PRIMES,plain) if t=="Y")
    assert sum(PRIMES[:-1])-start == 484
    square,decoded = bifid(head,mid)
    assert decoded.encode() == checked(SAVED / "bifid_full.txt")
    print(url.decode(), marks, "24-marker Y,B:", start, sum(PRIMES[:-1])-start)
    rows = spans(marks,start)
    print("Rank, prime, marker, speech bounds, packed bounds, speech text")
    for rank,(p,t,a,b,s) in enumerate(rows,1):
        print(rank,p,t,(a,b),s,speech[a:b])
    selected = [s for selected,group in groupby(rows,lambda row: row[4] is not None)
                if selected for s in [list(group)]]
    print("Merged speech spans:",[(g[0][2],g[-1][3]) for g in selected])
    assert rows[-1][3] == len(speech) and rows[-1][4][1] == len(mid)
    print("Square, header:", square, decoded[:7])
    targets = dbbi_details(head,mid,marks)
    relocation(tiles,speech,mid,targets,start)


if __name__ == "__main__":
    main()
