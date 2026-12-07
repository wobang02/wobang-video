"""Channel art: profile picture (800x800, YouTube + Instagram) and YouTube banner (2560x1440).
Drawn at low logical resolution with the brand palette and hero, then scaled up nearest-neighbour.
Output: brand/channel/. Existing files are kept unless --force is given."""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import pixel  # noqa: E402
from pixel import from_ascii, vgradient, disc, text, HERO, ICONS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "brand" / "channel"
FORCE = "--force" in sys.argv

BOOK = [  # open book, 30x8
    "..KKKKKKKKKKKK..KKKKKKKKKKKK..",
    ".KWWWWWWWWWWWWKKWWWWWWWWWWWWK.",
    ".KWwwwwwwwwwWWKKWWwwwwwwwwwWK.",
    ".KWWWWWWWWWWWWKKWWWWWWWWWWWWK.",
    "KWWwwwwwwwwwWWKKWWwwwwwwwwwWWK",
    "KWWWWWWWWWWWWWKKWWWWWWWWWWWWWK",
    "KRRRRRRRRRRRRRRRRRRRRRRRRRRRRK",
    ".KKKKKKKKKKKKKKKKKKKKKKKKKKKK.",
]
CLOUD = [
    "....WWWW......",
    "..WWWWWWWW....",
    ".WWWWWWWWWWWW.",
    "WWWWWWWWWWWWWW",
    ".wwwwwwwwwwww.",
]


def paste(img, sprite, x, y):
    img.alpha_composite(sprite, (x, y))


def profile():
    """40x40 logical, x20 -> 800x800. Content kept inside the circular crop."""
    img = vgradient(pixel.canvas(40, 40), "b", "c", bands=5)
    paste(img, from_ascii(CLOUD), 3, 9)
    paste(img, from_ascii(ICONS["star"]), 27, 7)
    paste(img, from_ascii(BOOK), 5, 28)
    paste(img, from_ascii(HERO["cheer"]), 12, 6)
    return img.resize((800, 800), Image.NEAREST)


def banner():
    """320x180 logical, x8 -> 2560x1440. Title and hero sit inside the
    all-device safe area (1546x423 px centred = logical x 63..257, y 64..117)."""
    img = vgradient(pixel.canvas(320, 180), "N", "c", bands=8)
    for x, y in ((14, 14), (40, 30), (280, 22), (300, 50), (120, 12), (230, 8), (18, 60)):
        paste(img, from_ascii(ICONS["spark"]), x, y)
    for x, y in ((20, 92), (262, 70), (190, 132)):
        paste(img, from_ascii(CLOUD), x, y)
    # banded hills below the safe area (seen on TV / desktop only)
    for cx, cy, r, c in ((40, 210, 70, "G"), (280, 215, 80, "G"), (160, 230, 90, "e")):
        disc(img, cx, cy, r, c, outline="K")
    for x, y in ((30, 140), (275, 128)):
        paste(img, from_ascii(ICONS["question"]), x, y)
    paste(img, from_ascii(ICONS["star"]), 292, 120)

    paste(img, from_ascii(BOOK), 70, 107)
    paste(img, from_ascii(HERO["cheer"]), 77, 84)
    t = text(img, (102, 72), "교과서 너머", 24, "y")
    s = text(img, (103, 100), "50초 픽셀아트 상식 쇼츠", 12, "W")
    for l, tp, r, b in (t, s):  # self-check: text must stay in the safe area
        assert 63 <= l and r <= 257 and 64 <= tp and b <= 117, (l, tp, r, b)
    return img.resize((2560, 1440), Image.NEAREST)


if __name__ == "__main__":
    for name, make in (("profile.png", profile), ("banner.png", banner)):
        p = OUT / name
        if FORCE or not p.exists():
            pixel.save(make(), p)
        print(p, Image.open(p).size)
