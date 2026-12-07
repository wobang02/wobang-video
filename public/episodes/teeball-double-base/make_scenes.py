"""Generates scenes.json for teeball-double-base. Run: python public/episodes/teeball-double-base/make_scenes.py

Geometry (designer notes, art.py):
- bg_diamond: home (135,262), 2B (135,110), 3B (59,186), 1B corner (211,186); 1B foul line x+y=396~397
  (right/below = foul). Bases are separate sprites: home (135,257), 2B (135,112), 3B (66,185),
  1B white/inside (204,185), 1B red/outside (212,192), tee (135,240).
- bg_first (1B close-up, home below): foul line x=134-135 (left fair, right foul).
  base_w_big (116,172) inside, base_r_big (153,172) outside - never move these.
Roles: runner = blue helmet team (runner*), first baseman = green team (fielder*), Nuri = narrator/observer.
Twist zooms the diamond into 1B, answer zooms back out: diamond objects are pinned through "views"."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIAMOND, FIRST = "assets/bg_diamond.png", "assets/bg_first.png"
BLIP, DING = "brand/audio/blip.wav", "brand/audio/ding.wav"
QUESTION = "brand/icon_question.png"

# diamond-local sprite positions (bg_diamond canvas pixels)
D_BASES = [("home", 135, 257), ("base_w", 135, 112), ("base_w", 66, 185), ("base_w", 204, 185), ("base_r", 212, 192)]
D_FIRST = (208, 188.5)          # midpoint of the two 1B bases: zoom pivot
ZOOM_C = (116, 172)             # pivot on screen when zoomed: keeps the scaled bg covering 270x480 and the batter's box off-screen at s=2
W_BIG, R_BIG = (116, 172), (153, 172)


def A(n):
    return f"assets/{n}.png"


def k(line, off, **v):
    return {"line": line, "off": round(off, 3), **v}


def spr(src, **kw):
    return {"type": "sprite", "src": src, **kw}


def txt(text, size=9, color="W", **kw):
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


def drop(line, off):
    """Base falls onto the field: big+transparent -> scale 1."""
    return [k(line, off, opacity=0, scale=3), k(line, off + 0.18, opacity=1, scale=1)]


def label(plate, text, x, y, keys, color="W", size=9):
    """Dark plate + pixel text sharing the same visibility keys."""
    return [spr(A(plate), x=x, y=y, keys=[dict(q) for q in keys]),
            txt(text, size, color, x=x, y=y, keys=[dict(q) for q in keys])]


def move(line, pts):
    """pts: [(off, x, y), ...] on one line."""
    return [k(line, o, x=x, y=y) for o, x, y in pts]


def view_keys(view, px, py):
    """Diamond-local point (px,py) under camera keys view=[(when, s), ...] (pivot D_FIRST -> ZOOM_C at s>1)."""
    out = []
    for when, s in view:
        t = (s - 1) / 2  # s=1: identity, s=3: pivot at ZOOM_C (linear in s, so the pivot glides straight)
        # screen = O(s) + s*(p - centre), with O chosen so D_FIRST maps to lerp(D_FIRST, ZOOM_C, t)
        ox = D_FIRST[0] + t * (ZOOM_C[0] - D_FIRST[0]) - s * (D_FIRST[0] - 135)
        oy = D_FIRST[1] + t * (ZOOM_C[1] - D_FIRST[1]) - s * (D_FIRST[1] - 240)
        out.append({**when, "x": round(ox + s * (px - 135), 2), "y": round(oy + s * (py - 240), 2), "scale": s})
    return out


def diamond(view, extra=lambda name: []):
    """bg_diamond sprite + its bases, all following the same camera keys."""
    objs = [spr(DIAMOND, keys=view_keys(view, 135, 240) + extra("bg"))]
    for n, x, y in D_BASES:
        objs.append(spr(A(n), keys=view_keys(view, x, y) + extra(n)))
    return objs


NURI = (40, 258)

# ------------------------------------------------------------------ hook
hook = {
    "bg": DIAMOND,
    "objects": [
        spr(A("home"), x=135, y=257),
        spr(A("tee"), x=135, y=240),
        spr(A("base_w"), x=135, y=112, keys=drop(0, 0.15)),
        spr(A("base_w"), x=66, y=185, keys=drop(0, 0.5)),
        spr(A("base_w"), x=204, y=185, keys=drop(0, 0.85)),
        spr(A("base_r"), x=212, y=192, keys=drop(0, 1.15)),
        hero("idle", *NURI),
        spr(QUESTION, x=NURI[0], y=212, loop="float",
            keys=[k(0, 1.7, scale=0), k(0, 1.9, scale=3), k(0, 2.0, scale=2)]),
    ],
}

# ------------------------------------------------------------------ basics
# line0 "...루는 일, 이, 삼루죠." -> 1루/2루/3루 labels; line1 "홈 베이스 빼고 ... 네 장" -> grey home + chips 1..4
B1 = (1, -0.2)
chip_pos = [(190, 170, "1"), (230, 208, "2"), (135, 95, "3"), (66, 168, "4")]  # 1B white, 1B red, 2B, 3B
basics_objs = [
    spr(A("tee"), x=135, y=240),
    spr(A("home"), x=135, y=257, keys=[k(1, 0.2, opacity=1), k(1, 0.6, opacity=0)]),
    spr(A("home_grey"), x=135, y=257, keys=vis((1, 0.2), fade=0.4)),
    spr(A("base_w"), x=135, y=112),
    spr(A("base_w"), x=66, y=185),
    spr(A("base_w"), x=204, y=185),
    spr(A("base_r"), x=212, y=192),
    *label("plate_s", "2루", 135, 90, vis((0, 2.9), B1)),
    *label("plate_s", "3루", 40, 162, vis((0, 3.3), B1)),
    *label("plate_s", "1루", 234, 166, vis((0, 2.5), B1)),
    *label("plate_m", "홈 제외", 135, 280, vis((1, 0.4))),
    *label("plate_l", "루 베이스 4장 + 홈 1장", 135, 62, vis((1, 2.7))),
    hero("idle", *NURI),
]
for i, (x, y, n) in enumerate(chip_pos):
    last = n == "4"
    ks = pop((1, 1.3 + 0.35 * i))
    basics_objs += [spr(A("chip_y" if last else "chip"), x=x, y=y, keys=ks),
                    txt(n, 10, "y" if last else "W", x=x, y=y + 1, keys=[dict(q) for q in ks])]
basics = {
    "bg": DIAMOND,
    "objects": basics_objs,
    "sfx": [{"src": DING, "line": 1, "off": 3.47, "volume": 0.22}],
}

# ------------------------------------------------------------------ twist
# line0 "1루에만 베이스가 두 장": zoom into 1B in integer steps, cut to the close-up; line1 white/red blink + '?'
ZOOM_IN = [(k(0, -0.3), 1), (k(0, 0.0), 2), (k(0, 0.25), 2), (k(0, 0.55), 3)]
ZIN_OUT = [k(0, 0.6, opacity=1), k(0, 0.9, opacity=0)]
# home plate would linger at the left edge while zoomed: fade it out during the first zoom step
twist_objs = diamond(ZOOM_IN, lambda n: [k(0, -0.3, opacity=1), k(0, -0.1, opacity=0)] if n == "home"
                     else [dict(q) for q in ZIN_OUT])  # fades out onto the bg_first scene bg


def blink_scale(line, off):
    return [k(line, off, scale=1), k(line, off + 0.15, scale=1.25), k(line, off + 0.3, scale=1),
            k(line, off + 0.45, scale=1.25), k(line, off + 0.6, scale=1)]


twist_objs += [
    spr(A("base_w_big"), x=W_BIG[0], y=W_BIG[1], keys=vis((0, 0.6), fade=0.3) + blink_scale(1, 0.1)),
    spr(A("base_r_big"), x=R_BIG[0], y=R_BIG[1], keys=vis((0, 0.6), fade=0.3) + blink_scale(1, 0.9)),
    *label("plate_m", "1루 = 2장", 135, 92, pop((0, 1.0))),
    hero("idle", 50, 262, keys=vis((0, 0.9))),
    spr(QUESTION, x=135, y=128, loop="float",
        keys=[k(1, 2.0, scale=0), k(1, 2.2, scale=4), k(1, 2.35, scale=3),
              k(1, 3.37, scale=3), k(1, 3.47, scale=4), k(1, 3.6, scale=3)]),
]
twist = {
    "bg": FIRST,
    "objects": twist_objs,
    "sfx": [{"src": BLIP, "line": 1, "off": 3.37, "volume": 0.2}],
}

# ------------------------------------------------------------------ explain (bg_first)
SINGLE = (2, 0.0)  # ③ switches to a one-base field
F_ON_W = (114, 150)   # fielder standing on the white base
R_ON_R = (155, 158)   # runner standing on the red base
explain_objs = [
    # bases
    spr(A("base_r_big"), x=R_BIG[0], y=R_BIG[1],
        # stays at its outside spot; ③④ (one base) hide it, ⑤ pops it back next to the white one
        keys=[k(2, 0.0, opacity=1), k(2, 0.3, opacity=0, scale=1),
              k(4, 0.9, opacity=0, scale=0.3), k(4, 1.05, opacity=1, scale=1.2), k(4, 1.25, scale=1),
              k(4, 2.94, scale=1), k(4, 3.04, scale=1.15), k(4, 3.2, scale=1)]),
    spr(A("base_w_big"), x=W_BIG[0], y=W_BIG[1],
        keys=[k(4, 0.9, scale=1), k(4, 1.0, scale=1.15), k(4, 1.2, scale=1),
              k(4, 2.94, scale=1), k(4, 3.04, scale=1.15), k(4, 3.2, scale=1)]),
    # side labels
    *label("plate_m", "안쪽 (페어)", 68, 78, vis((0, 0.5), SINGLE)),
    *label("plate_m", "바깥 (파울)", 202, 78, vis((1, 0.5), SINGLE)),
    # ① fielder walks onto the white base, raises the glove on "수비용"
    spr(A("fielder"), scale=2, keys=[k(0, 0.6, x=30, y=F_ON_W[1], opacity=0), k(0, 0.8, opacity=1),
                                     k(0, 1.8, x=F_ON_W[0]), k(0, 2.3, opacity=1), k(0, 2.34, opacity=0)]),
    spr(A("fielder_reach"), x=F_ON_W[0], y=F_ON_W[1], scale=2, keys=cut((0, 2.3), SINGLE)),
    *label("plate_m", "수비용", 98, 214, pop((0, 2.4), SINGLE)),
    # ball arrives in the glove with the "bat" blip
    spr(A("ball_base"), keys=[k(0, 3.2, x=20, y=110, opacity=0), k(0, 3.3, opacity=1),
                              k(0, 3.9, x=F_ON_W[0] + 14, y=F_ON_W[1] - 18), k(1, 0.0, opacity=1),
                              k(1, 0.3, opacity=0)]),
    # ② runner comes up from home to the red base
    spr(A("runner_back"), loop="bob", scale=2,
        keys=[k(1, -0.2, x=R_ON_R[0], y=272, opacity=0), k(1, -0.1, opacity=1), k(1, 1.6, y=R_ON_R[1]),
              k(1, 1.62, opacity=1), k(1, 1.66, opacity=0)]),
    spr(A("runner"), x=R_ON_R[0], y=R_ON_R[1], scale=2, keys=cut((1, 1.62), SINGLE)),
    *label("plate_m", "타자 주자용", 174, 214, pop((1, 2.0), SINGLE)),
    # ③ one base only: both head for the same spot
    *label("plate_l", "베이스가 1장이면?", 135, 78, pop((2, 0.3), (4, 0.2))),
    spr(A("fielder_reach"), scale=2,
        keys=vis((2, 0.4), (4, 0.3)) + move(2, [(0.4, 40, 160), (3.2, 74, 158)]) + move(3, [(0.4, 74, 158), (3.0, 100, 156)])),
    spr(A("runner_back"), scale=2,
        keys=vis((2, 0.4), (4, 0.3)) + move(2, [(0.4, 116, 272), (3.2, 116, 240)]) + move(3, [(0.4, 116, 240), (3.0, 126, 204)])),
    {"type": "line", "x1": 86, "y1": 172, "x2": 100, "y2": 172, "color": "y",
     "keys": [k(2, 1.6, p=0), k(2, 2.3, p=1), k(3, 0.2, opacity=1), k(3, 0.5, opacity=0)]},
    {"type": "line", "x1": 116, "y1": 212, "x2": 116, "y2": 192, "color": "y",
     "keys": [k(2, 1.8, p=0), k(2, 2.5, p=1), k(3, 0.2, opacity=1), k(3, 0.5, opacity=0)]},
    # ④ ball to the glove, freeze, '!' (no fall, no injury)
    spr(A("ball_base"), keys=[k(3, 0.2, x=20, y=100, opacity=0), k(3, 0.3, opacity=1),
                              k(3, 1.0, x=108, y=134), k(4, 0.2, opacity=1), k(4, 0.3, opacity=0)]),
    spr(A("bang"), x=114, y=172, keys=pop((3, 3.87), (4, 0.3), big=2)),
    # ⑤ split: each steps to its own base
    spr(A("fielder_reach"), x=50, y=165, scale=2, keys=vis((4, 1.4))),
    spr(A("runner_back"), x=R_BIG[0], y=262, scale=2, keys=vis((4, 1.4))),
    spr(A("arrow_dot_r"), x=84, y=172, keys=vis((4, 1.8))),
    spr(A("arrow_dot_u"), x=R_BIG[0], y=212, keys=vis((4, 1.9))),
    *label("plate_y", "밟는 곳을 둘로!", 135, 78, pop((4, 1.4))),
]
explain = {
    "bg": FIRST,
    "objects": explain_objs,
    "sfx": [{"src": BLIP, "line": 0, "off": 3.9, "volume": 0.22},
            {"src": BLIP, "line": 3, "off": 3.87, "volume": 0.22},
            {"src": BLIP, "line": 3, "off": 3.97, "volume": 0.22},
            {"src": BLIP, "line": 4, "off": 2.94, "volume": 0.2}],
}

# ------------------------------------------------------------------ answer
# ① both step on their own base at once, thumbs up; ② zoom out to the diamond + softball/baseball icons
OUT = (1, 0.0)
ZOOM_OUT = [(k(1, 0.05), 3), (k(1, 0.45), 2), (k(1, 0.6), 2), (k(1, 0.95), 1)]
ans_objs = [
    spr(A("base_r_big"), x=R_BIG[0], y=R_BIG[1]),
    spr(A("base_w_big"), x=W_BIG[0], y=W_BIG[1]),
    spr(A("runner_back"), loop="bob", scale=2,
        keys=[k(0, 0.2, x=R_ON_R[0], y=272, opacity=0), k(0, 0.3, opacity=1), k(0, 1.8, y=R_ON_R[1]),
              k(0, 1.82, opacity=1), k(0, 1.86, opacity=0)]),
    spr(A("runner"), x=R_ON_R[0], y=R_ON_R[1], scale=2, keys=cut((0, 1.82), (0, 4.42))),
    spr(A("runner_thumb_l"), x=R_ON_R[0], y=R_ON_R[1], scale=2, keys=cut((0, 4.42))),
    spr(A("fielder"), scale=2, keys=[k(0, 0.2, x=30, y=F_ON_W[1], opacity=0), k(0, 0.4, opacity=1),
                                     k(0, 1.8, x=F_ON_W[0]), k(0, 4.42, opacity=1), k(0, 4.46, opacity=0)]),
    spr(A("fielder_thumb"), x=F_ON_W[0], y=F_ON_W[1], scale=2, keys=cut((0, 4.42))),
    *label("plate_m", "주자 = 빨강", 186, 214, pop((0, 0.9))),
    *label("plate_m", "수비 = 흰색", 84, 214, pop((0, 2.6))),
]
# ② zoom-out covers everything above
ans_objs += diamond(ZOOM_OUT, lambda n: [k(1, 0.0, opacity=0), k(1, 0.15, opacity=1)])
grp = [("ball_soft", "소프트볼", 42), ("ball_base", "야구", 228)]
for ball, name, x in grp:
    ans_objs += [
        *label("plate_s", name, x, 66, vis((1, 1.4 if x < 135 else 2.0)), size=8),
        spr(A(ball), x=x, y=90, keys=pop((1, 1.4 if x < 135 else 2.0), big=2)),
        spr(A("double_icon"), x=x, y=118, keys=pop((1, 1.6 if x < 135 else 2.2), big=2)),
    ]
ans_objs += [
    *label("plate_l", "이중 베이스, 점점 퍼지는 중", 135, 284, pop((1, 2.6)), size=8),
    hero("cheer", *NURI, loop="bob", keys=vis((1, 1.0))),
]
answer = {
    "bg": FIRST,
    "objects": ans_objs,
    "sfx": [{"src": BLIP, "line": 0, "off": 4.42, "volume": 0.2},
            {"src": DING, "line": 1, "off": 4.17, "volume": 0.22}],
}

scenes = {"hook": hook, "basics": basics, "twist": twist, "explain": explain, "answer": answer,
          "ending": {"bg": DIAMOND, "objects": []}}
for s in scenes.values():
    for o in s["objects"]:
        o["keys"] = sorted(o.get("keys", []), key=lambda q: (q["line"], q["off"]))  # all keys are line-based
        assert o["type"] not in ("sprite",) or o["src"].startswith(("assets/", "brand/")), o
        assert o["type"] != "sprite" or o["src"].startswith("brand/") or (HERE / o["src"]).exists(), o["src"]
(HERE / "scenes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes.json:", {n: len(s["objects"]) for n, s in scenes.items()})
