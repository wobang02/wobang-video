"""Episode art: 바나나가 휘어 있는 이유는?  ->  assets/*.png (1x, brand palette keys only, no AA/alpha).
Run: python public/episodes/banana-curve/art.py

Crossfade sets share one canvas size (place them at the same x,y):
- plant_0..3      96x150  flower stalk up -> sideways -> hanging down (bud) -> hanging with hands
- bud_closed/open 40x60   cover leaf (G/e, never purple) lifts, small straight green fingers point down
- grow_1..4       64x58   one hand on a fixed down-hanging stalk; tips down -> side -> up, colour G->G/Y->Y->y
- pot_1..3, pot_roots_1..2  40x64  upright pot section: stem grows up, then white roots grow down
- pot_side_0..2   72x48   pot lying on its side, stem tip lifts up
- banana / banana_dots    32x24  hook banana and the dotted curve along its outer edge
- variety_1..3    32x24   strongly / slightly / almost not curved
The bunch tip for the twist ring is printed on run (TIP_* below). No text is baked in (labels are engine text).
Not drawn on purpose (storyboard ban list): sun, auxin particles, seeds, bees/pollen.
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from pixel import W, H, PAL, canvas, save, rgba, from_ascii, vgradient, disc  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

A = HERE / "assets"
LIGHT = (-0.6, -0.8)  # light from the top-left


# ------------------------------------------------------------ core: a tube drawn along a constant-curvature arc
def tube(img, x0, y0, a0, turn, L, prof, paint, outline="K", step=0.25):
    """Centre line starts at (x0,y0) heading a0 degrees (0=right, 90=down), turning `turn` degrees over length L.
    prof(u) = radius at u in [0,1]; paint(u, s, lat) = palette key (s = light dot, lat = side offset -1..1).
    Drawn on its own layer with a 1px K outline, then composited. Returns (end_x, end_y, end_angle, points)."""
    pts, x, y = [], x0, y0
    n = max(1, int(L / step))
    for i in range(n + 1):
        a = math.radians(a0 + turn * i / n)
        pts.append((x, y, a, i / n))
        x += math.cos(a) * L / n
        y += math.sin(a) * L / n
    best = {}
    for cx, cy, a, u in pts:
        r = prof(u)
        if r <= 0:
            continue
        for py in range(int(cy - r) - 1, int(cy + r) + 2):
            for px in range(int(cx - r) - 1, int(cx + r) + 2):
                dx, dy = px + 0.5 - cx, py + 0.5 - cy
                m = math.hypot(dx, dy) - r
                if m <= 0 and (best.get((px, py)) is None or m < best[(px, py)][0]):
                    best[(px, py)] = (m, u, dx / r, dy / r, a)
    layer = canvas(img.width, img.height)
    p = layer.load()
    inside = {k for k in best if 0 <= k[0] < img.width and 0 <= k[1] < img.height}
    for (px, py) in inside:
        _, u, vx, vy, a = best[(px, py)]
        s = vx * LIGHT[0] + vy * LIGHT[1]
        lat = math.cos(a) * vy - math.sin(a) * vx
        p[px, py] = rgba(paint(u, s, lat))
    if outline:
        for (px, py) in inside:
            for qx, qy in ((px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
                if (qx, qy) not in inside and 0 <= qx < img.width and 0 <= qy < img.height:
                    p[qx, qy] = rgba(outline)
    img.alpha_composite(layer)
    return x - math.cos(a) * L / n, y - math.sin(a) * L / n, math.degrees(pts[-1][2]), pts


def fruit_prof(rmax, stem=0.12, tip=0.07):
    def f(u):
        if u < stem:
            return 0.75
        if u > 1 - tip:
            return 0.85
        v = (u - stem) / (1 - stem - tip)
        return max(0.85, rmax * math.sin(math.pi * (0.15 + 0.85 * v)) ** 0.5)
    return f


def fruit_paint(base, light, shade, stem=0.12, tip=0.07):
    def f(u, s, lat):
        if u < stem:
            return "e"
        if u > 1 - tip:
            return "h"
        return light if s > 0.35 else shade if s < -0.4 else base
    return f


def fruit(img, x, y, a0, turn, L, rmax, colors):
    return tube(img, x, y, a0, turn, L, fruit_prof(rmax), fruit_paint(*colors))


def stalk(img, x, y, a0, turn, L, r=1.6):
    """Flower stalk / peduncle: teal e with a G light edge."""
    return tube(img, x, y, a0, turn, L, lambda u: r, lambda u, s, lat: "G" if s > 0.45 else "e")


def bud(img, x, y, a, L, R):
    """Pointed bud wrapped in cover leaves: e body, G lit side, K chevron bract edges."""
    def prof(u):
        return R * math.sqrt(u / 0.35) if u < 0.35 else max(0.5, R * ((1 - u) / 0.65) ** 0.9)

    def paint(u, s, lat):
        if u > 0.12 and (u * L - abs(lat) * R * 0.9) % 6 < 1:
            return "K"
        return "G" if s > 0.15 else "e"
    return tube(img, x, y, a, 0, L, prof, paint)


def leaf(img, x, y, a0, turn, L, R):
    """Banana leaf blade: G with e lower half and e midrib."""
    def prof(u):
        return 1.0 if u < 0.08 else max(0.9, R * math.sin(math.pi * u) ** 0.6)

    def paint(u, s, lat):
        if abs(lat) < 0.18:
            return "e"
        return "e" if s < -0.3 else "G"
    return tube(img, x, y, a0, turn, L, prof, paint)


STAGE = {  # growth stages: (a0, turn, L, rmax, colours base/light/shade)
    1: (72, 4, 10, 1.9, ("G", "G", "e")),
    2: (60, -40, 13, 2.4, ("G", "Y", "e")),
    3: (45, -85, 17, 2.9, ("Y", "W", "y")),
    4: (30, -115, 21, 3.3, ("y", "Y", "o")),
}


def hand(img, x, y, stage, scale=1.0, colors=None):
    """One hand seen from the side: 2 fruits each side of a vertical stalk at (x, y). Back fruits first."""
    a0, turn, L, rmax, col = STAGE[stage]
    col = colors or col
    tips = []
    for back in (True, False):
        for side in (1, -1):
            da = -14 if back else 0
            a = a0 + da if side == 1 else 180 - (a0 + da)
            t = turn if side == 1 else -turn
            ex, ey, _, _ = fruit(img, x + side * 1.5, y - (3 if back else 0), a, t,
                                 L * scale * (0.88 if back else 1), rmax * scale, col)
            if not back:
                tips.append((ex, ey))
    return tips


# ------------------------------------------------------------ backgrounds (270x480)
def sky(img, y0, y1):
    """b above, c below, stepped through 25/50/75% ordered-dither bands (palette-only, no blended colours)."""
    vgradient(img, "b", "c", y0, y1, bands=2)  # 2 bands = pure b / pure c, no in-between colours
    p, span, bayer = img.load(), y1 - y0, ((0, 2), (3, 1))
    for lvl in (1, 2, 3):
        ya = y0 + span * (36 + 6 * lvl) // 100
        for y in range(ya, y0 + span * (42 + 6 * lvl) // 100):
            for x in range(W):
                p[x, y] = rgba("c" if bayer[y % 2][x % 2] < lvl else "b")
    return img


def cloud(img, x, y):
    img.alpha_composite(from_ascii([
        "....KKKK..........",
        "..KKWWWWKK.KKKK...",
        ".KWWWWWWWWKWWWWK..",
        "KWWWWWWWWWWWWWWWKK",
        "KwWWWWWWWWWWWWWWWK",
        ".KwwwwwwwwwwwwwwK.",
        "..KKKKKKKKKKKKKK..",
    ]), (x, y))


def bg_sky():
    img = sky(canvas(), 0, H)
    cloud(img, 18, 58)
    cloud(img, 222, 250)
    return img


def bg_field():
    img = sky(canvas(), 0, 280)
    cloud(img, 200, 64)
    d = ImageDraw.Draw(img)
    for x in range(W):  # back hills e, front ground G, stepped (no AA)
        d.line([x, 250 + int(7 * math.sin(x / 21)), x, H], fill=rgba("e"))
        d.line([x, 272 + int(3 * math.sin(x / 13 + 1)), x, H], fill=rgba("G"))
    d.rectangle([0, 292, W, H], fill=rgba("e"))
    d.line([0, 291, W, 291], fill=rgba("K"))
    for x in range(3, W, 7):  # grass tufts
        y = 272 + int(3 * math.sin(x / 13 + 1))
        d.point((x, y - 1), fill=rgba("G"))
        d.point((x + 2, y + 6), fill=rgba("e"))
    return img


def bg_room():
    img = canvas(fill="g")
    d = ImageDraw.Draw(img)
    for x in range(0, W, 30):  # wallpaper stripes
        d.line([x, 0, x, 229], fill=rgba("d"))
    d.rectangle([0, 230, W, 268], fill=rgba("d"))
    d.line([0, 230, W, 230], fill=rgba("K"))
    d.rectangle([0, 269, W, H], fill=rgba("h"))  # table
    d.rectangle([0, 269, W, 273], fill=rgba("H"))
    d.line([0, 268, W, 268], fill=rgba("K"))
    d.line([0, 274, W, 274], fill=rgba("K"))
    return img


# ------------------------------------------------------------ banana plant (96x150) with the flower stalk frames
STALK = {0: (-90, 0, 12), 1: (-80, 100, 22), 2: (-75, 165, 28), 3: (-75, 165, 28)}


def plant(frame):
    img = canvas(96, 150)
    cx, top = 48, 66
    for a0, turn, L, R in ((-25, 60, 40, 6), (-155, -60, 40, 6), (-60, 50, 44, 7), (-120, -50, 44, 7), (-94, 10, 48, 6)):
        leaf(img, cx, top, a0, turn, L, R)
    # pseudostem: striped G/e bands, slightly wider at the bottom
    p = img.load()
    for y in range(top - 2, 150):
        hw = 5 + (y - top) * 2 // (150 - top)
        for x in range(cx - hw, cx + hw + 1):
            i = x - (cx - hw)
            if x in (cx - hw, cx + hw):
                key = "K"
            elif i == 1:
                key = "G"
            elif i == 2 * hw - 1:
                key = "e"
            else:
                key = "e" if i % 4 == 0 else "G"
            p[x, y] = rgba(key)
    for x in range(cx - 5, cx + 6):  # crown cap
        p[x, top - 3] = rgba("K")
    a0, turn, L = STALK[frame]
    ex, ey, ea, _ = stalk(img, cx, top - 2, a0, turn, L)
    if frame < 3:
        bud(img, ex, ey, ea, 15, 4.2)
    else:  # hanging bunch: stalk keeps going down, two small hands, bud at the end
        ex, ey, ea, _ = stalk(img, ex, ey, ea, 0, 20)
        for ty, sc in ((ey - 16, 0.75), (ey - 7, 0.6)):
            hand(img, ex, ty, 4, sc, ("G", "G", "e"))
        stalk(img, ex, ey - 20, 90, 0, 20)
        bud(img, ex, ey, 90, 11, 3.2)
    return img


# ------------------------------------------------------------ hanging bunch (48x80)
def bunch(colors):
    img = canvas(48, 80)
    tips = []
    for ty, sc in ((14, 0.95), (28, 0.85), (42, 0.72)):
        tips.append(hand(img, 24, ty, 4, sc, colors))
    stalk(img, 24, 0, 90, 0, 58, r=2.1)
    bud(img, 24, 57, 90, 21, 5.2)
    return img, tips


def tip_ring():
    """15x15 y ring with K inside/outside so it reads on any background."""
    img = canvas(15, 15)
    p = img.load()
    for y in range(15):
        for x in range(15):
            d = math.hypot(x - 7, y - 7)
            if 5.5 <= d < 6.5:
                p[x, y] = rgba("y")
            elif 4.5 <= d < 5.5 or 6.5 <= d < 7.5:
                p[x, y] = rgba("K")
    return img


# ------------------------------------------------------------ bud closeup (40x60)
def bud_frame(open_):
    img = canvas(40, 60)
    stalk(img, 20, 0, 90, 0, 14, r=2.1)
    bud(img, 20, 13, 90, 45, 9)
    if open_:
        # revealed row of small straight green fingers, tips pointing down
        for i, fx in enumerate((22, 25.5, 29)):
            fruit(img, fx, 17 + i, 90, 0, 9, 1.4, ("G", "G", "e"))
        # the cover leaf lifted outward (G/e), hinged at the bud's upper right
        tube(img, 28, 18, -40, -25, 15, lambda u: max(0.8, 4 * math.sin(math.pi * u) ** 0.7),
             lambda u, s, lat: "G" if s > -0.1 else "e")
    return img


# ------------------------------------------------------------ growth frames (64x52): stalk fixed hanging down
def grow(stage):
    img = canvas(64, 58)
    tips = hand(img, 32, 20, stage)
    stalk(img, 32, 0, 90, 0, 46, r=2.1)
    bud(img, 32, 45, 90, 12, 3.6)
    return img, tips


# ------------------------------------------------------------ pots
def pot_body():
    """40x64 cut-away pot: H walls, h soil, K outline. Soil interior polygon returned for clipping."""
    img = canvas(40, 64)
    d = ImageDraw.Draw(img)
    d.polygon([(3, 38), (36, 38), (32, 63), (7, 63)], fill=rgba("H"), outline=rgba("K"))
    soil = [(7, 39), (32, 39), (29, 60), (10, 60)]
    d.polygon(soil, fill=rgba("h"))
    d.rectangle([1, 34, 38, 38], fill=rgba("H"), outline=rgba("K"))
    d.line([2, 35, 37, 35], fill=rgba("o"))  # rim highlight
    d.line([8, 39, 31, 39], fill=rgba("K"))  # soil surface
    for x, y in ((12, 45), (24, 43), (17, 52), (27, 54), (14, 57), (21, 48)):
        d.point((x, y), fill=rgba("H"))
    return img, soil


def roots(img, n):
    """White roots growing down inside the soil (clipped to the soil)."""
    layer = canvas(img.width, img.height)
    W_ = lambda u, s, lat: "W" if s > -0.3 else "w"
    th = lambda u: 0.8
    if n:
        L = (7, 13, 20)[n]
        _, _, _, pts = tube(layer, 19.5, 40, 92, -12, L, th, W_)
        for k, (a, t, bl) in enumerate(((140, -20, 5), (40, 20, 6), (130, -10, 6))[:n + 1]):
            px, py, _, _ = pts[min(len(pts) - 1, int(len(pts) * (0.35 + 0.25 * k)))]
            tube(layer, px, py, a, t, bl * (0.6 + 0.4 * n / 2), th, W_)
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).polygon([(8, 40), (31, 40), (29, 60), (10, 60)], fill=255)
    img.paste(layer, (0, 0), Image.composite(layer, canvas(img.width, img.height), mask).getchannel("A"))
    return img


def sprout(img, x, y, a0, turn, L, leaves):
    green = lambda u, s, lat: "G" if s > -0.2 else "e"
    ex, ey, ea, pts = tube(img, x, y, a0, turn, L, lambda u: 0.9, green)
    lp = lambda u: max(0.7, 2.4 * math.sin(math.pi * u) ** 0.7)
    for k in range(leaves):
        px, py, pa, _ = pts[min(len(pts) - 1, int(len(pts) * (1 - 0.4 * k / max(1, leaves))))]
        ad = math.degrees(pa)
        tube(img, px, py, ad + 55, 20, 7 - k, lp, green)
        tube(img, px, py, ad - 55, -20, 7 - k, lp, green)
    return ex, ey


def pot(stem_h, root_n, leaves):
    img, _ = pot_body()
    roots(img, root_n)
    sprout(img, 19.5, 39, -90, 6, stem_h, leaves)
    return img


def pot_side(frame):
    """Pot lying on its side (opening to the right); the stem tip lifts up over 3 frames."""
    img = canvas(72, 48)
    body, _ = pot_body()
    img.alpha_composite(body.transpose(Image.ROTATE_270).crop((0, 0, 72, 40)), (0, 8))
    ex, ey, _, _ = tube(img, 25, 27.5, 0, 0, 14 - 3 * frame, lambda u: 0.9,
                        lambda u, s, lat: "G" if s > -0.2 else "e")
    sprout(img, ex, ey, 0, (0, -50, -95)[frame], 12 + 3 * frame, 2)
    return img


# ------------------------------------------------------------ single bananas (32x24)
def single(turn, a0, L=26, rmax=3.6, dots=False):
    img = canvas(32, 24)
    # centre the arc in the canvas: shift by the arc's own bbox
    _, _, _, pts = tube(canvas(200, 200), 100, 100, a0, turn, L, lambda u: 0, None, None)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    ox, oy = 16 - (min(xs) + max(xs)) / 2, 9 - (min(ys) + max(ys)) / 2
    x0, y0 = 100 + ox, 100 + oy
    if dots:
        p = img.load()
        _, _, _, pts = tube(canvas(32, 24), x0, y0, a0, turn, L, lambda u: 0, None, None)
        for i in range(len(pts) - 1):
            cx, cy, a, u = pts[i]
            nx, ny = pts[i + 1][0] - cx, pts[i + 1][1] - cy
            # convex side = away from the turn direction
            sgn = 1 if turn < 0 else -1
            ox_, oy_ = -ny * sgn, nx * sgn
            m = math.hypot(ox_, oy_) or 1
            off = fruit_prof(rmax)(u) + 2.5
            if i % 12 == 0 and 0.1 < u < 0.95:
                qx, qy = int(cx + ox_ / m * off), int(cy + oy_ / m * off)
                for kx, ky in ((qx, qy), (qx + 1, qy)):  # 2x1 dash
                    if 0 <= kx < 32 and 0 <= ky < 24:
                        p[kx, ky] = rgba("y")
        return img
    fruit(img, x0, y0, a0, turn, L, rmax, ("y", "Y", "o"))
    return img


# ------------------------------------------------------------ icons
def arrow(up=True):
    rows = [
        "...KK...",
        "..KyyK..",
        ".KyyyyK.",
        "KyyyyyyK",
        "KKKyyKKK",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "..KyyK..",
        "..KKKK..",
    ]
    return from_ascii(rows if up else rows[::-1])


def gravity_icon():
    """16x20 grey down arrow (w body, g shade) - grey so it never reads as the yellow highlight."""
    return from_ascii([
        "....KKKKKKKK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "....KwwwwwgK....",
        "KKKKKwwwwwgKKKKK",
        "KwwwwwwwwwwwwwgK",
        ".KwwwwwwwwwwwgK.",
        "..KwwwwwwwwwgK..",
        "...KwwwwwwwgK...",
        "....KwwwwwgK....",
        ".....KwwwgK.....",
        "......KwgK......",
        ".......KK.......",
        "................",
        "................",
    ])


def zoom_frame():
    """104x124 close-up window: K/W/K border around a c interior."""
    img = canvas(104, 124, fill="K")
    d = ImageDraw.Draw(img)
    d.rectangle([1, 1, 102, 122], fill=rgba("W"))
    d.rectangle([3, 3, 100, 120], fill=rgba("K"))
    d.rectangle([4, 4, 99, 119], fill=rgba("c"))
    return img


if __name__ == "__main__":
    bunch_g, tips = bunch(("G", "G", "e"))
    bunch_y, _ = bunch(("y", "Y", "o"))
    grows = {f"grow_{s}.png": grow(s) for s in (1, 2, 3, 4)}
    out = {
        "bg_sky.png": bg_sky(), "bg_field.png": bg_field(), "bg_room.png": bg_room(),
        **{f"plant_{i}.png": plant(i) for i in range(4)},
        "bunch_hanging.png": bunch_g, "bunch_ripe.png": bunch_y, "tip_ring.png": tip_ring(),
        "bud_closed.png": bud_frame(False), "bud_open.png": bud_frame(True),
        **{k: v[0] for k, v in grows.items()},
        "pot_1.png": pot(4, 0, 1), "pot_2.png": pot(13, 0, 1), "pot_3.png": pot(24, 0, 2),
        "pot_roots_1.png": pot(24, 1, 2), "pot_roots_2.png": pot(24, 2, 2),
        **{f"pot_side_{i}.png": pot_side(i) for i in range(3)},
        "banana.png": single(-100, 50), "banana_dots.png": single(-100, 50, dots=True),
        "variety_1.png": single(-100, 50), "variety_2.png": single(-50, 25), "variety_3.png": single(-12, 6),
        "arrow_up.png": arrow(True), "arrow_down.png": arrow(False), "gravity_icon.png": gravity_icon(),
        "zoom_frame.png": zoom_frame(),
    }
    out["fruit_green.png"] = canvas(10, 30)  # young straight fruit, tip down
    fruit(out["fruit_green.png"], 5, 2, 90, 0, 26, 2.6, ("G", "G", "e"))

    # crossfade sets must share one canvas size
    for group in (["plant_0", "plant_1", "plant_2", "plant_3"], ["bud_closed", "bud_open"], list(k[:-4] for k in grows),
                  ["pot_1", "pot_2", "pot_3", "pot_roots_1", "pot_roots_2"], ["pot_side_0", "pot_side_1", "pot_side_2"],
                  ["banana", "banana_dots", "variety_1", "variety_2", "variety_3"]):
        assert len({out[g + ".png"].size for g in group}) == 1, group
    # growth: tip below the attach point (y=20) at stage 1, above it at stage 4; tip direction turns down -> up
    ty = [grows[f"grow_{s}.png"][1][1][1] for s in (1, 2, 3, 4)]
    assert ty[0] > 20 > ty[3] > 0 and ty[3] < ty[2], ty
    assert [STAGE[s][0] + STAGE[s][1] for s in (1, 2, 3, 4)] == [76, 20, -40, -85]
    allowed = {rgba(v)[:3] for v in PAL.values()}
    for name, img in out.items():
        if name.startswith("bg_"):
            assert img.size == (W, H), name
        cols = img.getcolors(1 << 16)
        bad = {c[:3] for _, c in cols if c[3] and c[:3] not in allowed}
        assert not bad, (name, bad)  # PAL keys only
        assert {c[3] for _, c in cols} <= {0, 255}, name  # no AA / translucency
        save(img, A / name)
    print("wrote", len(out), "files:", ", ".join(f"{n}{out[n].size}" for n in out))
    print("TIP bunch_hanging (tier,x,y):", [(i, round(x), round(y)) for i, t in enumerate(tips) for x, y in t])
    print("TIP grow (stage: right tip y):", ty)
