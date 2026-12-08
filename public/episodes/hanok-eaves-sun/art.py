"""Episode art: 한옥에는 에어컨 없이도 시원해지는 비밀이 있다?  ->  assets/*.png (1x, brand palette).
Run: python public/episodes/hanok-eaves-sun/art.py

Full-canvas layers (270x480) share canvas coordinates, so place them at x=135, y=240.
Sun angles are geometric: summer 76 deg, winter 29 deg rays graze the eave tip corner (ETIP).
No numbers are drawn into any image; labels are engine text over the blank plates.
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
GY = 262   # ground surface row
GL = 126   # big hanok: stone base (기단) left edge
TAN = {"summer": math.tan(math.radians(76)), "winter": math.tan(math.radians(29))}
DARK = {"W": "w", "w": "g", "g": "d", "d": "K", "H": "h", "h": "K", "G": "e", "e": "d",
        "y": "o", "Y": "y", "c": "b", "b": "B", "B": "N", "N": "K", "K": "K", "o": "r"}
DARK_RGB = {rgba(k)[:3]: rgba(v)[:3] for k, v in DARK.items()}


def rect(px, x0, y0, x1, y1, key):
    c = rgba(key)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            px[x, y] = c


def darken(px, x, y):
    r = px[x, y]
    if r[3] and r[:3] in DARK_RGB:
        px[x, y] = DARK_RGB[r[:3]] + (r[3],)


# ------------------------------------------------------------------ backgrounds
def tree(img, x, bare):
    px = img.load()
    if bare:
        d = ImageDraw.Draw(img)
        rect(px, x - 1, GY - 26, x + 1, GY - 1, "h")
        rect(px, x, GY - 26, x, GY - 2, "H")
        for a, b in (((x, GY - 14), (x - 9, GY - 25)), ((x, GY - 18), (x + 8, GY - 30)), ((x, GY - 24), (x - 3, GY - 34)),
                     ((x - 5, GY - 19), (x - 10, GY - 19)), ((x + 4, GY - 22), (x + 10, GY - 22)), ((x, GY - 26), (x + 2, GY - 36))):
            d.line([a, b], fill=rgba("h"))
        for sx, sy in ((x - 9, GY - 26), (x + 8, GY - 31), (x - 3, GY - 35)):  # snow on twig tips
            px[sx, sy] = rgba("W")
    else:
        rect(px, x - 2, GY - 14, x + 1, GY - 1, "K")
        rect(px, x - 1, GY - 14, x, GY - 1, "H")
        disc(img, x, GY - 24, 10, "e", outline="K")
        disc(img, x - 2, GY - 26, 7, "G")
        px[x - 4, GY - 29] = px[x - 3, GY - 29] = rgba("c")


def bg(season):
    summer = season == "summer"
    img = vgradient(canvas(), "b" if summer else "c", "c" if summer else "W", 0, GY, bands=8)
    px = img.load()
    for x in range(W):  # low distant hills on the horizon
        h = 5 + int(4 * math.sin(x / 31) + 2 * math.sin(x / 11 + 1))
        for y in range(GY - h, GY):
            px[x, y] = rgba(("e" if y > GY - h else "K") if summer else ("w" if y > GY - h + 1 else "W"))
    rows = ["G"] * 4 + ["e"] * 8 if summer else ["W"] * 4 + ["w"] * 3 + ["g"] * 5
    for y in range(GY, H):
        k = rows[y - GY] if y - GY < len(rows) else ("H" if y < 300 else "h")
        for x in range(W):
            px[x, y] = rgba(k)
    rnd = random.Random(3)
    for _ in range(40):
        x, y = rnd.randrange(W), rnd.randrange(GY + 14, 296)
        px[x, y] = rgba("h")
    if summer:
        for x in range(4, 120, 9):  # grass tufts in the yard
            px[x, GY - 1] = rgba("G")
    tree(img, 18, bare=not summer)
    return img


def bg_split():
    img, w = bg("summer"), bg("winter")
    img.paste(w.crop((W // 2, 0, W, H)), (W // 2, 0))
    rect(img.load(), W // 2 - 1, 44, W // 2, 290, "K")
    return img


# ----------------------------------------------------------------------- hanok
def hanok(size, ox, gy, k=1.0, over=44, depth=144, mirror=False):
    """Section of a generic hanok, sun side on the left. Offsets are in big-house units, scaled by k.
    Returns body, eave (roof part left of the front post), roof (rest), info."""
    w, h = size
    body, eave, roof = canvas(w, h), canvas(w, h), canvas(w, h)
    bp, rp = body.load(), roof.load()
    X = lambda d: ox + round(k * d)
    Y = lambda d: gy + round(k * d)
    rid = X(depth)  # exclusive right end of the half section (ridge line)
    s = lambda d: max(1, round(k * d))

    # stone base 기단
    rect(bp, X(0), Y(-16), rid - 1, gy - 1, "w")
    for x in range(X(0), rid):
        bp[x, Y(-16)] = rgba("K")
        bp[x, Y(-16) + 1] = rgba("W")
        bp[x, Y(-8)] = rgba("g")
        bp[x, gy - 1] = rgba("g")
    for y in range(Y(-16), gy):
        bp[X(0), y] = rgba("K")
    st = s(12)
    for i, (ya, yb) in enumerate(((Y(-16) + 2, Y(-8) - 1), (Y(-8) + 1, gy - 2))):
        for x in range(X(0) + st // 2 * (i + 1), rid, st):
            for y in range(ya, yb + 1):
                bp[x, y] = rgba("g")
    # under-floor gap, floor
    rect(bp, X(10), Y(-21), rid - 1, Y(-16) - 1, "d")
    rect(bp, X(10), Y(-29), rid - 1, Y(-22), "H")
    for x in range(X(10), rid):
        bp[x, Y(-29)] = rgba("K")
        bp[x, Y(-22)] = rgba("K")
        bp[x, Y(-23)] = rgba("h")
    for y in range(Y(-29), Y(-22) + 1):
        bp[X(10), y] = rgba("K")
    # room interior (cut view) and its paper door
    rect(bp, X(50), Y(-82), rid - 1, Y(-30), "w")
    for x in range(X(50), rid):
        bp[x, Y(-57)] = rgba("H")
        bp[x, Y(-56)] = rgba("h")
    dx0, dx1 = X(46), max(X(50) - 1, X(46) + 2)
    rect(bp, dx0, Y(-82), dx1, Y(-30), "W")
    for y in range(Y(-82), Y(-29)):
        bp[dx0, y] = bp[dx1, y] = rgba("K")
    for y in range(Y(-82), Y(-30), s(5)):
        for x in range(dx0, dx1 + 1):
            bp[x, y] = rgba("K")
    # posts on foundation stones
    posts = [(14, 18)] + ([] if mirror else [(depth - 8, depth - 4)])
    for a, b in posts:
        x0, x1 = X(a), max(X(b) - 1, X(a) + 1)
        rect(bp, x0 - 1, Y(-21), x1 + 1, Y(-16) - 1, "g")
        for x in range(x0 - 1, x1 + 2):
            bp[x, Y(-21)] = rgba("K")
        rect(bp, x0, Y(-82), x1, Y(-30), "H")
        for y in range(Y(-82), Y(-29)):
            bp[x0, y] = bp[x1, y] = rgba("K")
            if x1 - x0 > 2:
                bp[x1 - 1, y] = rgba("h")
    # beam
    rect(bp, X(10), Y(-90), rid - 1, Y(-83), "H")
    for x in range(X(10), rid):
        bp[x, Y(-90)] = bp[x, Y(-83)] = rgba("K")
        bp[x, Y(-84)] = rgba("h")
    for y in range(Y(-90), Y(-82)):
        bp[X(10), y] = rgba("K")

    # roof: concave tile roof, flat near the tip, tip edge flares up
    tip = 14 - over
    yb_of, yt_of = {}, {}
    for x in range(X(tip), rid):
        d = (x - ox) / k - tip
        yb = gy + round(k * (-92 - 0.3 * d))
        yt = gy + round(k * (-100 - 0.25 * d - 0.0018 * d * d - max(0.0, 8 - d) * 0.6))
        yb_of[x], yt_of[x] = yb, yt
        for y in range(yt, yb + 1):
            j = y - yt
            key = "K" if (j == 0 or y == yb or x == X(tip)) else "H" if y == yb - 1 else \
                  ("d" if x % 4 == 0 else "g") if j <= 2 else "d"
            rp[x, y] = rgba(key)
        for y in range(yb + 1, Y(-90)):  # attic (공포/도리) between roof and beam
            if x >= X(14):
                bp[x, y] = rgba("K" if y == yb + 1 or (x - X(14)) % s(10) == 0 else "h")
    for x in range(X(depth - 14), rid):  # ridge cap 용마루
        for y in range(yt_of[x] - s(6), yt_of[x]):
            rp[x, y] = rgba("K" if y == yt_of[x] - s(6) or x == X(depth - 14) else "g" if y == yt_of[x] - s(6) + 1 else "d")
    # split roof: the part sticking out past the front post is the eave layer
    ep = eave.load()
    for y in range(h):
        for x in range(0, X(14)):
            if rp[x, y][3]:
                ep[x, y] = rp[x, y]
                rp[x, y] = (0, 0, 0, 0)
    if mirror:
        for lay in (body, eave, roof):
            p = lay.load()
            for y in range(h):
                for x in range(X(tip), rid):
                    p[2 * rid - 1 - x, y] = p[x, y]
    info = {"tip": (X(tip), yb_of[X(tip)]), "floor": Y(-29) + 1, "door_in": X(50), "base_left": X(0),
            "post": (X(14), max(X(18) - 1, X(14) + 1)), "ridge": rid, "ridge_top": min(yt_of.values()) - s(6)}
    return body, eave, roof, info


def lit(x, y, tip, tan):
    """True if pixel (x,y) is sunlit, i.e. below the ray grazing the eave tip's bottom-left corner."""
    tx, ty = tip
    return x + 0.5 <= tx or y + 0.5 >= ty + 1 + (x + 0.5 - tx) * tan


