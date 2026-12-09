"""Episode art: 우주에서도 키가 커질까?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/space-taller/art.py

Content rules baked into the set (storyboard 그리기 주의):
- Spine = 9 identical bone blocks (18x8 incl. outline). Blocks never grow or multiply in any frame.
  Only two things change: the flat pink gap between blocks (1px -> 2px) and the S-curve (full -> half -> straight).
  The pink gap is a narrow flat strip behind the blocks: it never bulges out past the block edges.
- No "무중력" / "중력 0" anywhere. All labels are engine text on DARK plates (plate_*.png, checklist.png).
- Small sprites used on the space backdrop carry a light 'w' rim outside the 1px K outline.

Backdrops (270x480):
  bg_space  : hook. Banded night + stars.
  bg_board  : basics①, explain①③④. Classroom chalkboard (inner y 56..270), chalk ground line at y=262 (x 70..200).
              Spine sprite at scale 2 with its bottom row (spine y=95) on y=262: place spine top-left at (cx-48, 72).
  bg_split  : basics②. Left half morning (sun icon baked, top-left), right half evening (sunset icon baked,
              top-right), divider x=134..135. Ground line y=250 -> hero scale 3 centre y=214, left cx=67, right cx=202.
  bg_station: twist①②, explain②. ISS interior, grey wall panels, round window (centre 214,92, r=26) with Earth.
              No floor: hero floats. Suggested hero centre (120,190).
  bg_ground : answer②. Daytime sky + grass, ground line y=250 -> hero scale 3 centre y=214.

Spine (all 48x98, identical canvas; bottom block centre fixed at (24,91), bottom row y=95):
  spine_g1_s : pressed (gap 1px), full S-curve.
  spine_g2_s : loosened (gap 2px), full S-curve.
  spine_g2_m : gap 2px, half S-curve.
  spine_g2_t : gap 2px, straight. Blocks stay level (x shifts 0,2,3,2,0,-2,-3,-2,0 x curve). At the sharpest bends
               the 2px gap pinches to 1px (wedge), so the curved column is shorter and straightening adds height.
               Top-block centre y printed on run (g1 19 / g2_s 14 / g2_m 12 / g2_t 11); block rows are centre-3..centre+4.
  spine_b1..spine_b9 : build-up frames of spine_g1_s (b1 = bottom block only ... b9 = full).
Props:
  ruler (11x44 incl. light rim, ticks every 3px from y=3, long tick every 9px), marker (17x7 incl. rim, yellow head line, tip x=1, line row y=3),
  station (72x26 exterior, solar panels), capsule (24x40 with parachute, capsule body bottom row y=39),
  weight (40x28 grey weight, dark face plate y 10..23 for engine text "몸무게"), arrow_down (11x15), arrow_up (11x15),
  bone (24x11), xmark (13x13), check (13x11), pencil (23x7), droplet (7x8), sun (24x24), sunset (24x24),
  checklist (210x90 dark card, 3 rows at text y≈17, 45, 73; row icon slot x≈14), plate_small (64x16), plate_wide (170x16).
  Question mark: use public/brand/icon_question.png.
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, vgradient, from_ascii, save, rgba, disc  # noqa: E402
from PIL import ImageDraw  # noqa: E402

A = HERE / "assets"


def rect(img, box, fill, outline=None):
    ImageDraw.Draw(img).rectangle(box, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None)


def poly(img, pts, fill, outline=None):
    ImageDraw.Draw(img).polygon(pts, fill=rgba(fill), outline=rgba(outline) if outline else None)


def line(img, pts, color, width=1):
    ImageDraw.Draw(img).line(pts, fill=rgba(color), width=width)


def outline(img, color="K"):
    """1px outline around every opaque region (4-neighbour)."""
    px, (w, h) = img.load(), img.size
    edge = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] == 0 and any(
        0 <= x + dx < w and 0 <= y + dy < h and px[x + dx, y + dy][3] == 255
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    for p in edge:
        px[p] = rgba(color)
    return img


def rim(img):
    """Light rim outside the dark outline so small sprites read on the dark space backdrop. Adds 1px padding."""
    out = canvas(img.width + 2, img.height + 2)
    out.alpha_composite(img, (1, 1))
    return outline(out, "w")


def stars(img, n, y1, seed):
    px, rnd = img.load(), random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(W), rnd.randrange(0, y1)
        px[x, y] = rgba(rnd.choice("WWwc"))
    for _ in range(n // 12):  # a few bright crosses
        x, y = rnd.randrange(3, W - 3), rnd.randrange(46, y1 - 3)
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            px[x + dx, y + dy] = rgba("W" if dx == dy == 0 else "c")


# ------------------------------------------------------------ backgrounds
def bg_space():
    img = vgradient(canvas(), "K", "N", 0, H, bands=6)
    stars(img, 140, H, 7)
    return img


def bg_board():
    img = canvas(fill="d")
    for x in range(0, W, 30):  # wall seams
        line(img, [(x, 0), (x, 299)], "K")
    rect(img, [8, 48, 261, 278], "H", "K")      # wood frame
    rect(img, [10, 50, 259, 52], "o")
    rect(img, [14, 56, 255, 272], "e", "K")     # board
    vgradient_box(img, [15, 57, 254, 271], "e", "N", 3)
    ov = canvas()
    o = ImageDraw.Draw(ov)
    for i, (x, y, w) in enumerate([(30, 80, 40), (190, 100, 46), (34, 228, 30), (206, 214, 28)]):  # faint chalk smudges
        o.line([(x, y), (x + w, y - 3)], fill=rgba("W", 40), width=3)
    o.line([(70, 262), (200, 262)], fill=rgba("W", 170))      # chalk ground line
    for x in range(74, 200, 8):
        o.line([(x, 263), (x - 4, 267)], fill=rgba("W", 90))   # hatching under the ground
    img.alpha_composite(ov)
    rect(img, [6, 278, 263, 284], "H", "K")      # chalk tray
    rect(img, [40, 276, 54, 277], "W")
    rect(img, [200, 276, 210, 277], "Y")
    rect(img, [0, 292, W, H], "K")
    return img


def vgradient_box(img, box, top, bottom, bands=4):
    x0, y0, x1, y1 = box
    img.alpha_composite(vgradient(canvas(x1 - x0 + 1, y1 - y0 + 1), top, bottom, bands=bands), (x0, y0))


def ground(img, gy, sky=("b", "c")):
    vgradient_box(img, [0, 0, img.width - 1, gy - 1], *sky, bands=6)
    rect(img, [0, gy, W, gy + 7], "G")
    rect(img, [0, gy, W, gy], "K")
    rect(img, [0, gy + 8, W, H], "H")
    rect(img, [0, gy + 8, W, gy + 8], "e")
    for y in range(gy + 18, H, 12):
        for x in range((y * 7) % 40, W, 40):
            rect(img, [x, y, x + 3, y], "h")
    for x in range(3, img.width, 9):  # grass tufts
        img.putpixel((x, gy - 1), rgba("G"))
        img.putpixel((x, gy - 2), rgba("K"))


def bg_split():
    img = canvas()
    left, right = canvas(135, H), canvas(135, H)
    ground(left, 250, ("b", "c"))
    ground(right, 250, ("N", "o"))
    img.alpha_composite(left, (0, 0))
    img.alpha_composite(right, (135, 0))
    rect(img, [134, 44, 135, 299], "K")
    img.alpha_composite(sun(), (18, 60))
    img.alpha_composite(sunset(), (228, 60))
    return img


def bg_station():
    img = canvas(fill="g")
    # wall panels: light grey tiles with dark seams and bolts
    for y0 in range(44, 300, 52):
        for x0 in range(0, W, 54):
            rect(img, [x0, y0, x0 + 53, y0 + 51], "w", "K")
            rect(img, [x0 + 1, y0 + 1, x0 + 52, y0 + 1], "W")
            rect(img, [x0 + 1, y0 + 46, x0 + 52, y0 + 50], "g")
            for bx, by in ((x0 + 4, y0 + 4), (x0 + 49, y0 + 4)):
                img.putpixel((bx, by), rgba("d"))
    rect(img, [0, 0, W, 43], "d")
    rect(img, [0, 43, W, 43], "K")
    # cable run + handrail
    rect(img, [0, 70, 150, 71], "y")
    rect(img, [0, 74, 150, 75], "B")
    rect(img, [148, 66, 160, 79], "d", "K")  # cables end in a junction box
    rect(img, [150, 68, 158, 68], "g")
    rect(img, [20, 240, 110, 244], "y", "K")
    for x in (24, 104):
        rect(img, [x, 245, x + 3, 252], "g", "K")
    # round window with Earth
    cx, cy, r = 214, 92, 26
    disc(img, cx, cy, r + 3, "d", "K")
    disc(img, cx, cy, r, "K")
    win = canvas(2 * r + 1, 2 * r + 1)
    disc(win, r, r, r, "K")
    stars_px = win.load()
    for sx, sy in ((10, 12), (30, 6), (40, 18), (18, 24)):
        stars_px[sx, sy] = rgba("W")
    earth = canvas(2 * r + 1, 2 * r + 1)
    disc(earth, r + 10, r + 40, 42, "B")
    disc(earth, r + 10, r + 40, 40, "b")
    ep = earth.load()
    rnd = random.Random(3)
    for _ in range(9):  # continents and clouds
        x, y = rnd.randrange(8, 2 * r), rnd.randrange(r, 2 * r)
        if ep[x, y][3]:
            disc(earth, x, y, 3, rnd.choice("GGW"))
    mask = win.getchannel("A")
    ec = canvas(2 * r + 1, 2 * r + 1)
    ec.paste(earth, (0, 0), mask)
    win.alpha_composite(ec)
    img.alpha_composite(win, (cx - r, cy - r))
    line(img, [(cx - 16, cy - 18), (cx - 8, cy - 22)], "W")  # glass glint
    rect(img, [0, 300, W, H], "K")
    return img


def bg_ground():
    img = canvas()
    ground(img, 250)
    rnd = random.Random(5)
    for x, y in ((30, 80), (170, 110), (110, 66)):  # clouds
        cl = canvas(40, 16)
        for dx, r in ((8, 6), (18, 8), (29, 6)):
            disc(cl, dx, 9, r, "W")
        outline(cl, "w")
        img.alpha_composite(cl, (x + rnd.randrange(-4, 5), y))
    return img


# ------------------------------------------------------------ spine
SPINE_W, SPINE_H, N_BLOCK, BW, BH = 48, 98, 9, 18, 8
BASE = (24, 91)


S_OFFSET = (0, 2, 3, 2, 0, -2, -3, -2, 0)  # integer x shift per block, bottom to top: smooth S


def spine_centres(gap, curve):
    """Integer centres of the level blocks, bottom to top.

    A curved column is shorter than a straight one: at joints where neighbours are shifted sideways the gap
    is pinched (wedge-like). Loss grows with dx^2 (k=0.15 -> full S loses 3px, half S 1px) and never takes a
    visible gap below 1px, so the pressed 1px frame keeps all gaps and the 2px frames show 1px at the bends.
    """
    x0, y0 = BASE
    xs = [x0 + round(o * curve) for o in S_OFFSET]
    pts, y, acc, lost = [(xs[0], y0)], y0, 0.0, 0
    for a, b in zip(xs, xs[1:]):
        acc += 0.15 * (b - a) ** 2
        cut = min(round(acc) - lost, gap - 1)
        lost += cut
        y -= BH + gap - cut
        pts.append((b, y))
    return pts


def spine(gap, curve, n=N_BLOCK):
    img = canvas(SPINE_W, SPINE_H)
    pts = spine_centres(gap, curve)[:n]
    l, r, t = -BW // 2, BW // 2 - 1, -BH // 2 + 1  # block box relative to centre: 18x8, rows y-3..y+4
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):  # flat pink joint, inset 3px from both blocks: never bulges
        rect(img, [max(x0, x1) + l + 3, y1 + t + BH, min(x0, x1) + r - 3, y0 + t - 1], "p")
    for x, y in pts:
        rect(img, [x + l, y + t, x + r, y + t + BH - 1], "W", "K")
        rect(img, [x + l + 1, y + t + BH - 3, x + r - 1, y + t + BH - 2], "w")
    return img


def top_row(img):
    return next(y for y in range(img.height) if any(img.getpixel((x, y))[3] for x in range(img.width)))


# ------------------------------------------------------------ props
def ruler():
    img = canvas(9, 42)
    rect(img, [0, 0, 6, 39], "Y", "K")
    rect(img, [5, 1, 5, 38], "o")
    for i, y in enumerate(range(2, 39, 3)):
        line(img, [(1, y), (2 if i % 3 else 4, y)], "K")
    return rim(img)


def marker():
    img = canvas(15, 5)
    rect(img, [1, 1, 12, 3], "y", "K")
    img.putpixel((1, 2), rgba("Y"))
    img.putpixel((0, 2), rgba("K"))
    return rim(img)


def station():
    img = canvas(72, 26)
    lay = canvas(72, 26)
    rect(lay, [2, 12, 69, 13], "w")                 # truss
    for x0 in (3, 15, 47, 59):                      # solar panels
        rect(lay, [x0, 2, x0 + 9, 10], "B")
        rect(lay, [x0, 15, x0 + 9, 23], "B")
    rect(lay, [26, 8, 45, 17], "W")                 # modules
    rect(lay, [31, 5, 40, 20], "w")
    outline(lay)
    for x0 in (3, 15, 47, 59):
        for y0 in (2, 15):
            for y in range(y0 + 2, y0 + 9, 3):
                line(lay, [(x0, y), (x0 + 9, y)], "N")
            line(lay, [(x0 + 1, y0), (x0 + 8, y0)], "b")
    rect(lay, [27, 9, 44, 9], "W")
    line(lay, [(33, 12), (38, 12)], "K")
    img.alpha_composite(rim(lay))
    return img


def capsule():
    img = canvas(24, 40)
    lay = canvas(24, 40)
    ImageDraw.Draw(lay).pieslice([1, 1, 22, 22], 180, 360, fill=rgba("o"))  # parachute dome
    for x in range(1, 22, 6):
        rect(lay, [x, 7, x + 2, 11], "W")
    poly(lay, [(7, 26), (16, 26), (20, 37), (3, 37)], "w")                    # capsule body
    outline(lay)
    for a, b in (((2, 12), (8, 26)), ((21, 12), (15, 26)), ((11, 12), (11, 26))):
        line(lay, [a, b], "K")                                                # cords
    rect(lay, [9, 29, 13, 31], "b")                                           # window
    rect(lay, [3, 37, 20, 37], "H")                                           # heat shield
    img.alpha_composite(lay)
    return img


def weight():
    img = canvas(40, 28)
    lay = canvas(40, 28)
    rect(lay, [14, 1, 25, 6], "g")                   # handle
    poly(lay, [(5, 7), (34, 7), (38, 26), (1, 26)], "g")
    outline(lay)
    px = lay.load()
    for x in range(17, 23):                          # handle hole
        for y in range(3, 6):
            px[x, y] = (0, 0, 0, 0)
    rect(lay, [16, 2, 23, 2], "K")
    rect(lay, [16, 6, 23, 6], "K")
    rect(lay, [6, 8, 33, 8], "w")                    # top highlight band
    rect(lay, [5, 10, 34, 23], "d", "K")             # dark face plate for engine text
    rect(lay, [2, 25, 37, 25], "d")
    img.alpha_composite(lay)
    return img


def arrow_down():
    return from_ascii([
        "...KKKKK...",
        "...KyyoK...",
        "...KyyoK...",
        "...KyyoK...",
        "...KyyoK...",
        "...KyyoK...",
        "...KyyoK...",
        "KKKKyyoKKKK",
        "KyyyyyyyyoK",
        ".KyyyyyyoK.",
        "..KyyyyoK..",
        "...KyyoK...",
        "....KoK....",
        ".....K.....",
        "...........",
    ])


def bone():
    img = canvas(24, 11)
    lay = canvas(24, 11)
    for cx, cy in ((3, 3), (3, 7), (20, 3), (20, 7)):
        disc(lay, cx, cy, 2, "W")
    rect(lay, [4, 4, 19, 6], "W")
    outline(lay)
    rect(lay, [5, 6, 18, 6], "w")
    img.alpha_composite(lay)
    return img


def xmark():
    img = canvas(13, 13)
    line(img, [(1, 1), (11, 11)], "R", 3)
    line(img, [(11, 1), (1, 11)], "R", 3)
    return outline(img)


def check():
    img = canvas(13, 11)
    line(img, [(1, 5), (4, 8), (11, 1)], "G", 3)
    return outline(img)


def pencil():
    return rim(from_ascii([
        "KKKKKKKKKKKKKKKKK....",
        "KpKyyyyyyyyyyyyyKSK..",
        "KpKYYYYYYYYYYYYYKSSKK",
        "KpKoooooooooooooKSK..",
        "KKKKKKKKKKKKKKKKKK...",
    ]))


def droplet():
    return rim(from_ascii([
        "..K..",
        ".KcK.",
        "KcWbK",
        "KbbbK",
        "KbbBK",
        ".KKK.",
    ]))


def sun():
    img = canvas(24, 24)
    for a in range(0, 360, 45):
        x, y = 12 + 10 * math.cos(math.radians(a)), 12 + 10 * math.sin(math.radians(a))
        line(img, [(12, 12), (round(x), round(y))], "y", 2)
    disc(img, 12, 12, 6, "y")
    disc(img, 11, 11, 3, "Y")
    return outline(img)


def sunset():
    img = canvas(24, 24)
    disc(img, 12, 16, 8, "o")
    disc(img, 11, 14, 4, "y")
    px = img.load()
    for y in range(17, 24):
        for x in range(24):
            px[x, y] = (0, 0, 0, 0)
    outline(img)
    rect(img, [0, 17, 23, 18], "K")
    for y, (a, b) in ((20, (4, 19)), (22, (8, 15))):
        line(img, [(a, y), (b, y)], "o")
    return img


def checklist():
    img = canvas(210, 90)
    rect(img, [2, 2, 209, 89], "K")
    rect(img, [0, 0, 207, 87], "N", "K")
    rect(img, [1, 1, 206, 1], "b")
    for y in (31, 59):
        rect(img, [6, y, 201, y], "B")
    for y in (10, 38, 66):  # icon slots
        rect(img, [7, y, 21, y + 14], "K", "B")
    return img


def plate(w):
    img = canvas(w, 16)
    rect(img, [0, 0, w - 1, 15], "N", "K")
    rect(img, [1, 1, w - 2, 1], "b")
    rect(img, [1, 14, w - 2, 14], "K")
    return img


if __name__ == "__main__":
    out = {
        "bg_space.png": bg_space(), "bg_board.png": bg_board(), "bg_split.png": bg_split(),
        "bg_station.png": bg_station(), "bg_ground.png": bg_ground(),
        "spine_g1_s.png": spine(1, 1.0), "spine_g2_s.png": spine(2, 1.0),
        "spine_g2_m.png": spine(2, 0.5), "spine_g2_t.png": spine(2, 0.0),
        **{f"spine_b{n}.png": spine(1, 1.0, n) for n in range(1, N_BLOCK + 1)},
        "ruler.png": ruler(), "marker.png": marker(), "station.png": station(), "capsule.png": capsule(),
        "weight.png": weight(), "arrow_down.png": arrow_down(), "arrow_up.png": arrow_down().transpose(1),
        "bone.png": bone(), "xmark.png": xmark(), "check.png": check(), "pencil.png": pencil(),
        "droplet.png": droplet(), "sun.png": sun(), "sunset.png": sunset(), "checklist.png": checklist(),
        "plate_small.png": plate(64), "plate_wide.png": plate(170),
    }
    allowed = {rgba(v)[:3] for v in PAL}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        bad = {c[:3] for _, c in img.getcolors(1 << 16) if c[3] and c[:3] not in allowed}
        assert name.startswith("bg_") or not bad, (name, bad)  # bg gradients use banded blends
        save(img, A / name)
    # blocks never change: same count, the column only gets taller via gap + straightening
    tops = {n: spine_centres(g, c)[-1][1] for n, g, c in (("g1_s", 1, 1), ("g2_s", 2, 1), ("g2_m", 2, .5), ("g2_t", 2, 0))}
    assert tops["g1_s"] > tops["g2_s"] > tops["g2_m"] > tops["g2_t"] and tops["g2_s"] - tops["g2_t"] >= 2, tops
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
    print("spine top-block centre y (bottom block centre y=91):", tops)
