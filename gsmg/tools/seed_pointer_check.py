"""Reproduce the GSMG backward-reference checks, offline, from captured artifacts."""

import argparse
import json
import re
from collections import Counter
from hashlib import sha256
from itertools import product
from math import isqrt
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "data/testnetbtc/reference/artifacts"
PRIMES = [n for n in range(2, 197) if all(n % d for d in range(2, isqrt(n) + 1))]
POSTER = ARCH / "images/puzzle.png"
FE = (254,) * 3
BLUE, YELLOW = (63, 72, 204), (255, 242, 0)


def poster():
    assert POSTER.read_bytes() == (ROOT / "data/repo-full/puzzle.png").read_bytes()
    im = Image.open(POSTER).convert("RGB")
    board = np.array([(r, c) for r, c in product(range(14), repeat=2)]).reshape(
        14, 14, 2
    )
    order = []
    while board.size:
        order.extend((int(r), int(c)) for r, c in board[:, 0])
        board = np.rot90(board[:, 1:], -1)
    colors = []
    for r, c in order:
        tile = im.crop((75 * c, 75 * r, min(75 * c + 75, im.width), 75 * r + 75))
        colors.append(max(tile.getcolors(5625))[1])
    bits = "".join("1" if c in (BLUE, (0, 0, 0)) else "0" for c in colors)
    assert bits[192:] == "0000"
    url = bytes(int(bits[i : i + 8], 2) for i in range(0, 192, 8))
    qr_image = cv2.copyMakeBorder(
        np.array(im)[1289:1520, 1:232],
        35,
        35,
        35,
        35,
        cv2.BORDER_CONSTANT,
        value=(255, 255, 255),
    )
    qr = cv2.QRCodeDetector().detectAndDecode(qr_image)[0]
    assert [i for i, c in enumerate(colors) if c in (BLUE, YELLOW)] == list(
        range(7, 192, 8)
    )
    assert all((colors[8 * i + 7] == BLUE) == bool(ch & 1) for i, ch in enumerate(url))
    return order, colors, bits, url, qr


def fields():
    copies = []
    for p in sorted((ARCH / "pages").glob("salphaseion_page*.html")):
        soup = re.search(
            r"<textarea\b[^>]*>(.*?)</textarea>",
            p.read_text(),
            re.DOTALL | re.IGNORECASE,
        )[1]
        copies.append("".join(soup.split()))
    assert len(set(copies)) == 1
    soup = copies[0]
    label_bits = "".join(f"{ch:08b}" for ch in b"matrixsumlist").translate(
        str.maketrans("01", "ab")
    )
    assert soup.count(label_bits) == 1
    head, rest = soup.split(label_bits)
    mid = re.match("[a-i]+", rest)[0]
    assert len(head) == 91 and rest[len(mid)] == "z"
    return head, mid


def endpoint(head, schedule, f_token):
    pos = 0
    markers = iter(schedule)
    for cell in range(1, len(head) + 1):
        if cell in PRIMES:
            mark = next(markers)
            token = f_token if mark == "F" else ("be" if mark == "Y" else "b")
            if not head.startswith(token, pos):
                return None
            pos += len(token)
        else:
            pos += 1
        if pos == len(head):
            return cell


def insertion_test(head, regular, length):
    for token, count_f in product(("b", "be"), (True, False)):
        parse, weight = {}, {}
        for gap in range(len(regular) + 1):
            schedule = regular[:gap] + "F" + regular[gap:]
            endpoint_cell = endpoint(head, schedule, token)
            total = sum(
                p
                for p, c in zip(PRIMES, schedule)
                if c == "Y" or (count_f and c == "F")
            )
            if endpoint_cell:
                parse[gap + 1] = (endpoint_cell, total)
            if total == length:
                weight[gap + 1] = total
        both = sorted(parse.keys() & weight.keys())
        print(
            "F token / weighted",
            token,
            count_f,
            "HEAD fits",
            parse,
            "length fits",
            list(weight),
            "joint",
            both,
        )
        if token == "b" and count_f:
            yield from both


