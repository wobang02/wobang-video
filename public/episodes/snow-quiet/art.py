"""Episode art: 눈이 내리면 세상이 조용해지는 이유는?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/snow-quiet/art.py"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"
GROUND = 272  # top of the ground line on every background


def snow_ground(img, y0, wobble=True):
    d = ImageDraw.Draw(img)
    for x in range(W):
        top = y0 + (int(2 * math.sin(x / 13)) if wobble else 0)
        d.line([x, top, x, H], fill=rgba("W"))
        d.point((x, top - 1), fill=rgba("K"))
    for i, (c, y) in enumerate((("w", y0 + 24), ("g", y0 + 70))):  # banded shade below the surface
        d.rectangle([0, y, W, H], fill=rgba(c))
    rnd = random.Random(3)
    for _ in range(40):  # sparkle/dents in the snow surface
        d.point((rnd.randrange(W), rnd.randrange(y0 + 4, y0 + 22)), fill=rgba("w"))


def falling_snow(img, n, seed, y1=GROUND, color="W"):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    for _ in range(n):
        x, y = rnd.randrange(W - 2), rnd.randrange(44, y1 - 4)
        d.rectangle([x, y, x + 1, y + 1], fill=rgba(color))


def house(img, x, y, body="r", roof_snow=True, lit=True):
    """28x30 house; (x, y) = roof apex top-left of the sprite box."""
    d = ImageDraw.Draw(img)
    d.rectangle([x + 3, y + 12, x + 25, y + 30], fill=rgba(body), outline=rgba("K"))
    for i in range(14):  # stepped roof
        d.line([x + 14 - i, y + i, x + 14 + i, y + i], fill=rgba("W" if roof_snow and i < 5 else "d"))
        d.point((x + 14 - i - 1, y + i), fill=rgba("K"))
        d.point((x + 14 + i + 1, y + i), fill=rgba("K"))
    d.line([x - 1, y + 13, x + 29, y + 13], fill=rgba("K"))
    win = "y" if lit else "N"
    d.rectangle([x + 6, y + 16, x + 12, y + 22], fill=rgba(win), outline=rgba("K"))
    d.line([x + 9, y + 16, x + 9, y + 22], fill=rgba("K"))
    d.rectangle([x + 16, y + 18, x + 22, y + 30], fill=rgba("H"), outline=rgba("K"))
    d.point((x + 21, y + 24), fill=rgba("Y"))


def brick_wall(img, x0, x1, y0, y1):
    d = ImageDraw.Draw(img)
    d.rectangle([x0, y0, x1, y1], fill=rgba("w"), outline=rgba("K"))
    for r, y in enumerate(range(y0 + 1, y1, 8)):
        d.line([x0 + 1, y + 7, x1 - 1, y + 7], fill=rgba("g"))
        for x in range(x0 + (r % 2) * 8, x1, 16):
            d.line([x, y, x, y + 6], fill=rgba("g"))
            d.line([x + 1, y, x + 14, y], fill=rgba("W"))  # top highlight band per brick
    d.rectangle([x0, y0, x1, y1], outline=rgba("K"))


def bg_night_village():
    img = vgradient(canvas(), "K", "B", 0, GROUND, bands=6)
    d = ImageDraw.Draw(img)
    for x in range(W):  # far snowy hills
        d.line([x, GROUND - 22 + int(6 * math.sin(x / 31)), x, GROUND], fill=rgba("w"))
    for hx, c in ((18, "r"), (70, "e"), (186, "B"), (232, "r")):
        house(img, hx, GROUND - 32, body=c)
    snow_ground(img, GROUND)
    falling_snow(img, 70, 1)
    return img


def bg_wall(snowy=False):
    img = vgradient(canvas(), "w" if snowy else "b", "W" if snowy else "c", 0, GROUND, bands=6)
    if not snowy:
        disc(img, 40, 80, 12, "y", outline="o")
    brick_wall(img, 196, 262, 120, GROUND + 4)
    d = ImageDraw.Draw(img)
    if snowy:
        snow_ground(img, GROUND - 8, wobble=False)
        d.rectangle([196, 116, 262, 119], fill=rgba("W"))  # snow cap on the wall
        d.line([196, 115, 262, 115], fill=rgba("K"))
        falling_snow(img, 110, 2, color="W")
    else:
        d.rectangle([0, GROUND, W, H], fill=rgba("G"))
        d.rectangle([0, GROUND + 12, W, H], fill=rgba("e"))
        d.line([0, GROUND, W, GROUND], fill=rgba("K"))
        brick_wall(img, 196, 262, 120, GROUND + 4)
    return img


def bg_snow_street():
    img = vgradient(canvas(), "g", "w", 0, GROUND, bands=5)
    house(img, 40, GROUND - 32, body="r")
    house(img, 200, GROUND - 32, body="e")
    snow_ground(img, GROUND)
    d = ImageDraw.Draw(img)
    d.rectangle([0, GROUND + 26, W, GROUND + 40], fill=rgba("W"))  # empty road lane
    for x in range(8, W, 24):
        d.line([x, GROUND + 33, x + 10, GROUND + 33], fill=rgba("w"))
    falling_snow(img, 50, 4)
    return img


def bg_ice_sunny():
    img = vgradient(canvas(), "b", "c", 0, GROUND, bands=6)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        ImageDraw.Draw(img).line([215 + dx * 15, 85 + dy * 15, 215 + dx * 19, 85 + dy * 19], fill=rgba("y"), width=2)
    disc(img, 215, 85, 11, "y", outline="o")
    disc(img, 212, 82, 4, "Y")
    d = ImageDraw.Draw(img)
    d.rectangle([0, GROUND, W, H], fill=rgba("c"))
    d.line([0, GROUND - 1, W, GROUND - 1], fill=rgba("K"))
    for i, y in enumerate(range(GROUND, GROUND + 28, 4)):  # glossy stripes
        d.line([0, y, W, y], fill=rgba("W" if i % 2 == 0 else "c"))
    for x in range(10, W, 40):  # diagonal glints
        for k in range(6):
            d.point((x + k, GROUND + 26 - k * 4), fill=rgba("W"))
    d.rectangle([0, GROUND + 28, W, H], fill=rgba("b"))
    d.rectangle([0, GROUND + 70, W, H], fill=rgba("B"))
    return img


def bg_lab():
    img = vgradient(canvas(), "K", "N", 0, H, bands=6)
    px = img.load()
    for y in range(48, 292, 12):  # faint dot grid
        for x in range(6, W, 12):
            px[x, y] = rgba("d")
    falling_snow(img, 25, 5, y1=H, color="g")
    return img


def wave(color="c"):
    """Three sound arcs travelling right, 20x26."""
    img = canvas(20, 26)
    px = img.load()
    for i, r in enumerate((6, 11, 16)):
        for a in range(-55, 56, 2):
            t = math.radians(a)
            for rr in (r, r + 1):
                x, y = int(round(rr * math.cos(t))) + 1, int(round(rr * math.sin(t))) + 13
                if 0 <= x < 20 and 0 <= y < 26:
                    px[x, y] = rgba(color)
    return img


def snowflake():
    return from_ascii(["WW", "WW"])


def snowflake_big():
    return from_ascii([".K.K.", "KWKWK", ".KWK.", "KWKWK", ".K.K."])


def mute():
    """Music note crossed with a red X, 18x18."""
    img = from_ascii([
        "..................",
        "......KKKKKKKK....",
        "......KWWWWWWK....",
        "......KWKKKKWK....",
        "......KWK..KWK....",
        "......KWK..KWK....",
        "......KWK..KWK....",
        "......KWK..KWK....",
        "...KKKKWKKKKWK....",
        "..KWWWWWKWWWWK....",
        "..KWWWWWKWWWWK....",
        "...KKKKKKKKKK.....",
        "..................",
    ] + ["." * 18] * 5)
    d = ImageDraw.Draw(img)
    for o in (-1, 0, 1):
        d.line([2 + o, 2, 15 + o, 15], fill=rgba("R"))
        d.line([15 + o, 2, 2 + o, 15], fill=rgba("R"))
    return img


def person():
    return from_ascii([
        "..KKK..",
        ".KSSSK.",
        ".KSSSK.",
        "..KKK..",
        ".KoooK.",
        "KoooooK",
        "KKoooKK",
        ".KoooK.",
        ".KPKPK.",
        ".KPKPK.",
        ".KK.KK.",
    ])


def grains(img, x0, y0, x1, y1, seed, step=7):
    """Irregular 4-6px ice grains on a dark 'air' background."""
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    for gy in range(y0, y1, step):
        for gx in range(x0 + (gy // step % 2) * 3, x1, step):
            w, h = rnd.randint(4, 6), rnd.randint(4, 6)
            x, y = gx + rnd.randint(-1, 1), gy + rnd.randint(-1, 1)
            d.rectangle([x, y, x + w - 1, y + h - 1], fill=rgba("W"), outline=rgba("w"))
            d.point((x, y), fill=rgba("N"))  # chip a corner (air colour) so grains look lumpy
            d.point((x + w - 1, y + h - 1), fill=rgba("g"))


def magnifier():
    """Lens showing ice grains with dark air gaps, 80x96."""
    img = canvas(80, 96)
    lens = canvas(80, 80)
    disc(lens, 39, 39, 34, "N")
    grains(lens, 4, 4, 76, 76, 11, step=9)
    mask = canvas(80, 80)
    disc(mask, 39, 39, 34, "W")
    img.paste(lens, (0, 0), mask)
    px = img.load()
    for y in range(80):  # rim: grey band + outline
        for x in range(80):
            dd = (x - 39) ** 2 + (y - 39) ** 2
            if 34 * 34 < dd <= 37 * 37:
                px[x, y] = rgba("w" if y < 39 else "g")
            elif 37 * 37 < dd <= 38 * 38:
                px[x, y] = rgba("K")
    d = ImageDraw.Draw(img)
    for i in range(14):  # handle down-right
        d.rectangle([62 + i, 62 + i, 66 + i, 66 + i], fill=rgba("H"))
    d.line([62, 66, 75, 79], fill=rgba("K"))
    d.line([66, 62, 79, 75], fill=rgba("K"))
    d.rectangle([75, 75, 79, 79], fill=rgba("K"))
    d.line([20, 16, 26, 12], fill=rgba("W"))  # glass glint
    return img


def snow_block():
    """Cross-section: mostly air cells (c), a few ice cells (W). 66x66."""
    img = canvas(66, 66)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 65, 65], fill=rgba("K"))
    ice = {(1, 1), (5, 2), (3, 4), (6, 6), (0, 6), (4, 7), (7, 3)}
    for r in range(8):
        for c in range(8):
            x, y = 1 + c * 8, 1 + r * 8
            fill, shade = ("W", "w") if (c, r) in ice else ("c", "b")
            d.rectangle([x, y, x + 6, y + 6], fill=rgba(fill))
            d.line([x, y + 6, x + 6, y + 6], fill=rgba(shade))
    d.rectangle([0, 0, 65, 3], fill=rgba("W"))  # fluffy snow top
    for x in range(0, 66, 5):
        d.point((x, 4), fill=rgba("W"))
    return img


def snow_zoom():
    """Wide strip of enlarged snow the sound wave enters, 130x70."""
    img = canvas(130, 70)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 129, 69], fill=rgba("N"), outline=rgba("K"))
    grains(img, 2, 2, 127, 67, 21, step=8)
    d.rectangle([0, 0, 129, 69], outline=rgba("K"))
    return img


def sponge():
    """Egg-crate acoustic foam panel, 56x80."""
    img = canvas(56, 80)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 55, 79], fill=rgba("d"), outline=rgba("K"))
    for r in range(5):
        for c in range(4):
            x, y = 3 + c * 13, 3 + r * 15
            off = 6 if r % 2 else 0
            x = 3 + (c * 13 + off) % 52
            d.rectangle([x, y, x + 9, y + 11], fill=rgba("g"))
            d.rectangle([x + 2, y + 2, x + 6, y + 5], fill=rgba("w"))  # lit bump top
            d.line([x, y + 11, x + 9, y + 11], fill=rgba("K"))
    d.rectangle([0, 0, 55, 79], outline=rgba("K"))
    return img


def gauge_frame():
    """10 empty cells, 114x18. Cell i interior starts at x = 3 + i*11, y = 3 (9x12)."""
    img = canvas(114, 18)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 113, 17], fill=rgba("d"), outline=rgba("K"))
    d.rectangle([1, 1, 112, 16], outline=rgba("w"))
    for i in range(10):
        d.rectangle([3 + i * 11, 3, 11 + i * 11, 14], fill=rgba("K"))
    return img


def gauge_cell():
    return from_ascii(["YYYYYYYYY"] + ["yyyyyyyyy"] * 9 + ["ooooooooo"] * 2)


def check():
    return from_ascii([
        "..........KKK",
        ".........KGGK",
        "........KGGK.",
        ".KK....KGGK..",
        "KGGK..KGGK...",
        "KGGGKKGGK....",
        ".KGGGGGK.....",
        "..KGGGK......",
        "...KKK.......",
    ])


if __name__ == "__main__":
    out = {
        "bg_night_village.png": bg_night_village(),
        "bg_wall.png": bg_wall(), "bg_wall_snow.png": bg_wall(snowy=True),
        "bg_snow_street.png": bg_snow_street(), "bg_ice_sunny.png": bg_ice_sunny(), "bg_lab.png": bg_lab(),
        "wave.png": wave("c"), "wave_dim.png": wave("b"), "wave_faint.png": wave("B"),
        "wave_left.png": wave("c").transpose(0), "wave_left_dim.png": wave("b").transpose(0),
        "snowflake.png": snowflake(), "snowflake_big.png": snowflake_big(),
        "mute.png": mute(), "person.png": person(),
        "magnifier.png": magnifier(), "snow_block.png": snow_block(), "snow_zoom.png": snow_zoom(),
        "sponge.png": sponge(), "gauge_frame.png": gauge_frame(), "gauge_cell.png": gauge_cell(),
        "check.png": check(),
    }
    for name, img in out.items():
        save(img, A / name)
    print("\n".join(f"{n} {i.size[0]}x{i.size[1]}" for n, i in out.items()))
