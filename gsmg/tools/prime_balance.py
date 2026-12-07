"""Replay the signed prime sums and test their readings against the local GSMG envelopes.

Run with the project's Python, Pillow and cryptography. No network access is used.
"""

import re
from base64 import b64decode, b64encode
from bisect import bisect_right
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import accumulate, combinations, pairwise, product
from math import comb, factorial
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from fresh_artifact_checks import prime, spiral
from marker21_rgb import BLUE, OFF_WHITE, URL, WHITE, YELLOW, parse_dbbi, poster_cells
from oracle import decrypt, evp_bytes_to_key, printable_ratio
from round57_bifid_provenance import input_fields, square

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "data/testnetbtc/reference/artifacts"
SAVED = ROOT / "data/testnetbtc/reproduction/results"
PRIMES = tuple(p for p in range(2, 98) if prime(p))
FORMS = ("literal", "hex", "raw", "hex-of-hex", "raw-of-hex", "hex-of-raw", "raw-of-raw")
NAMES = {"p32": "p32_trailing", "sal": "salph_inner", "cosmic": "cosmic"}
REVERSE_BITS = bytes(int(f"{n:08b}"[::-1], 2) for n in range(256))


def balances(colors):
    return list(accumulate(p * {"B": 1, "Y": -1, "F": 0}[c] for p, c in zip(PRIMES, colors)))


def next_byte_predictions(colors):
    """Derive candidate next-byte offsets using only the ordinary marker signs."""
    for k, s in enumerate(balances(colors), 1):
        bit = s - 8 * k
        if 0 <= bit < (4 if k == len(colors) else 7):
            with_fe = colors[:k] + "B" + colors[k:]
            returns = [j for j, v in enumerate(balances(with_fe), 1) if j > k + 1 and v == s]
            yield k, s, returns


def located_cells(url):
    colors = "".join("B" if c & 1 else "Y" for c in url)
    return [
        (k, s, r)
        for k, s, r in next_byte_predictions(colors)
        if k == len(url) or not (url[k] & (128 >> (s % 8)))
    ]


def permutation_control(url):
    """Keep the domain fixed. Count *all* permutations of the path's letter occurrences."""
    prefix, suffix = url.split(b"/")
    prefix += b"/"
    pools = {tag: tuple(c for c in suffix if ("B" if c & 1 else "Y") == tag) for tag in "BY"}

    @cache
    def misses(pool, bits):
        # All listed locations must contain a 1-bit to miss every proposed white cell.
        if not bits:
            return factorial(len(pool))
        return sum(
            misses(pool[:i] + pool[i + 1 :], bits[1:])
            for i, c in enumerate(pool)
            if c & (128 >> bits[0])
        )

    def misses_all(signs, predictions):
        bits = {"B": [], "Y": []}
        for k, s, _ in predictions:
            bit = s % 8
            if k == len(url) or (k < len(prefix) and not prefix[k] & (128 >> bit)):
                return 0
            if k >= len(prefix):
                bits[signs[k]].append(bit)
        return misses(pools["B"], tuple(sorted(bits["B"]))) * misses(
            pools["Y"], tuple(sorted(bits["Y"]))
        )

    totals = Counter()
    per_order = factorial(len(pools["B"])) * factorial(len(pools["Y"]))
    prefix_signs = "".join("B" if c & 1 else "Y" for c in prefix)
    for blue in combinations(range(len(suffix)), len(pools["B"])):
        signs = prefix_signs + "".join("B" if k in blue else "Y" for k in range(len(suffix)))
        sites = list(next_byte_predictions(signs))
        lattice = [site for site in sites if site[1] % 2]
        for name, group in (
            ("white", sites),
            ("white and odd", lattice),
            ("white, odd, returns", [site for site in lattice if site[2]]),
        ):
            totals[name] += per_order - misses_all(signs, group)
    denominator = comb(len(suffix), len(pools["B"])) * per_order
    assert denominator == factorial(len(suffix))
    print("Exact shuffled-path rates:", {k: f"{v / denominator:.6%}" for k, v in totals.items()})