def hit_x(tip, tan, y):
    """x where the grazing ray reaches row y (top edge of that row)."""
    return tip[0] + (y - tip[1] - 1) / tan


def shade(body, tip, tan, ground=None, gy=GY):
    """Shadow overlay: body pixels (and ground rows) under the eave, recoloured one palette step darker."""
    out = canvas(body.width, body.height)
    op, bp = out.load(), body.load()
    for y in range(body.height):
        for x in range(body.width):
            if bp[x, y][3] and not lit(x, y, tip, tan):
                op[x, y] = bp[x, y]
                darken(op, x, y)
    if ground is not None:
        gp = ground.load()
        for y in range(gy, min(gy + 6, body.height)):
            for x in range(body.width):
                if not lit(x, y, tip, tan) and not bp[x, y][3]:
                    op[x, y] = gp[x, y]
                    darken(op, x, y)
    return out


def glow(layer):
    """1px brand-yellow ring around a layer (for the '처마' highlight)."""
    out = canvas(layer.width, layer.height)
    lp, op = layer.load(), out.load()
    for y in range(1, layer.height - 1):
        for x in range(1, layer.width - 1):
            if not lp[x, y][3] and any(lp[x + a, y + b][3] for a in (-1, 0, 1) for b in (-1, 0, 1)):
                op[x, y] = rgba("y")
    return out


