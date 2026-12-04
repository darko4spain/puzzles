"""Read SalPhaseIon as three stacks of square layers and check their 24 sums."""

from hashlib import sha256
from pathlib import Path
import re

from oracle import decrypt


ROOT = Path(__file__).resolve().parents[1]


def binary_letters(word):
    bits = "".join(f"{c:08b}" for c in word)
    return bits.translate(str.maketrans("01", "ab"))


def layer_sums(field):
    remaining = field
    result = []
    while remaining:
        width = len(result) + 1
        layer = remaining[:width**2]
        if len(layer) != width**2:
            raise ValueError(f"Incomplete layer of width {width}")
        result.append(sum("abcdefghi".index(c) + 1 for c in layer))
        remaining = remaining[len(layer):]
    return result


def main():
    page = (ROOT / "data/gsmg.io/salphaseion-page.html").read_text()
    sal, cosmic = re.findall(r"<textarea\b[^>]*>(.*?)</textarea>", page, re.S)
    sal = "".join(sal.split())
    head, tail = sal.split(binary_letters(b"matrixsumlist"))
    mid, _, tail = tail.partition("z")
    assert len(head) == 91 and len(mid) == 570
    half = len(mid) // 2
    stacks = [layer_sums(s) for s in (head, mid[:half], mid[half:])]
    for stack in stacks:
        print("Layer sums:", *stack)
    sums = [v for stack in stacks for v in stack]
    assert len(sums) == 24

    left, right = tail[tail.index("U2Fsd"):].removesuffix("shabefanstoo").split(binary_letters(b"enter"))
    blobs = {"SalPhaseIon": left + right, "Cosmic Duality": cosmic,
             "phase 3.2 trailer": (ROOT / "work/phase32-trailing-blob.txt").read_text()}
    words = (ROOT / "data/floflo/engines/lib/bip39_english.txt").read_text().split()
    assert len(words) == 2048
    for base in (0, 1):
        indices = [v - base for v in sums]
        bits = "".join(f"{i:011b}" for i in indices)
        entropy = int(bits[:256], 2).to_bytes(32, "big")
        observed, expected = int(bits[256:], 2), sha256(entropy).digest()[0]
        print(f"Base {base}: checksum {observed:02x}, required {expected:02x}")
        phrase = " ".join(words[i] for i in indices)
        print(phrase)
        password = sha256(phrase.encode("ascii")).hexdigest().encode("ascii")
        for label, blob in blobs.items():
            plaintext = decrypt(blob, password, "sha256")
            print(label, "invalid padding" if plaintext is None else repr(plaintext))


if __name__ == "__main__":
    main()