def complete_dbbi(body_length, poster_signs):
    # Neither the poster signs nor its last two colours enter the enumeration.
    fits = []
    for size, signs, _ in parse_dbbi():
        subtotal = sum(p for p, c in zip(PRIMES, signs) if c == "B")
        outcomes = {}
        for tail in product("BY", repeat=2):
            ending = "".join(tail)
            extra = sum(p for p, c in zip(PRIMES[len(signs) :], ending, strict=True) if c == "B")
            outcomes[ending] = subtotal + extra
            if subtotal + extra == body_length:
                fits.append((size, signs + ending))
        print(f"DBBI {size} cells, blue subtotal {subtotal}, completed totals {outcomes}")
    assert len(fits) == 1 and fits[0][1] == poster_signs
    print("DBBI completion matches poster:", fits[0][0], fits[0][1][-2:])


def layout(colors, mid, plain):
    palette = {BLUE: "B", YELLOW: "Y", OFF_WHITE: "F"}
    marks = [(s, palette[c]) for s, c in enumerate(colors) if c in palette]
    labels = "".join(c for _, c in marks)
    bare = labels.replace("F", "")
    assert bare == "".join("B" if c & 1 else "Y" for c in URL)
    assert plain.startswith("BTCSEED")
    desired = (len(mid), len(plain) - len("BTCSEED"))
    allowed = []
    for k in range(len(bare) + 1):
        hypothetical = bare[:k] + "F" + bare[k:]
        sums = tuple(
            sum(p for p, c in zip(PRIMES, hypothetical, strict=True) if c in group)
            for group in ("YF", "BF")
        )
        if sums == desired:
            allowed.append(k + 1)
    fixed = list(located_cells(URL))
    cell = colors.index(OFF_WHITE)
    assert fixed == [(20, cell, [24])] and allowed == [21]
    candidates = [
        i
        for i, c in enumerate(colors)
        if c in (WHITE, OFF_WHITE) and sum(s < i for s, t in marks if t != "F") + 1 in allowed
    ]
    print(
        "Predicted FE weight/rank, eligible spiral sites, observed (row,col):",
        sum(desired) - sum(PRIMES),
        allowed,
        candidates,
        list(spiral(14))[cell],
    )
    print("URL-only predictions (completed bytes, predicted site, later return step):", fixed)
    print("Signed sums with FE as blue:", balances(labels.replace("F", "B")))
    permutation_control(URL)
    complete_dbbi(desired[1], labels.replace("F", "B"))
    return marks, labels


def pw_forms(data):
    raw = sha256(data).digest()
    hex1 = raw.hex().encode()
    two_hex = sha256(hex1).digest()
    two_raw = sha256(raw).digest()
    return dict(
        zip(
            FORMS,
            (data, hex1, raw, two_hex.hex().encode(), two_hex, two_raw.hex().encode(), two_raw),
            strict=True,
        )
    )


def witnesses(data):
    candidates = {
        "ASCII": data,
        "bit-reversed bytes": data.translate(REVERSE_BITS),
        "reversed bitstream": data.translate(REVERSE_BITS)[::-1],
        "EBCDIC": data.decode("cp273").encode("utf-8"),
    }
    try:
        candidates["p32 inverse codepage"] = data.decode("latin1").encode("cp273")
    except UnicodeEncodeError:
        pass
    flags = [label for label, b in candidates.items() if printable_ratio(b) >= 0.85]
    if any(tag in data for tag in (b"Salted__", b"U2FsdGVkX1", b"gsmg.io/", b"\x89PNG\r\n\x1a\n")):
        flags.append("embedded signature")
    return flags


