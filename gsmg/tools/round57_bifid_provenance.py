"""Replay Sycorax's single published recipe and audit its inputs, chronology and selection."""
from base64 import b64decode
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
from math import factorial
from pathlib import Path
import re

DATA = Path(__file__).resolve().parents[1] / "data"
ARCHIVE = DATA / "testnetbtc"
DOWNLOADS = DATA / "downloads"
PUZZLE = DOWNLOADS / "applelamps-puzle/transcripts/puzzle-telegram-transcript.json"
COMMUNITY = DOWNLOADS / "applelamps-telegram-2026-12-03/CommunityGroup_2026-09-10_result.json"
ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
TOPIC = re.compile(r"btc[\s_-]*seed|\bbifid\b|dbifhceg", re.I)


def message_text(message):
    return "".join(part["text"] for part in message["text_entities"])


def timestamp(message, field="date_unixtime"):
    return datetime.fromtimestamp(int(message[field]), timezone.utc).isoformat()


def input_fields():
    pages = [DATA / "gsmg.io/salphaseion-page.html",
             *sorted((ARCHIVE / "reference/artifacts/pages").glob("salphaseion_page_*.html"))]
    divider = "".join(f"{n:08b}" for n in b"matrixsumlist").translate(str.maketrans("01", "ab"))
    recovered = []
    for path in pages:
        area = re.search(r"<textarea\b[^>]*>(.*?)</textarea>", path.read_text(), re.S)[1]
        soup = "".join(area.split())
        assert soup.count(divider) == 1
        dbbi, rest = soup.split(divider)
        recovered.append((dbbi, rest.split("z", 1)[0]))
    assert len(pages) == 3 and len(set(recovered)) == 1
    dbbi, faed = recovered[0]
    assert len(dbbi) == 91 and len(faed) == 570 and set(dbbi) == set(faed) == set("abcdefghi")
    return dbbi, faed


def square(keyword):
    return "".join(dict.fromkeys(keyword.upper() + ALPHABET))


def literal_probability(faed, grid, header):
    """Fixed square, sampling eight distinct source positions without replacement."""
    counts = Counter(faed.upper())
    n = len(faed)
    p = Fraction(1)
    # Invert each complete output pair to two required input letters.
    for row_letter, col_letter in zip(header[0:-1:2], header[1::2], strict=True):
        r, s = divmod(grid.index(row_letter), 5)
        c, d = divmod(grid.index(col_letter), 5)
        for required in (grid[5*r+c], grid[5*s+d]):
            p *= Fraction(counts[required], n)
            counts[required] -= 1
            n -= 1
    # The unpaired seventh letter supplies only the rows of the fourth source pair.
    row_counts = [sum(counts[char] for char in grid[i:i+5]) for i in range(0, 25, 5)]
    for row in divmod(grid.index(header[-1]), 5):
        p *= Fraction(row_counts[row], n)
        row_counts[row] -= 1
        n -= 1
    return p


def check_creator(messages, author_id, start):
    by_id = {m["id"]: m for m in messages}
    posts = [m for m in messages if m.get("from_id") == author_id and int(m["date_unixtime"]) >= start]
    direct = [m["id"] for m in posts if TOPIC.search(message_text(m))]
    replies = []
    for m in posts:
        parent = by_id.get(m.get("reply_to_message_id"))
        if parent and TOPIC.search(message_text(parent)):
            replies.append((m["id"], parent["id"]))
    print("Post-discovery attributed posts / explicit mentions / replies to topical messages:",
          len(posts), direct, replies)
    return direct, replies