def margin_multiplicity(url, order, start):
    # With all other cells fixed, additive row/column contributions need only
    # match inside the four-byte window. Base 32 packs 28 exact small counts.
    def margins(ch, cells):
        return sum(
            (1 << (5 * int(r))) + (1 << (5 * (14 + int(c))))
            for bit, (r, c) in enumerate(cells)
            if ch & (128 >> bit)
        )

    contributions = []
    for i in range(start, start + 4):
        cells = order[8 * i : 8 * i + 8]

        contributions.append(
            {ch: margins(ch, cells) for ch in range(97, 123) if (ch ^ url[i]) & 1 == 0}
        )
    target = sum(table[ch] for table, ch in zip(contributions, url[start : start + 4]))
    a, b, c, d = (list(table.values()) for table in contributions)
    left = Counter(x + y for x, y in product(a, b))
    return sum(left[target - x - y] for x, y in product(c, d))


def main(bitcoin_source):
    order, colors, bits, url, qr = poster()
    print(
        "Poster SHA-256",
        sha256(POSTER.read_bytes()).hexdigest(),
        "spiral",
        url,
        "QR",
        qr,
    )
    head, mid = fields()
    q = "".join(dict.fromkeys(head.upper())) + "KLMNOPQRSTUVWXYZ"
    pairs = {
        (a, b): q[5 * (q.index(a) // 5) + q.index(b) // 5]
        + q[5 * (q.index(a) % 5) + q.index(b) % 5]
        for a, b in product(q[:9], repeat=2)
    }
    mid = mid.upper()
    prefix = "".join(pairs[a, b] for a, b in zip(mid[:4], mid[len(mid) // 2 :][:4]))
    assert prefix == "BTCSEEDD"
    print("HEAD order", q[:9], "MID length", len(mid), "prefix", prefix)
    for word in ("BTCSEED", "BADSEED", "SEED"):
        print(
            "Representable in historical square",
            word,
            all(
                any(x.startswith(word[i : i + 2]) for x in pairs.values())
                for i in range(0, len(word), 2)
            ),
        )
    regular = "".join("B" if ch & 1 else "Y" for ch in url)
    print(
        "24-marker weights",
        {c: sum(p for p, m in zip(PRIMES, regular) if m == c) for c in "YB"},
    )
    (predicted,) = list(insertion_test(head, regular, len(mid)))
    lo = 8 * (predicted - 1)
    zeroes = [k for k in range(lo, lo + 7) if bits[k] == "0"]
    print(
        "Predicted byte",
        predicted,
        "eligible zero bits and coordinates",
        [(k, order[k]) for k in zeroes],
    )
    (actual,) = [i for i, c in enumerate(colors) if c == FE]
    assert (
        actual in zeroes
        and 1 + sum(c in (BLUE, YELLOW) for c in colors[:actual]) == predicted
    )
    observed = [c for c in colors if c in (BLUE, YELLOW, FE)]
    sums = {
        c: sum(p for p, m in zip(PRIMES, observed) if m == c)
        for c in (BLUE, YELLOW, FE)
    }
    assert (sums[BLUE], sums[YELLOW], sums[FE]) == (490, 497, 73)
    print("Observed prime sums blue, yellow, off-white", list(sums.values()))
    r, c = map(int, order[actual])
    tile = (
        Image.open(POSTER)
        .convert("RGB")
        .crop((75 * c, 75 * r, 75 * (c + 1), 75 * (r + 1)))
    )
    assert tile.getcolors() == [(5625, FE)]
    print("Observed FE", actual, (r, c))
    corrected = list(regular)
    corrected[actual // 8] = "B" if corrected[actual // 8] == "Y" else "Y"
    print("Competing per-byte XOR endpoint", endpoint(head, corrected, "b"))
    print(
        "Four-letter windows as (zero-based start, multiplicity) given both margins and parity",
        [
            (i, margin_multiplicity(url, order, i))
            for i in range(len(url) - 3)
            if url[i : i + 4].isalpha()
        ],
    )
    # A rectangle switch inside 'seed' leaves every row and column sum unchanged.
    flipped_bits = [
        i for i, rc in enumerate(order) if rc in {(7, 2), (8, 2), (7, 11), (8, 11)}
    ]
    switched = bytearray(url)
    for i in flipped_bits:
        switched[i // 8] ^= 128 >> (i % 8)
    assert margin_multiplicity(url, order, url.index(b"seed")) == 2
    assert bytes(switched) == url.replace(b"seed", b"sceb")
    print("Margin-preserving rectangle switches spiral bits", flipped_bits)
    altered = url.replace(b"seed", b"weed")
    assert all((x ^ y) & 1 == 0 for x, y in zip(url, altered))
    print(
        "Single-bit parity-preserving change at",
        [i for i in range(192) if (url[i // 8] ^ altered[i // 8]) & (128 >> (i % 8))],
    )
    msgs = json.JSONDecoder().raw_decode(
        (ROOT / "data/telegram/sowut-data.js").read_text().split("=", 1)[1]
    )[0]
    msg = {m["id"]: m["text"] for m in msgs["messages"]}
    assert qr == msg[4912].split()[0]
    master = "".join(msg[8446].split())[::-1]
    print(
        "Creator hint", int(master, 2).to_bytes(len(master) // 8, "big").decode()[:66]
    )
    print("First-piece hint", msg[1710], "\nAnother-door hint", msg[8000])
    lyric = b"theflowerblossomsthroughwhatseemstobeaconcretesurface"
    assert sha256(lyric).hexdigest() == msg[225]
    footer = sha256(
        ("GSMGIO5BTCPUZZLECHALLENGE" + qr.split("/")[-1]).encode()
    ).hexdigest()
    index = (
        ROOT / "data/testnetbtc/sources/naddiseo/_pr15/neo/materials/wayback/INDEX.tsv"
    )
    (capture,) = [
        line.split("\t")
        for line in index.read_text().splitlines()
        if line.startswith("20241123015038\t") and footer in line
    ]
    assert capture[1] == "https_gsmg.io_" + footer
    assert (
        sha256(
            (ARCH / "pages/salphaseion_page_2024-11-23.html").read_bytes()
        ).hexdigest()
        == capture[5]
    )
    print("Footer hash matches indexed SalPhaseIon HTML", footer)
    raw = (ARCH / "plaintexts/phase32_plaintext.bin").read_bytes()
    assert (
        sha256(raw).hexdigest()
        == "b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34"
    )
    cipher = raw[447:1986].decode("latin1").encode("cp273")
    speech = "".join(
        chr(97 + (b"thematrixhasyou"[i % 15] - c) % 26) for i, c in enumerate(cipher)
    )
    print(
        "Architect",
        len(speech),
        speech.index("returntothesourcecodes"),
        [m.start() for m in re.finditer("privatekey", speech)],
    )
    assert len(speech) - speech.index("privatekey") == sum(PRIMES[:25]) == 1060
    genesis = next(
        (ROOT / "data/floflo").rglob(
            "caesarcoder-genesis-block-wallet-puzzle-947ksats/data/genesis-block.hex"
        )
    )
    data = bytes.fromhex(genesis.read_text())

    def hash256(b):
        return sha256(sha256(b).digest()).digest()

    assert data[80] == 1 and hash256(data[81:]) == data[36:68]
    assert (
        hash256(data[:80])[::-1].hex()
        == "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"
    )
    assert data[123:131] == bytes.fromhex("04ffff001d010445")
    print("Genesis headline", data[131:200].decode())
    if bitcoin_source:
        src = bitcoin_source.read_bytes()
        assert (
            sha256(src).hexdigest()
            == "17edc08b38af48087e501166bad6ce6561d64b56eedbc2218355c95f86da1e7a"
        )
        literal = re.search(rb"486604799 4 0x([A-F0-9]+)", src.splitlines()[1615])[
            1
        ].decode()
        assert bytes.fromhex(literal)[::-1] == data[131:200]
        print("Revision 133, line 1616 matches all 69 headline bytes in reverse order")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--bitcoin-source",
        type=Path,
        help="optional verbatim main.cpp from Bitcoin SVN r133",
    )
    main(parser.parse_args().bitcoin_source)
