"""Repaint the opening poster with the intact reference rabbit at its printed position."""

from collections import Counter

from PIL import Image

from fresh_artifact_checks import spiral
from marker21_rgb import BLACK, BLUE, DATA


def tile(r, c):
    return (75*c, 75*r, min(1047, 75*c + 75), min(1047, 75*r + 75))


def read_grid(image, path, group_colors):
    bits = []
    for r, c in path:
        counts = image.crop(tile(r, c)).getcolors()
        if group_colors:
            ink = sum(n for n, rgb in counts if rgb in (BLACK, BLUE))
            bits.append(int(2 * ink > sum(n for n, _ in counts)))
        else:
            bits.append(int(max(counts)[1] in (BLACK, BLUE)))
    url = bytes(int("".join(map(str, bits[i:i+8])), 2) for i in range(0, 192, 8))
    return url, bits


def main():
    poster = Image.open(DATA / "gsmg.io/puzzle.html").convert("RGB")
    reference = Image.open(DATA / "external/terraria/Bunny_old.png").convert("RGBA")
    assert reference.size == (28, 26)
    path = list(spiral(14))
    restored = poster.copy()
    for r, c in path:
        box = tile(r, c)
        restored.paste(max(poster.crop(box).getcolors())[1], box)

    # Each 2x2 sprite unit occupies 15x15 poster pixels in this registration.
    body = Counter()
    for y in range(13):
        for x in range(14):
            rgb = reference.getpixel((2*x, 2*y))
            if rgb[3] and rgb[:3] != BLACK:
                row = (452 + 15*y + 7) // 75
                col = (480 + 15*x + 7) // 75
                body[path.index((row, col)) + 1] += 1
    print("Spiral positions under the 65 interior unit centers:", sorted(body.items()))
    sprite = reference.resize((210, 195), Image.Resampling.NEAREST)
    hollow = restored.copy()
    outline = sprite.getchannel("A")
    outline.paste(0, mask=sprite.convert("L").point(lambda brightness: 255 if brightness else 0))
    hollow.paste(sprite, (480, 452), outline)
    restored.paste(sprite, (480, 452), sprite)

    for grouped in (False, True):
        original, original_bits = read_grid(poster, path, grouped)
        outline_url, _ = read_grid(hollow, path, grouped)
        intact, intact_bits = read_grid(restored, path, grouped)
        changes = [i for i, (a, b) in enumerate(zip(original_bits, intact_bits), 1) if a != b]
        print("Grouped colors:", grouped, "poster:", original, "reference outline:", outline_url,
              "intact reference:", intact, "changed positions:", changes)
    for img in (poster, restored):
        print("Tile 188 exact-color counts:", sorted(img.crop(tile(*path[187])).getcolors(), reverse=True))


if __name__ == "__main__":
    main()
