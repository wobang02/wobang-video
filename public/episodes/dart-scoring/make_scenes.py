"""Generates scenes.json for dart-scoring. Run: python public/episodes/dart-scoring/make_scenes.py

Board geometry (art.py): board.png and every hl_*.png share a 185x185 canvas centred on pixel (92,92),
so they line up at the same x,y,scale. Anything pinned to the board is placed in board-local pixels
(dx, dy) and follows the board through "views" (camera keys: centre + scale)."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]
NUM_R = 81
WALL = "assets/bg_wall.png"
BLIP, DING = "brand/audio/blip.wav", "brand/audio/ding.wav"


def A(n):
    return f"assets/{n}.png"


def k(line, off, **v):
    return {"line": line, "off": round(off, 3), **v}


def kt(t, **v):
    return {"t": t, **v}


def polar(r, num):
    a = math.radians(18 * ORDER.index(num))
    return r * math.sin(a), -r * math.cos(a)


def on_board(view, dx, dy, base=1.0):
    """Keys placing a board-local point under a view: [(key_fn_kwargs, cx, cy, s), ...]."""
    out = []
    for when, cx, cy, s in view:
        out.append({**when, "x": round(cx + s * dx, 2), "y": round(cy + s * dy, 2), "scale": round(base * s, 3)})
    return out


def pinned(view, obj, dx=0, dy=0, keys=()):
    """obj (sprite/text) pinned to board-local (dx,dy); extra keys must not set x/y/scale."""
    base = obj.pop("scale", 1)
    if len(view) == 1:
        _, cx, cy, s = view[0]
        obj.update(x=round(cx + s * dx, 2), y=round(cy + s * dy, 2), scale=base * s, keys=list(keys))
    else:
        obj.update(keys=on_board(view, dx, dy, base) + list(keys))
    return obj


def spr(src, **kw):
    return {"type": "sprite", "src": src, **kw}


def txt(text, size=11, color="W", **kw):
    return {"type": "text", "text": text, "size": size, "color": color, **kw}


def hero(pose, x, y, scale=2, keys=(), **kw):
    return {"type": "hero", "pose": pose, "x": x, "y": y, "scale": scale, "keys": list(keys), **kw}


def vis(a, b=None, fade=0.2):
    ks = [k(*a, opacity=0), k(a[0], a[1] + fade, opacity=1)]
    if b:
        ks += [k(*b, opacity=1), k(b[0], b[1] + fade, opacity=0)]
    return ks


def cut(a, b=None):
    return vis(a, b, fade=0.04)


def pop(a, b=None, big=1.0):
    ks = [k(*a, opacity=0, scale=0.5 * big), k(a[0], a[1] + 0.15, opacity=1, scale=1.2 * big),
          k(a[0], a[1] + 0.3, scale=big)]
    if b:
        ks += [k(*b, opacity=1), k(b[0], b[1] + 0.2, opacity=0)]
    return ks


def blink(line, off, until=None, hold=0.55):
    """Highlight overlay: blink 3 times, hold dimmer, fade out at `until`=(line, off)."""
    ks = [k(line, off - 0.01, opacity=0)]
    for i, o in enumerate((1, 0.15, 1, 0.15, 1)):
        ks.append(k(line, off + 0.04 + 0.22 * i, opacity=o))
    ks.append(k(line, off + 1.4, opacity=hold))
    if until:
        ks += [k(*until, opacity=hold), k(until[0], until[1] + 0.25, opacity=0)]
    return ks


def board_set(view, show_at=None):
    """Board + number labels. Labels that the first view puts under the HUD (y < 52) stay hidden
    until show_at=(line, off)."""
    objs = [pinned(view, spr(A("board")))]
    _, cx, cy, s = view[0]
    for n in ORDER:
        dx, dy = polar(NUM_R, n)
        keys = vis(show_at) if show_at and cy + s * dy < 52 else []
        objs.append(pinned(view, txt(str(n), size=9, color="W"), dx, dy, keys))
    return objs


def dart_flight(tip_from, tip_to, scale, t0, t1, line, hide=False):
    """dart_side (tip = centre + 14px along its axis) flying from tip_from to tip_to between offs t0..t1."""
    ux, uy = tip_to[0] - tip_from[0], tip_to[1] - tip_from[1]
    d = math.hypot(ux, uy)
    ux, uy = ux / d, uy / d
    rot = round(math.degrees(math.atan2(uy, ux)), 1)
    c = lambda p: (round(p[0] - 14 * scale * ux, 1), round(p[1] - 14 * scale * uy, 1))
    (x0, y0), (x1, y1) = c(tip_from), c(tip_to)
    ks = [k(line, t0 - 0.04, x=x0, y=y0, opacity=0), k(line, t0, opacity=1), k(line, t1, x=x1, y=y1)]
    if hide:  # swapped for dart_stuck on impact
        ks += [k(line, t1 - 0.04, opacity=1), k(line, t1, opacity=0)]
    return spr(A("dart_side"), scale=scale, rot=rot, keys=ks)


# ------------------------------------------------------------------ hook (0~3.8s)
FULL = [({"t": 0}, 135, 150, 1)]
bull = (135, 150)
u = (bull[0] - 52, bull[1] - 240)
ul = math.hypot(*u)
freeze_tip = (round(bull[0] - 24 * u[0] / ul, 1), round(bull[1] - 24 * u[1] / ul, 1))
hook = {
    "bg": WALL,
    "objects": board_set(FULL) + [
        hero("idle", 34, 254),
        dart_flight((52, 240), freeze_tip, 2, 0.25, 1.05, 0),
        spr("brand/icon_question.png", x=135, y=124, loop="twinkle",
            keys=[k(0, 1.1, scale=0, opacity=1), k(0, 1.3, scale=4), k(0, 1.45, scale=3)]),
    ],
}

# ------------------------------------------------------------------ basics
LEFT = (96, 160)
B_VIEW = [(k(1, -0.75), 135, 150, 1), (k(1, -0.25), LEFT[0], LEFT[1], 1)]
sweep = []
for i, n in enumerate(ORDER):
    t = 0.45 + 0.12 * i
    sweep.append(pinned(B_VIEW, spr(A(f"hl_num{n}")),
                        keys=[k(0, t - 0.01, opacity=0), k(0, t + 0.06, opacity=1), k(0, t + 0.35, opacity=1),
                              k(0, t + 0.55, opacity=0)]))
# all 20 flash together once the sweep finishes
sweep_all = [pinned(B_VIEW, spr(A(f"hl_num{n}")),
                    keys=[k(0, 3.0, opacity=0), k(0, 3.15, opacity=0.8), k(0, 3.6, opacity=0)]) for n in ORDER]
basics_board = board_set(B_VIEW)
basics = {
    "bg": WALL,
    "objects": basics_board[:1] + sweep + sweep_all + basics_board[1:] + [
        spr(A("chalkboard"), x=228, y=112, keys=pop((1, -0.2))),
        txt("×2", 16, "y", x=212, y=120, keys=pop((1, -0.15))),
        txt("×3", 16, "y", x=245, y=120, keys=pop((1, 0.05))),
        hero("idle", 228, 254, keys=[k(1, -0.2, y=254), k(1, 0.0, y=248), k(1, 0.2, y=254)]),
    ],
    "sfx": [{"src": BLIP, "line": 1, "off": -0.2, "volume": 0.2}],
}

# ------------------------------------------------------------------ twist
Z = (135, 165, 2)
T_VIEW = [({"t": 0}, *Z), (k(1, -0.9), *Z), (k(1, -0.3), 135, 150, 1)]
twist = {
    "bg": WALL,
    "objects": board_set(T_VIEW, show_at=(1, -0.5)) + [
        pinned(T_VIEW, spr(A("hl_bull50")), keys=[k(0, -0.01, opacity=0), k(0, 0.03, opacity=1), k(0, 0.6, opacity=0)]),
        pinned(T_VIEW, spr(A("dart_stuck")), keys=cut((0, 0.0))),
        spr(A("chalkboard"), x=222, y=96, keys=pop((0, 0.15), (1, -0.9))),
        txt("불스아이", 11, "W", x=222, y=94, keys=vis((0, 0.25), (1, -0.9))),
        txt("50점", 16, "y", x=222, y=110, keys=pop((0, 0.3), (1, -0.9))),
        hero("idle", 34, 254, keys=[k(0, 1.2, y=254), k(0, 1.4, y=258), k(0, 1.6, y=254),
                                    k(0, 1.8, y=258), k(0, 2.0, y=254)]),
    ] + [
        spr("brand/icon_question.png", x=x, y=y, loop="float",
            keys=[k(1, o, scale=0, opacity=1), k(1, o + 0.15, scale=3), k(1, o + 0.3, scale=2)])
        for (x, y, o) in ((108, 98, -0.2), (135, 88, -0.05), (162, 98, 0.1))
    ],
    "sfx": [{"src": BLIP, "line": 0, "off": 0.0, "volume": 0.2},
            {"src": BLIP, "line": 1, "off": -0.2, "volume": 0.2}],
}

# ------------------------------------------------------------------ explain
E_VIEW = [({"t": 0}, LEFT[0], LEFT[1], 1)]
LX, LINE_X = 228, 190


def row(name, formula, y, line, off, target, end=None):
    seg = {"type": "line", "x1": LINE_X, "y1": y + 2, "x2": target[0], "y2": target[1]}
    draw = [k(line, off, p=0, opacity=1), k(line, off + 0.3, p=1)]
    objs = [  # dark 3px dashes under the 1px yellow ones keep the arrow visible over cream cells
        {**seg, "color": "K", "width": 3, "keys": draw},
        {**seg, "color": "y", "width": 1, "keys": draw},
        txt(name, 12, "y", x=LX, y=y, keys=pop((line, off))),
    ]
    if formula:
        objs.append(txt(formula, 11, "W", x=LX, y=y + 15, keys=vis((line, off + 0.25))))
    return objs


B = lambda dx, dy: (LEFT[0] + dx, LEFT[1] + dy)
explain = {
    "bg": WALL,
    "objects": board_set(E_VIEW)[:1] + [
        pinned(E_VIEW, spr(A("hl_single20")), keys=blink(0, 0.0, (1, -0.2))),
        pinned(E_VIEW, spr(A("hl_double20")), keys=blink(1, -0.1, (2, -0.2))),
        pinned(E_VIEW, spr(A("hl_triple20")), keys=blink(2, -0.1, (3, -0.2))),
        pinned(E_VIEW, spr(A("hl_bull25")), keys=blink(3, -0.1, (3, 2.3))),
        pinned(E_VIEW, spr(A("hl_bull50")), keys=blink(3, 2.4, (4, -0.2))),
        pinned(E_VIEW, spr(A("hl_sector20")), keys=blink(4, 0.0)),
        pinned(E_VIEW, spr(A("hl_sector1")), keys=blink(4, 0.9)),
        pinned(E_VIEW, spr(A("hl_sector5")), keys=blink(4, 0.9)),
    ] + board_set(E_VIEW)[1:]
    + row("싱글 ×1", "20×1=20", 64, 0, 0.6, B(6, -56))
    + row("더블 ×2", "20×2=40", 104, 1, -0.1, B(6, -70))
    + row("트리플 ×3", "20×3=60", 144, 2, -0.1, B(5, -43))
    + row("싱글 불 25", None, 198, 3, -0.1, B(5, 5))
    + row("더블 불 50", None, 216, 3, 2.4, B(0, 0))
    + [
        dart_flight((-20, 262), B(13, -55), 1, 3.1, 3.5, 4, hide=True),
        spr(A("dart_stuck"), x=B(13, -55)[0], y=B(13, -55)[1], keys=cut((4, 3.5))),
        txt("20 → 1", 14, "R", x=196, y=240,
            keys=[k(4, 3.52, opacity=0, y=230), k(4, 3.62, opacity=1), k(4, 3.8, y=242)]),
        hero("idle", 246, 254),
    ],
    "sfx": [{"src": BLIP, "line": 1, "off": -0.2, "volume": 0.2},
            {"src": BLIP, "line": 2, "off": -0.2, "volume": 0.2},
            {"src": BLIP, "line": 3, "off": -0.2, "volume": 0.2},
            {"src": BLIP, "line": 4, "off": -0.2, "volume": 0.2},
            {"src": BLIP, "line": 4, "off": 3.5, "volume": 0.25}],
}

# ------------------------------------------------------------------ answer: triple-20 close-up (scale 2)
A_VIEW = [({"t": 0}, 135, 230, 2)]
T20 = (0, -43)


def stuck(dx, dy, at, gone=None):
    ks = [k(at[0], at[1] - 0.04, opacity=0, scale=3), k(*at, opacity=1, scale=3), k(at[0], at[1] + 0.13, scale=2)]
    if gone:
        ks += [k(*gone, opacity=1), k(gone[0], gone[1] + 0.1, opacity=0)]
    return pinned(A_VIEW, spr(A("dart_stuck")), dx, dy) | {"keys": ks}


answer = {
    "bg": WALL,
    "objects": board_set(A_VIEW) + [
        pinned(A_VIEW, spr(A("hl_triple20")), keys=blink(0, 0.0, hold=0.7)),
        stuck(*T20, (0, 0.0), (1, -1.15)),
        txt("60", 32, "y", x=205, y=134, keys=pop((0, 0.05), (1, -1.15))),
        spr(A("chalkboard"), x=218, y=252),
        txt("불스아이", 11, "w", x=218, y=246, keys=vis((0, 0.6), (1, 0.8))),
        txt("50점", 14, "w", x=218, y=262, keys=vis((0, 0.6), (1, 0.8))),
        txt("60×3", 13, "W", x=218, y=244, keys=vis((1, 1.1))),
        txt("=180", 13, "y", x=218, y=261, keys=vis((1, 1.3))),
        stuck(-4, -42, (1, -0.8)),
        stuck(4, -43, (1, -0.45)),
        stuck(0, -44, (1, -0.2)),
        txt("180", 36, "y", x=205, y=134, keys=pop((1, 3.6))),
        hero("idle", 34, 254, keys=cut((0, -1), (1, 3.6))),
        hero("cheer", 34, 254, loop="bob", keys=cut((1, 3.6))),
    ],
    "sfx": [{"src": BLIP, "line": 0, "off": 0.0, "volume": 0.2},
            {"src": BLIP, "line": 1, "off": -0.8, "volume": 0.25},
            {"src": BLIP, "line": 1, "off": -0.45, "volume": 0.25},
            {"src": BLIP, "line": 1, "off": -0.2, "volume": 0.25},
            {"src": DING, "line": 1, "off": 3.6, "volume": 0.22}],
}

scenes = {"hook": hook, "basics": basics, "twist": twist, "explain": explain, "answer": answer,
          "ending": {"bg": WALL, "objects": []}}
for s in scenes.values():
    for o in s["objects"]:
        o.setdefault("keys", [])
        assert o["type"] != "sprite" or o["src"].startswith(("assets/", "brand/")), o
(HERE / "scenes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes.json:", {n: len(s["objects"]) for n, s in scenes.items()})
