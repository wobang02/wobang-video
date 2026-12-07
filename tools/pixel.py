"""Shared pixel-art toolkit: brand palette, ASCII sprites, simple shapes.

All art is drawn at 1x on the 270x480 logical canvas; the engine scales x4 with
nearest-neighbour, so never resize images here.
"""
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 270, 480  # logical canvas

# Brand palette (16-bit RPG). Episode art should stick to these keys.
PAL = {
    "K": "#1a1c2c",  # outline / night navy
    "N": "#29366f",  # deep blue
    "B": "#3b5dc9",  # blue
    "b": "#41a6f6",  # sky blue
    "c": "#73eff7",  # cyan light
    "W": "#f4f4f4",  # white
    "w": "#94b0c2",  # light grey
    "g": "#566c86",  # grey
    "d": "#333c57",  # dark grey
    "Y": "#ffcd75",  # yellow light
    "y": "#ffcd3c",  # brand yellow (highlight)
    "o": "#ef7d57",  # orange
    "R": "#e43b44",  # red
    "r": "#a22633",  # dark red
    "G": "#38b764",  # green
    "e": "#257179",  # teal / dark green
    "S": "#f4c79a",  # skin
    "s": "#d9966b",  # skin shadow
    "H": "#6b3e26",  # hair / wood
    "h": "#4a2a1a",  # dark brown
    "P": "#5d4a6b",  # purple-grey (pants)
    "p": "#b13e53",  # magenta
}


def rgba(key_or_hex, a=255):
    h = PAL.get(key_or_hex, key_or_hex).lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def from_ascii(rows, pal=None):
    """Rows of equal length; '.' is transparent, other chars are palette keys."""
    pal = {**PAL, **(pal or {})}
    w = len(rows[0])
    assert all(len(r) == w for r in rows), [i for i, r in enumerate(rows) if len(r) != w]
    img = Image.new("RGBA", (w, len(rows)), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                px[x, y] = rgba(pal[ch])
    return img


def canvas(w=W, h=H, fill=None):
    return Image.new("RGBA", (w, h), rgba(fill) if fill else (0, 0, 0, 0))


def vgradient(img, top, bottom, y0=0, y1=None, bands=8):
    """Banded (posterized) vertical gradient — the 16-bit look, no smooth blends."""
    y1 = img.height if y1 is None else y1
    t, b = rgba(top), rgba(bottom)
    d = ImageDraw.Draw(img)
    for i in range(bands):
        c = tuple(round(t[k] + (b[k] - t[k]) * i / (bands - 1)) for k in range(4))
        ya = y0 + (y1 - y0) * i // bands
        yb = y0 + (y1 - y0) * (i + 1) // bands
        d.rectangle([0, ya, img.width - 1, yb - 1], fill=c)
    return img


def disc(img, cx, cy, r, color, outline=None):
    """Pixel-exact filled circle (no anti-aliasing)."""
    px = img.load()
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            if 0 <= x < img.width and 0 <= y < img.height:
                dd = (x - cx) ** 2 + (y - cy) ** 2
                if dd <= r * r:
                    px[x, y] = rgba(color)
                elif outline and dd <= (r + 1) ** 2:
                    px[x, y] = rgba(outline)
    return img


# Pillow here has no WOFF2 support, so stills use the TTF build of the same OFL font/version.
FONT = Path(__file__).resolve().parent.parent / "public" / "brand" / "fonts" / "Galmuri11-Bold.ttf"
FONT_URL = "https://cdn.jsdelivr.net/npm/galmuri@2.40.3/dist/Galmuri11-Bold.ttf"


def font(size):
    """Galmuri11 Bold; size should be a multiple of 12 for crisp pixels."""
    if not FONT.exists():
        urllib.request.urlretrieve(FONT_URL, FONT)
    return ImageFont.truetype(str(FONT), size)


def text(img, xy, s, size, fill, anchor="la"):
    """Crisp pixel text (no anti-aliasing) with a 1px navy outline. Returns its bbox."""
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    f = font(size)
    x, y = xy
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy:
                d.text((x + dx, y + dy), s, font=f, fill=rgba("K"), anchor=anchor)
    d.text((x, y), s, font=f, fill=rgba(fill), anchor=anchor)
    return d.textbbox((x, y), s, font=f, anchor=anchor)


def save(img, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path)
    return path


# ---------------------------------------------------------------- hero "누리"
# The recurring protagonist. 16x24. Do not redesign per episode.
HERO_IDLE = [
    "................",
    "....KKKKKKKK....",
    "...KyyyyyyyyK...",
    "..KyyyyWWyyyyK..",
    "..KyyyyyyyyyyK..",
    ".KooooooooooooK.",
    ".KKHHHHHHHHHHKK.",
    "..KHSSSSSSSSHK..",
    "..KSSKSSSSKSSK..",
    "..KSSKSSSSKSSK..",
    "..KsSSSSSSSSsK..",
    "...KsSSRRSSsK...",
    "....KKSSSSKK....",
    "...KRRRRRRRRK...",
    "..KBRRRRRRRRBK..",
    ".KBBBBBrRBBBBBK.",
    ".KSKBBBBBBBBKSK.",
    ".KSKBBBBBBBBKSK.",
    "..KKNNNNNNNNKK..",
    "...KPPPKKPPPK...",
    "...KPPPKKPPPK...",
    "...KPPPKKPPPK...",
    "..KHHHHKKHHHHK..",
    "..KKKKK..KKKKK..",
]


def _swap(rows, changes):
    rows = list(rows)
    for i, r in changes.items():
        rows[i] = r
    return rows


HERO = {
    "idle": HERO_IDLE,
    "blink": _swap(HERO_IDLE, {8: "..KSSSSSSSSSSK.."}),
    "walk": _swap(HERO_IDLE, {
        19: "...KPPPKKPPPK...",
        20: "..KPPPK..KPPPK..",
        21: "..KPPK....KPPK..",
        22: ".KHHHK....KHHHK.",
        23: ".KKKK......KKKK.",
    }),
    "cheer": _swap(HERO_IDLE, {
        11: "...KsSSKKSSsK...",
        12: ".KSK.KSSSSK.KSK.",
        13: ".KBKRRRRRRRRKBK.",
        14: ".KBBRRRRRRRRBBK.",
        15: "..KBBBBrRBBBBK..",
        16: "...KBBBBBBBBK...",
        17: "...KBBBBBBBBK...",
    }),
}

ICONS = {
    "question": [
        "..KKKKK..",
        ".KWWWWWK.",
        "KWWKKKWWK",
        "KKK..KWWK",
        "....KWWK.",
        "...KWWK..",
        "...KWWK..",
        "....KK...",
        "...KWWK..",
        "...KKKK..",
    ],
    "star": [
        "....K....",
        "...KyK...",
        "KKKKyKKKK",
        "KyyyyyyyK",
        ".KyyyyyK.",
        "..KyyyK..",
        ".KyyKyyK.",
        "KyK...KyK",
        "KK.....KK",
    ],
    "spark": [
        "..W..",
        "..W..",
        "WWYWW",
        "..W..",
        "..W..",
    ],
}
