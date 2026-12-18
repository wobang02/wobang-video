"""Episode art: 화성에서는 노을이 파란색이라고?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/mars-blue-sunset/art.py

Science rules baked into the set:
- The Mars sky is NEVER blue overall. Day sky = tan/butterscotch bands (s, S), dusk sky = orange -> yellow bands (o, Y).
  The only blue-grey is the round halo around the sun: halo_*.png, drawn with w / g dithered with a little c
  (no bright sky-blue b). Halo, sun and ground are separate layers so the engine can cross-fade day -> dusk.
- Earth sunset (bg_earth.png, earth_thumb.png) is RED (r, R, o) for contrast.
- Scattering is shown only as light arrows bouncing off dust: fan_blue.png is a NARROW forward fan, fan_warm.png a
  WIDE fan of yellow + red arrows (warm light scatters too, just wider). Same canvas so they can sit side by side.
- No text or digits, no rover, no ice clouds, no white clouds on Mars, no μm numbers. Labels go on plate_*.png.

Layer order for Mars shots: bg_mars_day|bg_mars_dusk -> halo_* -> sun -> fg_ground_day|fg_ground_dusk -> Nuri.
(fg_ground_* are the exact ground pixels of the matching bg with a transparent sky, so the sun/halo sink behind
the horizon. Cross-fade bg + fg day -> dusk for twist②.)

Sizes (1x) and suggested placement (integer scale, coordinates = top-left on the 270x480 canvas unless noted):
- bg_mars_day.png / bg_mars_dusk.png 270x480: horizon (hill feet) y=200, ground top for Nuri y=262.
  fg_ground_day.png / fg_ground_dusk.png 270x480 overlays (sky transparent).
- sun.png 11x11 (centre 5,5), scale 1. Day: centre (196,78). Dusk: centre (196,192) (just above the horizon).
- halo_1..halo_4.png 25x25 / 37x37 / 49x49 / 61x61 (radius 12/18/24/30), scale 1, centre on the sun centre
  (top-left = sun centre - radius). hook: halo_1 (blink). twist②: step halo_1 -> halo_4 while the sun descends.
  halo_strong.png 61x61 = denser halo for answer②.
- rock.png 48x20: Nuri's rock for answer②, scale 1, top-left (40,248); stand Nuri (scale 2) on rock top y=250.
- bg_earth.png 270x480 (basics): red sea sunset, sun centre (52,170) on the sea horizon y=170, beach top y=240,
  Nuri on y=262. Beams enter from the left at about y=150 toward Nuri's eye.
- earth_thumb.png 66x46 framed mini Earth sunset (twist②), e.g. scale 1 at (16,60) with plate_small "반대?" under it.
- bg_dark.png 270x480: explain panel x 12..257, y 46..293.
- sky_dome.png 200x104 (explain①): scale 1 at (35,80). Sun centre sprite (100,100); blue-grey area radius 22.
  ring_dash.png 55x28 dashed half-ring, centre sprite (27,27): place at dome top-left + (73,73) -> (108,153).
- lens_a.png / lens_b.png 64x84 (explain②): magnifier, glass centre (30,30) r=24, dust grains drift between frames.
  Toggle a/b every ~10 frames. Scale 2 -> 128x168, e.g. top-left (60,70).
- dust.png 4x4 single grain, dust_layer.png 160x70 band of grains (explain③④⑤ "먼지 층"), e.g. scale 1 at (70,120).
- beam_white.png 70x9, beam_blue.png 112x9, beam_yellow.png 100x9, beam_red.png 100x9: horizontal arrows pointing
  RIGHT (tip at right edge, shaft centre y=4). Blue is exactly one 12px dash longer than yellow/red (explain③).
  Reveal left->right with a clip. Also used for basics (white in, yellow/red reach Nuri).
- dot_blue.png 4x4: scattered blue bits for basics (fly up/down off the white beam).
- fan_blue.png / fan_warm.png 80x130, scatter origin = dust grain at sprite (3,65), rays point RIGHT.
  Blue spread +-10 deg, warm +-60 deg. explain④ fan_blue at (40,100), explain⑤ fan_warm at (150,100) (side by side).
- path_noon.png / path_dusk.png 120x150 framed panels (answer①): scale 1 at (10,80) and (140,80).
  Noon: short vertical sun->viewer path. Dusk: long slanted path, more dust along it, blue-grey halo.
  Labels "짧게 / 길게" on plate_small under each (y 236).
- plate_wide.png 170x16, plate_small.png 90x16: dark label backing for engine text (W / y text).
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, disc, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"
HORIZON = 200
CLEAR = (0, 0, 0, 0)


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour)."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def bands(img, rows, x0=0, x1=None):
    """rows = [(y0, y1, colour)]; 2-row checker seam between neighbouring bands (no blends)."""
    x1 = img.width if x1 is None else x1
    px = img.load()
    for y0, y1, c in rows:
        for y in range(y0, y1):
            for x in range(x0, x1):
                px[x, y] = rgba(c)
    for (_, _, a), (y0, _, b) in zip(rows, rows[1:]):
        for y in (y0 - 1, y0):
            for x in range(x0, x1):
                if (x + y) % 2 == 0:
                    px[x, y] = rgba(a if y == y0 else b)


# ------------------------------------------------------------ Mars
def mars_sky(dusk):
    img = canvas()
    if dusk:  # orange high up -> yellow near the horizon (never blue)
        bands(img, [(0, 70, "o"), (70, 140, "o"), (140, 175, "Y"), (175, HORIZON + 12, "Y")])
        px = img.load()
        for y in range(70, 140):  # middle band: sparse yellow dither = banded step
            for x in range(W):
                if (x + 2 * y) % 4 == 0:
                    px[x, y] = rgba("Y")
    else:  # butterscotch day sky
        bands(img, [(0, 80, "s"), (80, 150, "S"), (150, HORIZON + 12, "S")])
        px = img.load()
        for y in range(150, HORIZON + 12):
            for x in range(W):
                if (x + 2 * y) % 4 == 0:
                    px[x, y] = rgba("Y")
    return img


def mars_ground(dusk):
    """Ground layer on a transparent canvas: distant hills, rust sand, rocks, pebbles."""
    img = canvas()
    px = img.load()
    hill, near, mid, far = ("h", "r", "H", "h") if dusk else ("H", "o", "r", "H")
    for x in range(W):
        top = HORIZON - round(4 + 4 * math.sin(x / 23) + 3 * math.sin(x / 9 + 1) + (6 if 150 < x < 190 else 0)
                              * math.sin((x - 150) / 40 * math.pi))
        for y in range(top, HORIZON):
            px[x, y] = rgba(hill)
        px[x, top - 1] = rgba("K")
        for y in range(HORIZON, H):
            px[x, y] = rgba(near if y < 226 else mid if y < 300 else far)
    bands(img, [(HORIZON, 226, near), (226, 300, mid), (300, H, far)])
    rnd = random.Random(7)
    for _ in range(220):
        x, y = rnd.randrange(W), rnd.randrange(HORIZON + 2, H)
        px[x, y] = rgba("h" if y > 226 else hill)
    for x, y, w in ((30, 214, 10), (226, 220, 14), (104, 236, 6), (160, 280, 8), (12, 300, 12), (246, 330, 9)):
        rock_small(img, x, y, w)
    return img


def rock_small(img, x, y, w):
    h = max(3, w // 2)
    rect(img, [x, y + 1, x + w, y + h], "h", "K")
    rect(img, [x + 2, y, x + w - 2, y + 1], "h", "K")
    rect(img, [x + 1, y + 2, x + w - 2, y + 2], "H")


def rock():
    """48x20 flat-topped rock for Nuri to stand on (top y=2)."""
    img = canvas(48, 20)
    rect(img, [3, 2, 44, 19], "h", "K")
    rect(img, [0, 6, 47, 19], "h", "K")
    rect(img, [4, 3, 43, 7], "h")
    rect(img, [1, 7, 46, 18], "h")
    rect(img, [4, 3, 43, 4], "H")
    rect(img, [1, 8, 3, 15], "H")
    rect(img, [1, 16, 46, 18], "K")
    for x, y in ((12, 11), (13, 11), (30, 9), (36, 13), (37, 13), (22, 14)):
        img.load()[x, y] = rgba("K")
    return img


def sun():
    img = canvas(11, 11)
    disc(img, 5, 5, 5, "Y")
    disc(img, 5, 5, 4, "W")
    return img


def halo(r, strong=False):
    """Blue-grey ring around the sun only. Inner w(+c), middle g/w checker, outer g checker over transparency."""
    n = 2 * r + 1
    img = canvas(n, n)
    px = img.load()
    for y in range(n):
        for x in range(n):
            d = math.hypot(x - r, y - r) / r
            if d > 1:
                continue
            chk = (x + y) % 2 == 0
            if d <= 0.45:
                c = "c" if ((x + 2 * y) % (5 if strong else 9) == 0) else "w"
            elif d <= 0.75:
                c = "g" if strong or chk else "w"
            else:
                c = ("g" if chk else ("N" if strong and (x % 4 == 0) else None))
            px[x, y] = rgba(c) if c else CLEAR
    return img


# ------------------------------------------------------------ Earth (red sunset)
def earth(w, h, horizon, sea_end, sun_x, sun_r):
    img = canvas(w, h)
    f = horizon / 170
    bands(img, [(0, round(60 * f), "r"), (round(60 * f), round(110 * f), "R"), (round(110 * f), round(150 * f), "o"),
                (round(150 * f), horizon, "Y")])
    disc(img, sun_x, horizon, sun_r, "Y")
    disc(img, sun_x, horizon, sun_r - max(1, sun_r // 3), "W")
    px = img.load()
    for y in range(horizon, sea_end):
        for x in range(w):
            px[x, y] = rgba("N" if (y - horizon) % 6 else "B")
    for i, y in enumerate(range(horizon + 1, sea_end, max(2, (sea_end - horizon) // 9))):  # sun glitter path
        half = max(1, sun_r - i * sun_r // 7)
        for x in range(sun_x - half, sun_x + half):
            if 0 <= x < w and (x + i) % 3:
                px[x, y] = rgba("Y" if i < 3 else "o")
    for x in range(w):
        px[x, horizon] = rgba("K")
    for y in range(sea_end, h):
        for x in range(w):
            px[x, y] = rgba("S" if y < sea_end + (h - sea_end) // 3 else "s")
    for x in range(w):
        px[x, sea_end] = rgba("K")
        px[x, sea_end + 1] = rgba("W" if (x // 3) % 2 else "S")  # foam
    return img


def earth_thumb():
    img = canvas(66, 46)
    img.alpha_composite(earth(62, 42, 26, 36, 18, 7), (2, 2))
    rect(img, [0, 0, 65, 45], None, "K")
    rect(img, [1, 1, 64, 44], None, "W")
    return img


# ------------------------------------------------------------ explain diagrams
def bg_dark():
    img = canvas(fill="K")
    rect(img, [12, 46, 257, 293], "N", "d")
    bands(img, [(47, 170, "N"), (170, 293, "K")], 13, 257)
    rect(img, [13, 47, 256, 48], "B")
    px = img.load()
    for y in range(60, 290, 12):
        for x in range(20, 252, 3):
            if px[x, y][:3] == rgba("N")[:3]:
                px[x, y] = rgba("d")
    return img


def sky_dome():
    """200x104 half disc: sun at bottom centre, small blue-grey patch, yellow -> orange bands outward."""
    img = canvas(200, 104)
    px = img.load()
    cx, cy = 100, 100
    for y in range(104):
        for x in range(200):
            d = math.hypot(x - cx, y - cy)
            if d > 98 or y > 100:
                continue
            chk = (x + y) % 2 == 0
            if d <= 5:
                c = "W"
            elif d <= 6:
                c = "Y"
            elif d <= 13:
                c = "c" if (x + 2 * y) % 9 == 0 else "w"
            elif d <= 19:
                c = "g" if chk else "w"
            elif d <= 22:
                c = "g" if chk else "Y"
            elif d <= 48:
                c = "Y"
            elif d <= 52:
                c = "Y" if chk else "o"
            elif d <= 80:
                c = "o"
            elif d <= 84:
                c = "o" if chk else "s"
            else:
                c = "s"
            px[x, y] = rgba(c)
    outline(img)
    rect(img, [1, 101, 198, 103], "h")
    rect(img, [1, 101, 198, 101], "K")
    rect(img, [0, 103, 199, 103], "K")
    return img


def ring_dash():
    img = canvas(55, 28)
    px = img.load()
    r = 25
    for a in range(0, 181):
        if (a // 9) % 2:
            continue
        x = round(27 + r * math.cos(math.radians(a)))
        y = round(27 - r * math.sin(math.radians(a)))
        for dx, dy in ((0, 0), (1, 0), (0, 1)):
            if 0 <= x + dx < 55 and 0 <= y + dy < 28:
                px[x + dx, y + dy] = rgba("W")
    outline(img)
    return img


def dust():
    return from_rows([".KK.", "KSsK", "KsHK", ".KK."])


def from_rows(rows):
    from pixel import from_ascii
    return from_ascii(rows)


def grain(px, x, y, w, h):
    if 1 <= x < w - 2 and 1 <= y < h - 2:
        px[x, y] = rgba("S")
        px[x + 1, y] = rgba("s")
        px[x, y + 1] = rgba("s")
        px[x + 1, y + 1] = rgba("H")


def lens(seed):
    img = canvas(64, 84)
    px = img.load()
    cx = cy = 30
    rnd = random.Random(seed)
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - cx, y - cy)
            if d <= 24:  # glass: dusk-sky tint at half alpha
                px[x, y] = rgba("Y" if y < cy else "o", 110)
            elif d <= 28:
                px[x, y] = rgba("w" if d <= 25 else "g" if d <= 27 else "K")
    for _ in range(16):
        a, rr = rnd.random() * math.tau, 20 * math.sqrt(rnd.random())
        grain(px, round(cx + rr * math.cos(a)), round(cy + rr * math.sin(a)), 64, 64)
    for x, y in ((20, 14), (21, 14), (18, 15), (17, 16), (16, 17), (16, 18)):  # glass glint
        px[x, y] = rgba("W")
    for i in range(30):  # handle down-right
        x, y = 49 + i * 10 // 30, 49 + i
        for dx in range(-3, 4):
            if 0 <= x + dx < 64 and y < 84:
                px[x + dx, y] = rgba("K" if abs(dx) == 3 else "H" if dx < 1 else "h")
    rect(img, [44, 81, 58, 83], "K")
    return img


def beam(c, hi, lo, length):
    """Horizontal arrow pointing RIGHT: dashed shaft (12px period), 9px head."""
    img = canvas(length, 9)
    px = img.load()
    head = 6
    for x in range(length - head):
        if x % 12 < 9:
            for y, col in ((2, "K"), (3, hi), (4, c), (5, lo), (6, "K")):
                px[x, y] = rgba(col)
    for i in range(head):
        x = length - head + i
        span = 4 - i * 4 // head
        for y in range(4 - span, 5 + span):
            px[x, y] = rgba("K" if abs(y - 4) == span or i == 0 else c)
    px[length - 1, 4] = rgba("K")
    return img


def fan(rays):
    """80x130, scatter origin at (3,65); rays = [(deg, colour, length)]."""
    img = canvas(80, 130)
    lay = canvas(80, 130)
    px = lay.load()
    ox, oy = 4, 65
    for deg, c, L in rays:
        a = math.radians(deg)
        for s in range(10, L):
            if s % 10 < 7 or s > L - 5:
                x, y = round(ox + s * math.cos(a)), round(oy - s * math.sin(a))
                px[x, y] = rgba(c)
                px[x, y + 1] = rgba(c)
        tx, ty = ox + L * math.cos(a), oy - L * math.sin(a)  # arrow tip: two barbs
        for b in (a + 2.6, a - 2.6):
            for s in range(1, 5):
                px[round(tx + s * math.cos(b)), round(ty - s * math.sin(b))] = rgba(c)
    outline(lay)
    img.alpha_composite(lay)
    img.alpha_composite(dust(), (1, 63))
    return img


def dust_layer(w=160, h=70, n=70, seed=3):
    img = canvas(w, h)
    px = img.load()
    rnd = random.Random(seed)
    for _ in range(n):
        grain(px, rnd.randrange(w), rnd.randrange(h), w, h)
    return img


def figure():
    from pixel import from_ascii
    return from_ascii([".KKK.", "KwwwK", ".KKK.", "KgggK", "KgggK", ".KgK.", ".KgK.", ".KKK."])


def path_panel(dusk):
    """120x150 framed mini diagram of the sunlight path through the dust layer."""
    img = canvas(120, 150)
    ground = 124
    if dusk:
        bands(img, [(0, 60, "o"), (60, ground, "Y")])
    else:
        bands(img, [(0, 60, "s"), (60, ground, "S")])
    rect(img, [0, ground, 119, 149], "r" if not dusk else "H")
    rect(img, [0, ground, 119, ground], "K")
    px = img.load()
    rnd = random.Random(11)
    for _ in range(46):  # same dust layer in both panels (y 40..ground)
        grain(px, rnd.randrange(4, 116), rnd.randrange(40, ground - 2), 120, 150)
    vx, vy = 82, ground - 4  # viewer's eye
    if dusk:
        sx, sy = 14, ground - 10
        img.alpha_composite(halo(14, strong=True), (sx - 14, sy - 14))
    else:
        sx, sy = 82, 14
    L = math.hypot(vx - sx, vy - sy)
    for i in range(int(L)):  # dashed white path, extra dust sitting on it every few px
        t = i / L
        x, y = round(sx + (vx - sx) * t), round(sy + (vy - sy) * t)
        if i % 6 < 4:
            px[x, y] = rgba("W")
            px[x, y - 1] = rgba("W")
        if dusk and i % 9 == 5 and y > 40:
            grain(px, x, y + 2, 120, 150)
    img.alpha_composite(sun(), (sx - 5, sy - 5))
    rect(img, [0, ground, 119, ground], "K")  # horizon over the sun's lower half
    if dusk:
        rect(img, [0, ground + 1, 119, 149], "H")
    img.alpha_composite(figure(), (vx - 2, ground - 7))
    rect(img, [0, 0, 119, 149], None, "K")
    rect(img, [1, 1, 118, 148], None, "W")
    return img


def plate(w, fill="N"):
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "B")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def dot_blue():
    return from_rows([".KK.", "KcbK", "KbBK", ".KK."])


if __name__ == "__main__":
    out = {}
    for name, dusk in (("day", False), ("dusk", True)):
        g = mars_ground(dusk)
        bg = mars_sky(dusk)
        bg.alpha_composite(g)
        out[f"bg_mars_{name}.png"], out[f"fg_ground_{name}.png"] = bg, g
    out.update({
        "sun.png": sun(), "rock.png": rock(),
        **{f"halo_{i + 1}.png": halo(r) for i, r in enumerate((12, 18, 24, 30))},
        "halo_strong.png": halo(30, strong=True),
        "bg_earth.png": earth(W, H, 170, 240, 52, 18), "earth_thumb.png": earth_thumb(),
        "bg_dark.png": bg_dark(), "sky_dome.png": sky_dome(), "ring_dash.png": ring_dash(),
        "lens_a.png": lens(1), "lens_b.png": lens(2), "dust.png": dust(), "dust_layer.png": dust_layer(),
        "beam_white.png": beam("W", "W", "w", 70), "beam_blue.png": beam("b", "c", "B", 112),
        "beam_yellow.png": beam("y", "Y", "o", 100), "beam_red.png": beam("R", "o", "r", 100),
        "dot_blue.png": dot_blue(),
        "fan_blue.png": fan([(d, "b", 72) for d in (-10, 0, 10)]),
        "fan_warm.png": fan([(d, "y" if i % 2 else "R", 58) for i, d in enumerate((-60, -40, -20, 0, 20, 40, 60))]),
        "path_noon.png": path_panel(False), "path_dusk.png": path_panel(True),
        "plate_wide.png": plate(170), "plate_small.png": plate(90),
    })
    allowed = {rgba(v)[:3] for v in PAL}
    for name, img in out.items():
        if name.startswith(("bg_", "fg_")):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)
        save(img, A / name)
    # Mars skies must never contain blue: only tan/orange/yellow above the hills.
    for n in ("bg_mars_day.png", "bg_mars_dusk.png"):
        sky = {c[:3] for _, c in out[n].crop((0, 0, W, 180)).getcolors(1 << 16)}
        assert not sky & {rgba(k)[:3] for k in "bBcNw"}, n
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