def main():
    dbbi, faed = input_fields()
    messages = json.loads(PUZZLE.read_bytes())["messages"]
    by_id = {m["id"]: m for m in messages}
    first, recipe, proof = [by_id[i] for i in (43247, 43248, 43249)]
    for m in (first, recipe, proof):
        print(m["id"], m["from"], "posted", timestamp(m), "last edited", timestamp(m, "edited_unixtime"))
    assert next(m["id"] for m in messages if TOPIC.search(message_text(m))) == first["id"]
    assert first["from_id"] == recipe["from_id"] == proof["from_id"] != by_id[43313]["from_id"]
    prior, claim = by_id[39597], by_id[43308]
    assert prior["from_id"] == claim["from_id"] == by_id[43313]["from_id"]
    assert prior["id"] < first["id"] and "edited_unixtime" not in prior
    assert claim["reply_to_message_id"] == recipe["id"] and by_id[43312]["reply_to_message_id"] == claim["id"]
    for m in (prior, claim):
        print(m["id"], m["from"], timestamp(m), message_text(m).replace("\n", " "))
    assert dbbi in message_text(recipe)
    keyword, payload = re.search(r"Bifid_Cipher_Decode\('([a-i]+)'\)&input=([A-Za-z0-9+/=]+)",
                                 message_text(proof)).groups()
    assert b64decode(payload, validate=True).decode() == faed
    grid = square(dbbi)
    assert grid == square(keyword) == "DBIFHCEGAKLMNOPQRSTUVWXYZ"
    assert keyword == "".join(dict.fromkeys(dbbi[:13]))
    first_seen = [dbbi.index(c.lower())+1 for c in grid[:9]]
    assert first_seen == [1, 2, 4, 6, 8, 9, 12, 13, 17] and square(dbbi[:12]) != grid
    digits = [digit for ch in faed.upper() for digit in divmod(grid.index(ch), 5)]
    n = len(faed)
    output = "".join(grid[5*r+c] for r, c in zip(digits[:n], digits[n:], strict=True))
    posted = re.search(r'Result:\s*"([a-z]{570})"', message_text(recipe))[1]
    assert output.lower() == posted
    assert output.encode() == (ARCHIVE / "reproduction/results/bifid_full.txt").read_bytes()
    print("Square, raw ordinals of new letters:", grid, first_seen)
    print("Complete output:", output)
    print("SHA-256 uppercase:", sha256(output.encode()).hexdigest())
    for name, stream in (("all", output), ("one-based odd", output[::2]), ("one-based even", output[1::2])):
        print(name, " ".join(f"{c}={stream.count(c)}" for c in ALPHABET))
    pairs = list(zip(faed[:285], faed[285:], strict=True))
    assert len(set(pairs)) == len(set(zip(output[::2], output[1::2]))) == 75
    assert set(output[::2]) == set("BCDE") and set(output[1::2]) == set(ALPHABET)
    assert output.index("Z")+1 == 98 and pairs[48] == ("h", "h")
    print("Header source pairs, actual fourth included:", pairs[:4])
    p = literal_probability(faed, grid, "BTCSEED")
    print("Literal fixed-square FAED shuffle:", p, float(p), "1 in", float(1/p))

    # Use the dated list of eight qualifying orders. No alternative cipher, period or square is run.
    orders = re.findall(r"^[a-i]{9}$", message_text(by_id[43696]), re.M)
    assert len(set(orders)) == len(orders) == 8
    order_probability = Fraction()
    for order in orders:
        assert set(order) == set(dbbi)
        remaining = len(dbbi)
        weight = Fraction(1)
        for c in order:
            weight *= Fraction(dbbi.count(c), remaining)
            remaining -= dbbi.count(c)
        order_probability += weight
    print("Uniform square rate using Nik's published list:", Fraction(len(orders), factorial(9)))
    print("DBBI-histogram shuffle, probability of any order on the list:", float(order_probability))

    creator = by_id[8774]["from_id"]
    start = int(first["date_unixtime"])
    for group in (messages, json.loads(COMMUNITY.read_bytes())["messages"]):
        assert check_creator(group, creator, start) == ([], [])
    assert by_id[47789]["reply_to_message_id"] == 47788 and by_id[47788]["from_id"] != creator
    assert by_id[60312].get("reply_to_message_id") is None
    corpus = json.loads((DOWNLOADS / "applelamps-telegram-2026-12-03/sowut-data.json").read_bytes())
    posts = [m for m in corpus if m["date"] >= timestamp(first)[:16].replace("T", " ")]
    assert not any(TOPIC.search(m["text"]) or TOPIC.search((m.get("reply_to") or {}).get("text", ""))
                   for m in posts)
    parent = next(m for m in posts if any(r["id"] == 70344 for r in m["replies"]))
    assert parent["id"] == 70307
    print("Supplemental attributed posts:", len(posts), "through", posts[-1]["date"],
          "BTCSEED question 70344 is a later solver reply to", parent["id"])


if __name__ == "__main__":
    main()