def dotted(img, p0, p1, key="y", on=2, off=2, width=1):
    (x0, y0), (x1, y1) = p0, p1
    n = int(max(abs(x1 - x0), abs(y1 - y0)))
    px = img.load()
    for i in range(n + 1):
        if i % (on + off) < on:
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for w_ in range(width):
                if 0 <= x + w_ < img.width and 0 <= y < img.height:
                    px[x + w_, y] = rgba(key)


def mini(season, k=0.5, over=44, depth=70, margin=28):
    """Small whole hanok (mirrored section) with its season's shadow/sunlight and the grazing ray baked in."""
    half = round((depth + over - 14) * k)
    w = 2 * half + margin
    h = 2 * ((round(k * 230) + 4) // 2) + 2
    gy = h - 4
    ox = margin + round((over - 14) * k)
    body, eave, roof, inf = hanok((w, h), ox, gy, k, over, depth, mirror=True)
    tan, tip = TAN[season], inf["tip"]
    img = canvas(w, h)
    gpx = img.load()
    for y in range(gy, h):  # ground strip, matches the bg ground colours
        for x in range(w):
            gpx[x, y] = rgba(("G" if season == "summer" else "W") if y < gy + 4 else "e")
    ground = img.copy()
    for lay in (body, roof, eave):
        img.alpha_composite(lay)
    img.alpha_composite(shade(body, tip, tan, ground, gy))
    fl = inf["floor"]
    end = hit_x(tip, tan, fl)
    assert hit_x(tip, tan, gy) < inf["base_left"] if season == "summer" else end > inf["door_in"] + 4
    if season == "winter":
        rect(img.load(), inf["door_in"], fl, int(end) - 1, fl + 1, "y")
    top = (tip[0] - (tip[1] + 1) / tan, 0) if season == "summer" else (0, tip[1] + 1 - tip[0] * tan)
    bottom = (hit_x(tip, tan, gy), gy) if season == "summer" else (end, fl)
    dotted(img, top, (tip[0], tip[1] + 1))
    dotted(img, (tip[0], tip[1] + 1), bottom)
    return img, inf


def mini_plain(over):
    """96px-wide whole hanok, house centred, ground line = bottom row; only the eave length varies."""
    body, eave, roof, inf = hanok((200, 120), 100 - round(0.42 * 64), 120, 0.42, over, 64, mirror=True)
    img = canvas(200, 120)
    for lay in (body, roof, eave):
        img.alpha_composite(lay)
    top = img.getbbox()[1] // 2 * 2
    return img.crop((52, top, 148, 120))


# --------------------------------------------------------------------- sprites
def sun():
    img = canvas(18, 18)
    d = ImageDraw.Draw(img)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        d.line([9 + dx * 6, 9 + dy * 6, 9 + dx * 8, 9 + dy * 8], fill=rgba("y"))
    for dx, dy in ((-1, -1), (1, 1), (-1, 1), (1, -1)):
        d.line([9 + dx * 5, 9 + dy * 5, 9 + dx * 6, 9 + dy * 6], fill=rgba("y"))
    disc(img, 9, 9, 3, "y", outline="o")
    img.load()[8, 8] = rgba("Y")
    return img


def angle_arc(deg, r=20):
    """Arc from the left-pointing ground line up to `deg`; the vertex sits at the sprite centre (r, r)."""
    img = canvas(2 * r, 2 * r)
    px = img.load()
    for i in range(0, int(deg * 4) + 1):
        a = math.radians(i / 4)
        for rr, key in ((r - 1, "K"), (r - 2, "y"), (r - 3, "K")):
            x, y = round(r - rr * math.cos(a)), round(r - rr * math.sin(a))
            if key == "y" or not px[x, y][3]:
                px[x, y] = rgba(key)
    return img


def sun_path(noon, rise=(266, GY), step=6):
    """Dotted day path: parabola with its top at the noon sun position."""
    img = canvas()
    px = img.load()
    nx, ny = noon
    kk = (rise[1] - ny) / (rise[0] - nx) ** 2
    pts = [(x / 4, ny + kk * (x / 4 - nx) ** 2) for x in range(int(nx * 4), int(rise[0] * 4))]
    acc, last = 0.0, pts[0]
    for p in pts:
        acc += math.dist(p, last)
        last = p
        if acc >= step:
            acc = 0.0
            x, y = round(p[0]), round(p[1])
            if y < GY - 1:
                rect(px, x, y, x + 1, y + 1, "o")
    return img


def plate(w, h=18):
    img = canvas(w, h)
    px = img.load()
    rect(px, 0, 0, w - 1, h - 1, "K")
    rect(px, 1, 1, w - 2, h - 2, "W")
    rect(px, 2, 2, w - 3, h - 3, "K")
    return img


AIRCON = [
    "KKKKKKKKKKKKKKKKKKKKKKKKKKKK",
    "KWWWWWWWWWWWWWWWWWWWWWWWWWWK",
    "KWWWWWWWWWWWWWWWWWWWWWWWGWWK",
    "KWWWWWWWWWWWWWWWWWWWWWWWWWWK",
    "KWWWWWWWWWWWWWWWWWWWWWWWWWWK",
    "KwwwwwwwwwwwwwwwwwwwwwwwwwwK",
    "KwgggggggggggggggggggggggwwK",
    "KwwwwwwwwwwwwwwwwwwwwwwwwwwK",
    "K" + "g" * 26 + "K",
    "KKKKKKKKKKKKKKKKKKKKKKKKKKKK",
    "............................",
    "...cc......cc.......cc......",
    "....cc......cc.......cc.....",
    "...cc......cc.......cc......",
    "....cc......cc.......cc.....",
    "...cc......cc.......cc......",
]
XMARK = [
    "KKK........KKK",
    "KRRK......KRRK",
    "KRRRK....KRRRK",
    ".KRRRK..KRRRK.",
    "..KRRRKKRRRK..",
    "...KRRRRRRK...",
    "....KRRRRK....",
    "....KRRRRK....",
    "...KRRRRRRK...",
    "..KRRRKKRRRK..",
    ".KRRRK..KRRRK.",
    "KRRRK....KRRRK",
    "KRRK......KRRK",
    "KKK........KKK",
]
HAZE = [
    ".WW...WW...WW...",
    "W..W.W..W.W..W..",
    "....W....W....W.",
    "................",
    "..WW...WW...WW..",
    ".W..W.W..W.W..W.",
]
WIND = [
    "..WWWWWWWWWWWWW.....",
    ".W..............W...",
    "....WWWWWWWWWWWWWWW.",
    "..................W.",
    "WWWWWWWWWWWWW.......",
    "..............W.....",
]
TILE = ["YYYYYY", "yyyyyy"]   # one 6x2 sunlight tile on the room floor


def gray(img):
    m = {rgba(a)[:3]: rgba(b)[:3] for a, b in (("W", "w"), ("w", "g"), ("g", "d"), ("G", "g"), ("c", "g"))}
    p = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r = p[x, y]
            if r[3] and r[:3] in m:
                p[x, y] = m[r[:3]] + (r[3],)
    return img


if __name__ == "__main__":
    out = {}
    out["bg_summer.png"], out["bg_winter.png"], out["bg_split.png"] = bg("summer"), bg("winter"), bg_split()
    body, eave, roof, info = hanok((W, H), GL, GY)
    house = canvas()
    house.alpha_composite(body)
    house.alpha_composite(roof)
    out["hanok.png"], out["hanok_eave.png"], out["hanok_eave_glow.png"] = house, eave, glow(eave)
    for season in ("summer", "winter"):
        out[f"hanok_shade_{season}.png"] = shade(body, info["tip"], TAN[season], out[f"bg_{season}.png"])
    out["sunpatch_tile.png"] = from_ascii(TILE)
    out["hanok_mini_summer.png"], mi = mini("summer")
    out["hanok_mini_winter.png"], _ = mini("winter")  # same geometry as summer
    for name, ov in (("short", 12), ("mid", 34), ("long", 58)):
        out[f"hanok_s_{name}.png"] = mini_plain(ov)
    out["sun.png"] = sun()
    out["arc_76.png"], out["arc_29.png"] = angle_arc(76), angle_arc(29)
    V, R = (160, GY), 140  # basics/explain: observer vertex and sun distance
    noon = {s: (round(V[0] - R * math.cos(math.radians(a))), round(V[1] - R * math.sin(math.radians(a))))
            for s, a in (("summer", 76), ("winter", 29))}
    out["path_summer.png"], out["path_winter.png"] = sun_path(noon["summer"]), sun_path(noon["winter"])
    out["plate_s.png"], out["plate_m.png"], out["plate_l.png"] = plate(56), plate(96), plate(148)
    out["aircon.png"] = from_ascii(AIRCON)
    out["aircon_gray.png"] = gray(from_ascii(AIRCON))
    out["x_mark.png"], out["haze.png"], out["wind.png"] = from_ascii(XMARK), from_ascii(HAZE), from_ascii(WIND)
    for n, img in out.items():
        save(img, A / n)

    # geometry self-check + numbers for the animator
    tip, fl = info["tip"], info["floor"]
    s_ground = hit_x(tip, TAN["summer"], GY)
    w_floor = hit_x(tip, TAN["winter"], fl)
    assert s_ground < info["base_left"], "summer shadow edge must fall on the ground outside the base"
    assert w_floor > info["door_in"] + 6, "winter light must reach inside the room"
    tiles = int((w_floor - info["door_in"]) // 6)
    sun_s = (70, round(tip[1] + 1 - (tip[0] - 70) * TAN["summer"]))
    sun_w = (24, round(tip[1] + 1 - (tip[0] - 24) * TAN["winter"]))
    print("wrote", ", ".join(f"{n} {out[n].size}" for n in out))
    print("eave tip (bottom-left px)", tip, "ray corner", (tip[0], tip[1] + 1), "floor row", fl,
          "door inner x", info["door_in"], "base left", info["base_left"], "post", info["post"], "ridge top", info["ridge_top"])
    print(f"summer ray ground hit x={s_ground:.1f}; sun on ray {sun_s}")
    print(f"winter ray floor hit x={w_floor:.1f}; sun on ray {sun_w}; tiles {tiles} centers",
          [(info['door_in'] + 6 * i + 3, fl + 1) for i in range(tiles)])
    print("basics vertex", V, "noon", noon, "mini tip", mi["tip"], "mini floor", mi["floor"])