def controls():
    phrase = b"jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple"
    encoded = (ARCH / "envelopes/phase32.b64.txt").read_text()
    raw = (SAVED / "phase32_plaintext.bin").read_bytes()
    assert decrypt(encoded, pw_forms(phrase)["hex"], "sha256") == raw
    # Feed a binary first answer through the very same forms and decryptor as the linked-envelope test.
    answer = bytes(range(128, 207))
    expected = b"the second stage opened"
    for form in ("hex-of-hex", "hex-of-raw", "hex"):
        salt = b"GSMGtest"
        key, iv = evp_bytes_to_key(pw_forms(answer)[form], salt, "sha256")
        enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
        pad = 16 - len(expected) % 16
        ct = enc.update(expected + bytes([pad]) * pad) + enc.finalize()
        blob = b64encode(b"Salted__" + salt + ct).decode()
        assert [
            (f, pt)
            for f, pw in pw_forms(answer).items()
            if (pt := decrypt(blob, pw, "sha256")) == expected
        ] == [(form, expected)]
    print("Controls passed: actual phase 3.2 plaintext; binary-answer and double-hash fixtures")
    return raw


def autokey(ciphertext, primer, alphabet, feedback):
    key = [alphabet.index(c) for c in primer.upper()]
    out = []
    for i, c in enumerate(ciphertext.upper()):
        encrypted = alphabet.index(c)
        clear = (encrypted - key[i]) % len(alphabet)
        out.append(alphabet[clear])
        key.append(clear if feedback == "plaintext" else encrypted)
    return "".join(out)


def speech_word_readings(speech, labels, ends, lists):
    source = (ROOT / "data/testnetbtc/sources/puzzlehunt/README.md").read_text()
    passage = re.search(r"`{3}\s*\n(YOUR LIFE IS THE SUM .*?)`{3}", source, re.DOTALL)[1]
    words = re.findall("[a-z]+", passage.lower().replace("'", ""))
    assert "".join(words) == speech
    word_ends = list(accumulate(map(len, words)))
    selected = {}
    for label, values in lists.items():
        for base in (0, 1):
            if all(0 <= v - base < len(words) for v in values):
                selected[f"{label}/word index {base}"] = [words[v - base] for v in values]
    for group in ("BYF", "YF", "BF", "Y", "B", "F"):
        selected[f"last finished word/{group}"] = [
            words[bisect_right(word_ends, end) - 1]
            for c, end in zip(labels, ends[1:], strict=True)
            if c in group
        ]
    for label, reading in selected.items():
        for sep in ("", " "):
            yield f"{label}/words/{sep!r}", sep.join(reading)
        yield f"{label}/initials", "".join(w[0] for w in reading)
        yield f"{label}/last letters", "".join(w[-1] for w in reading)


def reference_inputs(blocks, marked, plain, grid):
    """Rebuild the forty inputs shown in the pasted experiment from the local artifacts."""
    labels = [c for _, c in marked]
    chosen = [c == "B" for c in labels]
    frame = "".join(blocks)
    values = [frame, frame[:-1]]
    for keep in (True, False):
        values.append("".join(b for b, blue in zip(blocks, chosen, strict=True) if blue == keep))
    for keep, fill in ((True, "0"), (True, "o"), (False, "0")):
        values.append(
            "".join(
                b if blue == keep else fill * len(b) for b, blue in zip(blocks, chosen, strict=True)
            )
        )
    paths = list(spiral(14))
    sequences = []
    for positions in (marked, [m for m in marked if m[1] != "F"]):
        weighted = [(paths[s], p) for (s, _), p in zip(positions, PRIMES)]
        rows, cols = [
            [sum(p for pos, p in weighted if pos[axis] == k) for k in range(14)] for axis in (0, 1)
        ]
        sequences.extend([rows, cols, rows + cols, cols + rows])
    bounds = list(
        accumulate((p for p, c in zip(PRIMES, labels, strict=True) if c != "B"), initial=0)
    )
    for weights in (
        [ord(c) - 64 for c in plain],
        [grid.index(c) for c in plain],
        [int(i % 2 == 1 and c not in "IO") for i, c in enumerate(plain)],
    ):
        sequences.append([sum(weights[a:b]) for a, b in pairwise(bounds)])
    for seq in sequences:
        values.extend(sep.join(map(str, seq)) for sep in ("", ",", " "))
    assert len(set(values)) == len(values) == 40
    return values


