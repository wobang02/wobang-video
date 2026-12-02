"""Episode art: 달은 왜 낮에도 보이는 걸까?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/moon-daytime/art.py"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def hills(img, y0):
    d = ImageDraw.Draw(img)
    for x in range(W):  # two rolling hill layers, stepped so they stay pixel-crisp
        h1 = y0 + 10 + int(8 * __import__("math").sin(x / 23))
        h2 = y0 + 30 + int(6 * __import__("math").sin(x / 15 + 2))
        d.line([x, h1, x, H], fill=rgba("e"))
        d.line([x, h2, x, H], fill=rgba("G"))
    d.rectangle([0, y0 + 60, W, H], fill=rgba("e"))
    for x in range(0, W, 6):  # grass tufts
        d.point((x + 2, y0 + 30 + int(6 * __import__("math").sin((x + 2) / 15 + 2)) - 1), fill=rgba("G"))


def cloud(img, x, y):
    c = from_ascii([
        "....KKKK..........",
        "..KKWWWWKK.KKKK...",
        ".KWWWWWWWWKWWWWK..",
        "KWWWWWWWWWWWWWWWKK",
        "KwWWWWWWWWWWWWWWWK",
        ".KwwwwwwwwwwwwwwK.",
        "..KKKKKKKKKKKKKK..",
    ])
    img.alpha_composite(c, (x, y))


def bg_day():
    img = vgradient(canvas(), "b", "c", 0, 300, bands=7)
    for x, y in ((20, 70), (160, 150), (90, 230)):
        cloud(img, x, y)
    hills(img, 270)
    return img


def bg_space():
    img = vgradient(canvas(), "K", "N", 0, H, bands=6)
    rnd = random.Random(7)
    px = img.load()
    for _ in range(120):
        x, y = rnd.randrange(W), rnd.randrange(H)
        px[x, y] = rgba(rnd.choice(["W", "w", "Y", "c"]))
    return img


def sun():
    img = canvas(40, 40)
    d = ImageDraw.Draw(img)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        d.line([20 + dx * 14, 20 + dy * 14, 20 + dx * 18, 20 + dy * 18], fill=rgba("y"), width=2)
    disc(img, 20, 20, 11, "y", outline="o")
    disc(img, 17, 17, 5, "Y")
    return img


def moon(lit="full", r=12):
    s = 2 * r + 4
    img = canvas(s, s)
    c = r + 2
    disc(img, c, c, r, "W" if lit != "dark" else "d", outline="K" if lit != "half" else None)
    px = img.load()
    craters = ((c - 4, c - 3, 3), (c + 4, c + 3, 2), (c - 1, c + 6, 2), (c + 5, c - 5, 1)) if r >= 10 else ()
    for x, y, cr in craters:
        for yy in range(y - cr, y + cr + 1):
            for xx in range(x - cr, x + cr + 1):
                if (xx - x) ** 2 + (yy - y) ** 2 <= cr * cr and px[xx, yy][3]:
                    px[xx, yy] = rgba("w" if lit != "dark" else "K")
    if lit == "half":  # first quarter: left half fades into the day sky
        for y in range(s):
            for x in range(c):
                if px[x, y][3]:
                    px[x, y] = rgba("c", 70)
    return img


def earth():
    img = canvas(40, 40)
    disc(img, 20, 20, 18, "B", outline="K")
    for x, y, r in ((13, 14, 5), (25, 25, 6), (28, 12, 3), (12, 27, 3)):
        disc(img, x, y, r, "G")
    px = img.load()
    for y in range(40):  # night side faces right (sun is on the left)
        for x in range(21, 40):
            if px[x, y][3] and px[x, y][:3] != rgba("K")[:3]:
                r_, g_, b_, a_ = px[x, y]
                px[x, y] = (r_ // 3, g_ // 3, b_ // 2 + 20, a_)
    return img


def star():
    return from_ascii(["..W..", ".WYW.", "WYYYW", ".WYW.", "..W.."])


if __name__ == "__main__":
    out = {
        "bg_day.png": bg_day(), "bg_space.png": bg_space(), "sun.png": sun(),
        "moon_full.png": moon("full"), "moon_dark.png": moon("dark"), "moon_half.png": moon("half"),
        "moon_small.png": moon("full", r=5), "earth.png": earth(), "star.png": star(),
    }
    for name, img in out.items():
        save(img, A / name)
    print("wrote", ", ".join(out))
