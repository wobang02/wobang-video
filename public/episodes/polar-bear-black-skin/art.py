"""Episode art: 북극곰의 피부는 사실 검은색이라고?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/polar-bear-black-skin/art.py

Science / storyboard rules baked into the set:
- No snowflake close-ups ('눈처럼' 비유 금지). bg_snow has only flat banded snow, no flakes.
- Light scattering (scatter.png) is many short zigzag dotted paths in many directions starting INSIDE the
  hollow core; no straight mirror-style reflection arrows.
- light_fade.png fades out halfway down the hair and never reaches skin_band.png (광섬유 연출 금지). Put x_red on it.
- All labels (하얀 털, 털 / 피부, 색소 없음, 투명, 겉털: 속이 비었다 ...) are engine text on plate_*.png.

Coordinates (sprite px, multiply by the engine scale):
- bg_snow: horizon y=176, snow ground from y=178. Stand bear feet / Nuri on y≈250 (flat snow band 236..290).
- bear (96x54) faces RIGHT. Feet bottom y=53. Torso centre (for bear_hole, 24x24) at (40, 26):
  place bear_hole top-left at bear (28, 14). Black nose at (93..95, 21..23), eye at (80, 15).
- bear_face (80x64): nose centre (66, 40) -> nose_hl (24x20) top-left at (54, 30).
- paw (56x56): pad centre (28, 36) -> paw_hl (40x30) top-left at (8, 22).
- section_box (120x96) frame; section_fur (116x60) top-left (2, 2); section_skin (116x32) top-left (2, 62).
  Reveal: slide section_skin up from below / fade in.
- hair_white / hair_clear (16x150): same outline, crossfade white -> clear. Core x 6..9.
- light_fade (16x150) overlays hair_clear at the same x, y; skin_band (180x24) goes right under hair bottom.
- hair_bundle / hair_bundle_white (120x130): crossfade dim -> white; scatter (120x130) overlays at same x, y.
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, canvas, vgradient, disc, from_ascii, save, rgba  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour), drawn on transparent pixels."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def ell(x, y, cx, cy, rx, ry):
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def strip(top, bottom, w, h, bands):
    return vgradient(canvas(w, h), top, bottom, 0, h, bands=bands)


# ------------------------------------------------------------ backgrounds (270x480)
def bg_snow():
    img = canvas()
    img.alpha_composite(strip("b", "c", W, 178, 6))  # banded polar sky
    px = img.load()
    # far ice ridge on the horizon: low rolling banks, lit top, cyan shade below
    for x in range(W):
        top = 166 + round(4 * math.sin(x / 19) + 2 * math.sin(x / 7 + 1))
        for y in range(top, 178):
            px[x, y] = rgba("W" if y < top + 4 else "c")
        px[x, top] = rgba("w")
    img.alpha_composite(strip("W", "w", W, H - 178, 5), (0, 178))  # snow field, banded toward the bottom
    rect(img, [0, 176, W, 177], "w")  # horizon line
    rnd = random.Random(7)
    for _ in range(26):  # low snow drifts (flat dashes, not flakes)
        x, y = rnd.randrange(-10, W), rnd.randrange(190, 300)
        L = rnd.randrange(8, 22)
        rect(img, [x, y, x + L, y], "w")
        rect(img, [x + 2, y - 1, x + L - 2, y - 1], "W")
    for x in range(0, W, 2):  # soft distant shadow band where the bear stands
        px[x, 252] = rgba("w")
    return img


def bg_dark():
    img = canvas(fill="K")
    px, rnd = img.load(), random.Random(3)
    for _ in range(50):  # faint micro-grid dots (microscope feel)
        px[rnd.randrange(W), rnd.randrange(44, 296)] = rgba("d")
    for y in range(60, 290, 40):
        for x in range(10, W, 40):
            px[x, y] = rgba("d")
    return img


# ------------------------------------------------------------ bear
def bear():
    """Polar bear side view facing RIGHT, 96x54. White fur, black nose / eye / foot pads."""
    img = canvas(96, 54)
    px = img.load()
    for y in range(54):
        for x in range(96):
            body = ell(x, y, 42, 28, 30, 15)
            hump = ell(x, y, 56, 22, 14, 10)
            neck = ell(x, y, 70, 24, 10, 8)
            head = ell(x, y, 80, 19, 9, 7)
            snout = ell(x, y, 89, 21, 6, 3.5)
            rump = ell(x, y, 18, 27, 11, 12)
            legs = (y >= 34 and y <= 51 and (16 <= x <= 25 or 28 <= x <= 35 or 54 <= x <= 63 or 66 <= x <= 73))
            ear = ell(x, y, 77, 12, 2.5, 2.5)
            tail = ell(x, y, 10, 23, 3, 2.5)
            if body or hump or neck or head or snout or rump or legs or ear or tail:
                px[x, y] = rgba("W")
    # banded shading: belly and far legs grey
    for y in range(54):
        for x in range(96):
            if px[x, y][3]:
                if y >= 38 or (y >= 36 and 26 < x < 62):
                    px[x, y] = rgba("w")
    for x in (28, 29, 30, 31, 32, 33, 34, 35, 66, 67, 68, 69, 70, 71, 72, 73):  # far legs a step darker
        for y in range(38, 52):
            if px[x, y][3]:
                px[x, y] = rgba("w" if y < 44 else "g")
    for x0, x1 in ((16, 25), (28, 35), (54, 63), (66, 73)):  # rounded toe fronts
        px[x1, 51] = px[x1, 50] = (0, 0, 0, 0)
        px[x1 + 0, 49] = rgba("w")
    for x0, x1 in ((16, 25), (28, 35), (54, 63), (66, 73)):  # black foot pads at the sole
        rect(img, [x0, 51, x1, 52], "K")
        rect(img, [x0 + 1, 50, x1 - 1, 50], "d")
    outline(img)
    for y in range(36, 53):  # gaps between near and far legs
        for x in (26, 27, 64, 65):
            px[x, y] = (0, 0, 0, 0)
    for y in range(36, 53):
        for x in (25, 28, 63, 66):
            if px[x, y][3]:
                px[x, y] = rgba("K")
    # fur highlight band along the back
    for x in range(22, 68):
        for y in range(54):
            if px[x, y][3] and px[x, y][:3] != rgba("K")[:3]:
                px[x, y + 1] = rgba("W")
                break
    rect(img, [93, 20, 95, 23], "K")  # nose
    px[94, 20] = rgba("g")
    rect(img, [80, 15, 81, 16], "K")  # eye
    px[80, 15] = rgba("W")
    rect(img, [86, 24, 90, 24], "g")  # mouth line
    px[77, 12] = rgba("g")  # inner ear
    return img


def bear_hole():
    """24x24 opening on the torso: black skin disc with ragged white fur rim ('털이 걷히듯')."""
    img = canvas(24, 24)
    disc(img, 12, 12, 10, "W")
    px = img.load()
    for i, (dx, dy) in enumerate(((1, 0), (0.92, 0.38), (0.7, 0.7), (0.38, 0.92), (0, 1), (-0.38, 0.92),
                                  (-0.7, 0.7), (-0.92, 0.38), (-1, 0), (-0.92, -0.38), (-0.7, -0.7),
                                  (-0.38, -0.92), (0, -1), (0.38, -0.92), (0.7, -0.7), (0.92, -0.38))):
        px[round(12 + dx * 11), round(12 + dy * 11)] = rgba("W")  # fur tufts sticking out
    disc(img, 12, 12, 7, "K")
    for x, y in ((9, 8), (14, 11), (11, 15)):  # skin texture
        px[x, y] = rgba("d")
    outline(img)
    return img


def bear_face():
    """80x64 close-up of the head facing RIGHT, big black nose."""
    img = canvas(80, 64)
    px = img.load()
    for y in range(64):
        for x in range(80):
            if ell(x, y, 34, 34, 26, 22) or ell(x, y, 60, 40, 16, 10) or ell(x, y, 20, 13, 7, 7) \
                    or (x < 18 and 30 <= y <= 63) or ell(x, y, 14, 52, 14, 12):
                px[x, y] = rgba("W")
    for y in range(64):
        for x in range(80):
            if px[x, y][3] and (y >= 50 or (ell(x, y, 60, 40, 16, 10) and y >= 45)):
                px[x, y] = rgba("w")
    outline(img)
    disc(img, 20, 13, 3, "g")  # inner ear
    disc(img, 66, 39, 5, "K")  # nose
    rect(img, [63, 36, 65, 36], "g")
    rect(img, [62, 46, 72, 46], "K")  # mouth
    rect(img, [62, 47, 63, 47], "K")
    rect(img, [42, 26, 44, 28], "K")  # eye
    px[42, 26] = rgba("W")
    for x in range(14, 40):  # brow highlight band
        px[x, 16 + abs(x - 27) // 4] = rgba("W")
    return img


def ring_hl(w, h):
    """Yellow highlight oval ring with dark outline (blink 2x over nose / paw)."""
    img = canvas(w, h)
    px = img.load()
    cx, cy, rx, ry = (w - 1) / 2, (h - 1) / 2, (w - 2) / 2, (h - 2) / 2
    for y in range(h):
        for x in range(w):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            inner = ((x - cx) / (rx - 2)) ** 2 + ((y - cy) / (ry - 2)) ** 2
            if d <= 1 and inner > 1:
                px[x, y] = rgba("y")
    outline(img)
    return img


def paw():
    """56x56 lifted paw, sole toward the viewer: furry leg from the top, black pads, dark claws."""
    img = canvas(56, 56)
    px = img.load()
    for y in range(56):
        for x in range(56):
            if ell(x, y, 28, 34, 22, 20) or (12 <= x <= 44 and y <= 30):
                px[x, y] = rgba("W")
    for y in range(56):  # fur shading band on the right side
        for x in range(56):
            if px[x, y][3] and x > 40:
                px[x, y] = rgba("w")
    outline(img)
    for x in (12, 20, 28, 36, 44):  # fur tufts on the edge
        px[x - 1 if x < 28 else x + 1, 50 if x in (20, 36) else 46] = rgba("W")
    for cx in (15, 23, 33, 41):  # toe pads + claws
        cy = 22 if cx in (23, 33) else 25
        disc(img, cx, cy, 3, "K")
        px[cx - 1, cy - 1] = rgba("d")
        rect(img, [cx, cy - 6, cx, cy - 5], "d")
    px2 = img.load()
    for y in range(28, 46):  # big palm pad (rounded rect)
        for x in range(14, 43):
            if ell(x, y, 28, 37, 14, 9):
                px2[x, y] = rgba("K")
    rect(img, [20, 31, 26, 31], "d")
    return img


# ------------------------------------------------------------ section (basics②)
def section_box():
    img = canvas(120, 96)
    rect(img, [0, 0, 119, 95], "N", "K")
    rect(img, [1, 1, 118, 1], "b")
    rect(img, [1, 94, 118, 94], "K")
    return img


def section_fur():
    """116x60 white fur layer: vertical banded strands rooted at the bottom."""
    img = canvas(116, 60)
    px, rnd = img.load(), random.Random(5)
    for x in range(0, 116, 4):
        top = rnd.randrange(2, 12)
        lean = rnd.choice((-1, 0, 1))
        for y in range(top, 60):
            xx = x + 1 + (lean if y < 24 else 0)
            if 0 <= xx < 115:
                px[xx, y] = rgba("W")
                px[xx + 1, y] = rgba("w" if y > 40 else "W")
        for y in range(top, 60):  # dark gap line between strands
            if 0 <= x < 116 and px[x, y][3] == 0:
                px[x, y] = rgba("g", 160)
    return img


def section_skin():
    """116x32 black skin band, top edge rough where hairs root."""
    img = canvas(116, 32, fill="K")
    px = img.load()
    rect(img, [0, 0, 115, 0], "d")
    for x in range(2, 116, 4):  # hair roots
        px[x, 1] = rgba("w")
        px[x, 2] = rgba("g")
    for x, y in ((10, 14), (30, 22), (52, 12), (74, 24), (96, 15), (40, 6), (86, 8)):
        rect(img, [x, y, x + 3, y], "d")
    return img


# ------------------------------------------------------------ hair (explain)
def hair(white):
    """16x150 single hair, slightly tapering. white=False: outline + translucent cyan (colourless) inside."""
    img = canvas(16, 150)
    px = img.load()
    for y in range(2, 148):
        half = 6 if y > 20 else 3 + y * 3 // 20  # pointed tip at the top
        for x in range(8 - half, 8 + half):
            # clear hair sits on bg_dark, so its rim is light cyan instead of K
            px[x, y] = rgba("K" if white else "c") if x in (8 - half, 8 + half - 1) or y == 2 or y == 147 else (
                rgba("W") if white else rgba("c", 70))
    for y in range(24, 140, 3):  # shine band on the left
        px[4, y] = rgba("W" if white else "c", 255 if white else 170)
    if white:
        for y in range(22, 146):
            px[10, y] = rgba("w")
    return img


def hair_cross():
    """80x80 cross-section of a guard hair: translucent shell ring + hollow (empty) core."""
    img = canvas(80, 80)
    disc(img, 40, 40, 34, "c")  # light rim: sits on bg_dark
    disc(img, 40, 40, 33, "c")
    px = img.load()
    for y in range(80):
        for x in range(80):
            if px[x, y][:3] == rgba("c")[:3]:
                px[x, y] = rgba("c", 110)
    disc(img, 40, 40, 16, "K")  # inner wall line
    disc(img, 40, 40, 15, "N")  # hollow core = empty space (dark)
    for y in range(80):
        for x in range(80):
            if px[x, y][:3] == rgba("N")[:3]:
                px[x, y] = rgba("N", 120)
    for a in range(-10, 11):  # shell shine arc
        px[26 + a // 3, 14 + abs(a) // 2] = rgba("W")
    return img


def hair_bundle(white):
    """120x130 several hollow guard hairs side by side (core visible). white=True: brighter look."""
    img = canvas(120, 130)
    px = img.load()
    for i, x0 in enumerate(range(6, 114, 18)):
        top = 6 + (i * 7) % 14
        for y in range(top, 128):
            for x in range(x0, x0 + 12):
                edge = x in (x0, x0 + 11) or y == top
                core = x0 + 4 <= x <= x0 + 7
                if edge:
                    px[x, y] = rgba("K" if white else "c")
                elif core:
                    px[x, y] = rgba("W", 230) if white else rgba("N", 150)
                else:
                    px[x, y] = rgba("W") if white else rgba("c", 80)
            if white:
                px[x0 + 9, y] = rgba("w")
    return img


def light_dot():
    return from_ascii([".y.", "yYy", ".y."])


def scatter():
    """120x130 yellow dotted zigzag paths starting inside the hair cores, bouncing in many directions,
    most leaving up / sideways (a few go down). Overlay on hair_bundle at the same x, y."""
    img = canvas(120, 130)
    px = img.load()
    U, D, L, R = -1, 1, -1, 1
    routes = [  # per hair: zigzag direction sequences (dx, dy) per segment
        [[(L, U), (R, U), (L, U)], [(R, 0), (R, U), (R, D)]],
        [[(R, U), (L, U), (R, U)], [(L, D), (L, 0), (L, U)]],
        [[(L, U), (L, 0), (L, U)], [(R, D), (R, U), (R, U)]],
        [[(R, U), (R, 0), (R, U)], [(L, U), (R, U), (L, U)]],
        [[(R, 0), (R, U), (R, 0)], [(L, U), (L, D), (L, U)]],
        [[(L, U), (R, U), (R, U)], [(R, D), (L, D), (R, D)]],
    ]
    for i, x0 in enumerate(range(6, 114, 18)):
        for j, route in enumerate(routes[i]):
            x, y = x0 + 5 + j, 50 + (i * 11) % 36
            for seg, (dx, dy) in enumerate(route):
                for k in range(7 + (i + seg) % 3):
                    x, y = x + dx, y + dy
                    if 0 <= x < 120 and 0 <= y < 130 and k % 2 == 0:
                        px[x, y] = rgba("y")
            if 1 <= x < 119 and 1 <= y < 129:  # bright head at the path end
                for ox, oy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    px[x + ox, y + oy] = rgba("Y" if (ox, oy) == (0, 0) else "y")
    return img


def light_fade():
    """16x150 yellow beam inside the hair, entering at the top and fading out by ~y80 (never reaches skin)."""
    img = canvas(16, 150)
    px = img.load()
    for y in range(4, 86):
        a = 255 if y < 30 else 190 if y < 46 else 120 if y < 62 else 60 if y < 74 else 25
        for x in (7, 8):
            if y < 62 or (y + x) % 2 == 0:  # thin out into a dither before vanishing
                px[x, y] = rgba("y", a)
    return img


def skin_band():
    """180x24 black skin under the hair; grey top line so it reads on bg_dark."""
    img = canvas(180, 24, fill="K")
    rect(img, [0, 0, 179, 1], "g")
    rect(img, [0, 2, 179, 2], "d")
    px = img.load()
    for x, y in ((12, 10), (40, 16), (70, 8), (104, 14), (140, 10), (166, 18)):
        rect(img, [x, y, x + 4, y], "d")
        px[x + 1, y + 2] = rgba("d")
    return img


# ------------------------------------------------------------ marks & panels
def x_red():
    """24x24 thick red X."""
    img = canvas(24, 24)
    px = img.load()
    for y in range(2, 22):
        for x in range(2, 22):
            if abs(x - y) <= 1 or abs(x + y - 23) <= 1:
                px[x, y] = rgba("R")
    outline(img)
    return img


def plate(w, fill="N"):
    """Label backing for engine text (w x 16)."""
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], fill, "K")
    rect(img, [1, 1, w - 2, 1], "b" if fill == "N" else "W")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


def checklist():
    """Paper panel 210x84 for three engine-text rows at y≈10, 34, 58 (text includes '+')."""
    img = canvas(210, 84)
    rect(img, [1, 1, 209, 83], "K")
    rect(img, [0, 0, 208, 82], "W", "K")
    rect(img, [1, 1, 207, 3], "Y")
    rect(img, [1, 80, 207, 81], "w")
    rect(img, [8, 30, 200, 30], "w")
    rect(img, [8, 54, 200, 54], "w")
    return img


if __name__ == "__main__":
    out = {
        "bg_snow.png": bg_snow(), "bg_dark.png": bg_dark(),
        "bear.png": bear(), "bear_hole.png": bear_hole(), "bear_face.png": bear_face(),
        "nose_hl.png": ring_hl(24, 20), "paw.png": paw(), "paw_hl.png": ring_hl(40, 30),
        "section_box.png": section_box(), "section_fur.png": section_fur(), "section_skin.png": section_skin(),
        "hair_white.png": hair(True), "hair_clear.png": hair(False), "hair_cross.png": hair_cross(),
        "hair_bundle.png": hair_bundle(False), "hair_bundle_white.png": hair_bundle(True),
        "light_dot.png": light_dot(), "scatter.png": scatter(), "light_fade.png": light_fade(),
        "skin_band.png": skin_band(), "x_red.png": x_red(),
        "plate_wide.png": plate(170), "plate_small.png": plate(90), "checklist.png": checklist(),
    }
    allowed = {rgba(v)[:3] for v in "KNBbcWwgdYyoRrGeSsHhPp"}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # sprites palette-only (bg gradients are banded blends)
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