def return_loop_inputs(labels, blocks, plain):
    """Take the first return to the predicted tile and pair its equal positive and negative spans."""
    ((k, site, (end,)),) = located_cells(URL)
    blue_side = labels.replace("F", "B")
    positive = [i for i in range(k, end) if blue_side[i] == "B"]
    negative = [i for i in range(k, end) if blue_side[i] == "Y"]
    assert labels[k] == "F" and site == balances(labels[:k])[-1]
    assert sum(PRIMES[i] for i in positive) == sum(PRIMES[i] for i in negative) == 162
    for name, value in (
        ("balance", str(site)),
        ("URL prefix", URL[:k]),
        ("URL byte", URL[k : k + 1]),
    ):
        yield name, value

    def packed(indices, group, skip):
        pieces = []
        for i in indices:
            start = skip + sum(p for c, p in zip(labels[:i], PRIMES) if c in group)
            pieces.append(plain[start : start + PRIMES[i]])
        return "".join(pieces)

    for name, left, right in (
        ("speech", "".join(blocks[i] for i in positive), "".join(blocks[i] for i in negative)),
        ("Bifid", packed(positive, "BF", 7), packed(negative, "YF", 0)),
    ):
        assert len(left) == len(right) == 162
        if name == "Bifid":
            assert left == plain[408:570] and right == plain[311:473]
        a, b = left.encode(), right.encode()
        for direction, x, y in (("BY", a, b), ("YB", b, a)):
            hx, hy = sha256(x).digest(), sha256(y).digest()
            for kind, value in (
                ("side", x),
                ("join", x + y),
                ("alternate", b"".join(bytes(t) for t in zip(x, y, strict=True))),
                ("xor", bytes(i ^ j for i, j in zip(x, y, strict=True))),
                ("hashes", hx + hy),
                ("hashes hex", (hx + hy).hex()),
                ("hash xor", bytes(i ^ j for i, j in zip(hx, hy, strict=True))),
                (
                    "alphabet difference",
                    bytes(97 + (i - j) % 26 for i, j in zip(x, y, strict=True)),
                ),
            ):
                yield f"return loop/{name}/{direction}/{kind}", value


def extract_material(head, mid, marked, labels, plain, raw):
    objects = {}

    def add(name, value):
        if isinstance(value, str):
            value = value.encode()
        objects.setdefault(value, name)

    bare = labels.replace("F", "")
    start = sum(p for p, c in zip(PRIMES, bare) if c == "Y")
    speech = (SAVED / "phase32_speech.txt").read_text()
    encoded = raw[447:1986]
    beaufort = encoded.decode("latin1").encode("cp273")
    assert (
        bytes(97 + (b"thematrixhasyou"[i % 15] - c) % 26 for i, c in enumerate(beaufort))
        == speech.encode()
    )
    ends = list(accumulate(PRIMES, initial=start))
    blocks = [speech[a:b] for a, b in pairwise(ends)]
    assert ends[-1] == len(speech) and speech.startswith("privatekey", start)
    for i, value in enumerate(reference_inputs(blocks, marked, plain, square(head))):
        add(f"reference/{i}", value)
    for name, value in return_loop_inputs(labels, blocks, plain):
        add(name, value)
    # Representations available to someone working only from phase 3.2 and the poster.
    for name, source in (
        ("speech", speech.encode()),
        ("Beaufort", beaufort),
        ("stored bytes", encoded),
    ):
        for mask in ("BYF", "B", "YF", "BF", "Y", "F"):
            add(
                name + "/" + mask,
                b"".join(source[a:b] for c, a, b in zip(labels, ends, ends[1:]) if c in mask),
            )
    index_lists = {}
    for label, rep in (
        ("bare", bare),
        ("neutral", labels),
        ("FE blue", labels.replace("F", "B")),
        ("FE yellow", labels.replace("F", "Y")),
    ):
        values = balances(rep)
        index_lists[label] = values
        for sep in ("", ",", " "):
            add("signed sums/" + label + "/" + repr(sep), sep.join(map(str, values)))
        # Signed offsets from the known 479 anchor always remain inside the speech.
        for anchor, source, name in (
            (start, speech, "anchored speech"),
            (0, speech, "speech"),
            (0, mid, "FAED"),
            (0, plain, "Bifid"),
        ):
            for base in (0, 1):
                indices = [anchor + v - base for v in values]
                if all(0 <= i < len(source) for i in indices):
                    add(f"{label}/{name}/base{base}", "".join(source[i] for i in indices))

    rows, cols = [], []
    cell_coords = list(spiral(14))
    for sel in ("BYF", "YF", "BF", "B", "Y"):
        selected = [
            (cell_coords[s], p) for (s, c), p in zip(marked, PRIMES, strict=True) if c in sel
        ]
        rows.append([sum(p for pos, p in selected if pos[0] == j) for j in range(14)])
        cols.append([sum(p for pos, p in selected if pos[1] == j) for j in range(14)])
    sums = {}
    for direction, lists in (("rows", rows), ("cols", cols)):
        for sel, values in zip(("all", "YF", "BF", "B", "Y"), lists, strict=True):
            index_lists[direction + "/" + sel] = values
            for sep in ("", ",", " "):
                key = f"{direction}/{sel}/{sep!r}"
                sums[key] = sep.join(map(str, values))
                add(key, sums[key])
    for name, value in speech_word_readings(speech, labels, ends, index_lists):
        add(name, value)

    payloads = {size: ordinary for size, _, ordinary in parse_dbbi()}
    payload = payloads[83]
    assert len(payload) == 60
    indices = [ord(c) - ord("a") for c in payload]  # 1..9 letter values used as one-based indices
    overlap = {}
    for mask, stream, skip, name in (
        ("YF", mid, 0, "FAED"),
        ("YF", plain, 0, "Bifid"),
        ("BF", plain[7:], 7, "body"),
    ):
        cursor = 0
        packed = []
        woven = []
        for color, p, original in zip(labels, PRIMES, blocks, strict=True):
            if color in mask:
                piece = stream[cursor : cursor + p]
                assert len(piece) == p
                if color == "F":
                    print(name, "FE interval:", skip + cursor, skip + cursor + p)
                    overlap[name] = piece
                cursor += p
                packed.append(piece)
                woven.append(piece)
            else:
                woven.append(original)
        assert cursor == len(stream)
        frame = "".join(woven)
        for representation in ("original", "lower"):
            pieces = packed if representation == "original" else [s.lower() for s in packed]
            digests = [sha256(s.encode()).digest() for s in pieces]
            add(f"{name}/per-prime hashes/{representation}/raw", b"".join(digests))
            add(f"{name}/per-prime hashes/{representation}/hex", b"".join(digests).hex())
        for tag, value in (
            ("frame", frame),
            ("all lower", frame.lower()),
            ("all upper", frame.upper()),
            ("original prefix + frame", speech[:start] + frame),
            ("original prefix + lower frame", speech[:start] + frame.lower()),
        ):
            add(name + "/" + tag, value)
        for axis, values in (("rows", rows[0]), ("cols", cols[0])):
            for base in (0, 1):
                add(f"{name}/frame/{axis}/base{base}", "".join(frame[i - base] for i in values))
        if mask == "YF":
            for src, parts in (
                (name, packed),
                ("zero speech", [v for v, c in zip(blocks, labels) if c in mask]),
            ):
                for order, digits in (
                    ("10x6", indices),
                    ("6x10 transpose", [indices[10 * j + i] for i in range(10) for j in range(6)]),
                ):
                    for side in ("left", "right"):
                        picks = "".join(
                            part[d if side == "left" else -d - 1]
                            for i, part in enumerate(parts)
                            for d in digits[6 * i : 6 * i + 6]
                        )
                        add(f"DBBI/{src}/{order}/{side}", picks)
    a, b = overlap["Bifid"], overlap["body"]
    print(
        "FE agreement, same orientation:",
        sum(x == y for x, y in zip(a, b, strict=True)),
        "/",
        len(a),
    )
    print("FE alphabets as multisets equal:", Counter(a) == Counter(b))
    for name, value in overlap.items():
        add("FE/" + name, value)
    # BTCSEED as an actual autokey primer. Standard Vigenere known-answer vector.
    alphabet26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    assert autokey("QNXEPVYTWTWP", "QUEENLY", alphabet26, "plaintext") == "ATTACKATDAWN"
    assert autokey("QIMHO", "KEY", alphabet26, "ciphertext") == "GEORG"
    matched_speech = trials = 0
    for mask, part in (("YF", plain), ("BF", plain[7:])):
        aligned = "".join(v for c, v in zip(labels, blocks) if c in mask).upper()
        for alphabet in (alphabet26, square(head)):
            expected = aligned if len(alphabet) == 26 else aligned.replace("J", "I")
            for key in ("BTCSEED", head, payload, payloads[84]):
                for feedback in ("plaintext", "ciphertext"):
                    result = autokey(part, key, alphabet, feedback)
                    add(f"autokey/{mask}/{len(alphabet)}/{len(key)}/{feedback}", result)
                    add(
                        f"autokey lower/{mask}/{len(alphabet)}/{len(key)}/{feedback}",
                        result.lower(),
                    )
                    trials += 1
                    matched_speech += result == expected
    print("Autokey outputs equalling aligned speech:", matched_speech, "/", trials)
    add("ordinary DBBI", payload)
    add("whole Bifid", plain)
    add("Bifid body", plain[7:])
    # Two/three parts in page order. Use the actual cut in the speech and the two moments in the film.
    phrases = (
        "ciaobellao",
        "ireallyhopeyouretheoneciaobellao",
        "asbothbeginningandend",
        "theproblemischoice",
        "thereisnothingyoucandotostopit",
        "sheisgoingtodieandthereisnothingyoucandotostopit",
    )
    for label, values in sums.items():
        for tail in phrases:
            for prefix in ("", payload, head, "497563", "563497", "163"):
                parts = ([prefix] if prefix else []) + [values, tail]
                add(label + "/joined/" + (prefix[:6] or "none") + "/" + tail, "".join(parts))
                add(
                    label + "/hashed parts/" + (prefix[:6] or "none") + "/" + tail,
                    "".join(sha256(part.encode()).hexdigest() for part in parts),
                )
    return objects


def search(objects):
    blobs = {name: (ARCH / f"envelopes/{file}.b64.txt").read_text() for name, file in NAMES.items()}
    for blob in blobs.values():
        assert b64decode("".join(blob.split()), validate=True).startswith(b"Salted__")
    stats = Counter()
    follow = {"sal": "cosmic", "p32": "sal"}
    # A binary answer must be able to open the next container even when it fails all text scores.
    for data, origin in objects.items():
        for form, pw in pw_forms(data).items():
            for md in ("sha256", "md5"):
                for name, blob in blobs.items():
                    stats["direct trials"] += 1
                    pt = decrypt(blob, pw, md)
                    if pt is None:
                        continue
                    stats["padding/" + name] += 1
                    flags = witnesses(pt)
                    if flags:
                        stats["direct candidates for inspection"] += 1
                        print("inspect", origin, form, md, name, flags, pt[:80].hex())
                    if name in follow:
                        for f2, p2 in pw_forms(pt).items():
                            for m2 in ("sha256", "md5"):
                                stats["linked trials"] += 1
                                next_pt = decrypt(blobs[follow[name]], p2, m2)
                                if next_pt is not None:
                                    stats["linked padding"] += 1
                                    if w := witnesses(next_pt):
                                        stats["linked candidates for inspection"] += 1
                                        print(
                                            "inspect chain",
                                            origin,
                                            form,
                                            md,
                                            name,
                                            follow[name],
                                            f2,
                                            m2,
                                            w,
                                            next_pt[:80].hex(),
                                        )
    print("Distinct inputs, forms per input:", len(objects), len(FORMS))
    print("Envelope results:", dict(stats))


def main():
    raw = controls()
    head, mid = input_fields()
    grid = square(head)
    digits = [d for c in mid.upper() for d in divmod(grid.index(c), 5)]
    plain = "".join(
        grid[5 * r + c] for r, c in zip(digits[: len(mid)], digits[len(mid) :], strict=True)
    )
    assert plain == (SAVED / "bifid_full.txt").read_text()
    marks, labels = layout(poster_cells(), mid, plain)
    objects = extract_material(head, mid, marks, labels, plain, raw)
    search(objects)


if __name__ == "__main__":
    main()
