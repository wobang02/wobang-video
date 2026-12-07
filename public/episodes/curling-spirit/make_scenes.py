"""Generates scenes.json for curling-spirit. Run: python public/episodes/curling-spirit/make_scenes.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def A(n):
    return f"assets/{n}.png"


def S(src, x, y, scale=1, keys=(), **kw):
    return {"type": "sprite", "src": src, "x": x, "y": y, "scale": scale, "keys": list(keys), **kw}


def T(text, x, y, size=11, color="W", keys=(), **kw):
    return {"type": "text", "text": text, "x": x, "y": y, "size": size, "color": color, "keys": list(keys), **kw}


def H(pose, x, y, scale=3, keys=(), **kw):
    return {"type": "hero", "pose": pose, "x": x, "y": y, "scale": scale, "keys": list(keys), **kw}


def k(line, off, **v):
    return {"line": line, "off": off, **v}


def vis(a, b=None, fade=0.25):
    """Fade in at a=(line, off); optionally fade out at b=(line, off)."""
    ks = [k(*a, opacity=0), k(a[0], a[1] + fade, opacity=1)]
    if b:
        ks += [k(*b, opacity=1), k(b[0], b[1] + fade, opacity=0)]
    return ks


def cut(a, b=None):
    """Hard cut in (and optionally out) - for pose swaps."""
    return vis(a, b, fade=0.05)


def pop(a, b=None, big=1):
    """Text/icon pops in with a scale bounce."""
    ks = [k(*a, opacity=0, scale=0.5 * big), k(a[0], a[1] + 0.3, opacity=1, scale=big)]
    if b:
        ks += [k(*b, opacity=1), k(b[0], b[1] + 0.25, opacity=0)]
    return ks


def lw(text, size=11):
    """Rough Galmuri11 width: hangul ~1em, others ~0.55em. Used to left-align page labels."""
    return sum(size if "가" <= c <= "힣" else size * 0.55 for c in text)


# ---------------------------------------------------------------- hook: book drops, cover opens a crack
hook = {"bg": A("bg_arena"), "objects": [
    S(A("book_closed"), 135, 140, 2, [k(0, -0.1, y=40, opacity=0), k(0, 0.0, opacity=1), k(0, 0.5, y=140),
                                        k(0, 1.6, opacity=1), k(0, 1.65, opacity=0)]),
    T("RULES", 136, 110, 11, "y", [k(0, -0.1, y=10, opacity=0), k(0, 0.0, opacity=1), k(0, 0.5, y=110),
                                   k(0, 1.6, opacity=1), k(0, 1.65, opacity=0)]),
    S(A("book_ajar"), 135, 142, 2, cut((0, 1.6))),
    H("idle", 50, 245),
    S("brand/icon_question.png", 50, 182, keys=[k(0, 1.8, scale=0), k(0, 2.1, scale=3), k(0, 2.3, scale=2)], loop="float"),
]}

# ---------------------------------------------------------------- basics: sportsmanship -> rule book page 1
out0 = (1, -0.3)
book = 1  # line index where the rule book opens
basics = {"bg": A("bg_arena"), "objects": [
    H("idle", 32, 245),
    S(A("trophy"), 120, 160, 3, pop((0, 0.1), out0, big=3)),
    S(A("handshake"), 205, 162, 3, pop((0, 0.4), out0, big=3)),
    T("스포츠맨십", 162, 100, 16, "y", pop((0, 0.3), out0)),
    # closed book grows, then swaps to the open spread
    S(A("book_closed"), 135, 130, 2, [k(book, 0.0, opacity=0, scale=1), k(book, 0.3, opacity=1, scale=2),
                                      k(book, 0.55, opacity=1), k(book, 0.6, opacity=0)]),
    S(A("book_open"), 135, 130, 2, [k(book, 0.55, opacity=0, scale=1.6), k(book, 0.6, opacity=1),
                                    k(book, 0.9, scale=2)]),
    T("컬링 정신", 83, 80, 14, "y", pop((book, 1.5))),
    S("brand/icon_spark.png", 50, 76, 2, vis((book, 2.0)), loop="twinkle"),
    S("brand/icon_spark.png", 120, 98, 2, vis((book, 2.15)), loop="twinkle"),
    S("brand/icon_spark.png", 64, 150, 2, vis((book, 2.3)), loop="twinkle"),
    T("1쪽", 83, 220, 11, "W", pop((book, 2.3))),
]}

# ---------------------------------------------------------------- twist / answer shared sheet layout (top view)
STONES = [S(A("stone_red"), 152, 118, 2), S(A("stone_yellow"), 182, 168, 2), S(A("stone_red"), 92, 178, 2)]
TARGET = (124, 156)              # yellow stone the broom brushes
BROOM_AT = (92, 124)             # rot -90: pad bottom-right touches the stone's upper-left
HOLDER_AT = (44, 102)             # team A sweeper holding the broom from the left


def twist_objects():
    tx, ty = TARGET
    bx, by = BROOM_AT
    hx, hy = HOLDER_AT
    nod = [k(0, 1.0 + 0.3 * i, y=y) for i, y in enumerate((150, 154, 150, 154, 150))]
    return STONES + [
        S(A("stone_yellow"), tx, ty, 2, [k(1, 1.1, x=tx, y=ty), k(1, 1.4, x=tx + 4, y=ty + 4)]),
        # line 0: both teams peer at the stones and nod
        S(A("player_a_crouch"), 72, 150, 2, [k(0, 0.6, y=150)] + nod[1:] + cut((0, 0), (1, 0.0))),
        S(A("player_b_crouch_l"), 210, 150, 2, [k(0, 0.6, y=150)] + nod[1:] + cut((0, 0), (1, 0.0))),
        T("대부분 경기: 선수가 판정", 135, 282, 12, "y", pop((0, 1.4), (1, 0.0)), font="sans"),
        # line 1: the others turn away; a sweeper's broom brushes a stone
        S(A("player_a_back"), 72, 226, 2, [k(1, 0.0, x=72, y=150), k(1, 0.5, y=226)] + cut((1, 0.0))),
        S(A("player_b_back"), 210, 226, 2, [k(1, 0.0, x=210, y=150), k(1, 0.5, y=226)] + cut((1, 0.0))),
        S(A("player_a_side"), hx, hy, 2, [k(1, 0.0, x=hx - 30, y=hy - 30), k(1, 1.1, x=hx, y=hy)] + vis((1, 0.0))),
        S(A("broom"), bx, by, 2, [k(1, 0.0, x=bx - 30, y=by - 30), k(1, 1.1, x=bx, y=by)] + vis((1, 0.0)), rot=-90),
        S("brand/icon_question.png", 205, 85, keys=[k(1, 2.8, scale=0), k(1, 3.1, scale=5), k(1, 3.3, scale=4)],
          loop="float"),
    ]


twist = {"bg": A("bg_sheet"), "objects": twist_objects()}

# ---------------------------------------------------------------- explain: the spirit page fills in, one picture per item
PX, PY = 135, 105                # page_spirit 150x116 -> top-left (60, 47)
ROWS = [79, 99, 119, 139]        # checkbox centres (12, 32/52/72/92)
LABELS = ["상대를 얕보지 않기", "규칙·전통 지키기", "비열한 승리보다 패배", "기술 + 스포츠맨십"]
LABEL_X0 = 82                    # page x 22


def item(i):
    """Check + label for item i (row i), revealed on explain line i+1."""
    return [
        S(A("check"), 72, ROWS[i], 1, [k(i + 1, 0.0, opacity=0, scale=0), k(i + 1, 0.25, opacity=1, scale=2),
                                       k(i + 1, 0.4, scale=1)]),
        T(LABELS[i], round(LABEL_X0 + lw(LABELS[i], 12) * 0.9 / 2), ROWS[i], 12, "y", vis((i + 1, 0.0)), font="sans"),
    ]


end = lambda i: (i + 1, -0.25)   # illustration for line i leaves just before the next line
explain = {"bg": A("bg_arena"), "objects": [
    S(A("page_spirit"), PX, PY, 1, [k(0, 0.0, opacity=0, scale=0.5), k(0, 0.5, opacity=1, scale=1)]),
    T("컬링 정신", PX, 57, 12, "y", pop((0, 0.6))),
    S("brand/icon_spark.png", 64, 52, 2, vis((0, 0.9), (1, 0.0)), loop="twinkle"),
    S("brand/icon_spark.png", 206, 60, 2, vis((0, 1.1), (1, 0.0)), loop="twinkle"),
    S("brand/icon_spark.png", 190, 156, 2, vis((0, 1.3), (1, 0.0)), loop="twinkle"),
    H("walk", 32, 258, 2, [k(0, 0.3, x=-20), k(0, 2.0, x=32)] + cut((0, 0.0), (0, 2.0))),
    H("idle", 32, 258, 2, cut((0, 2.0))),
    *[o for i in range(4) for o in item(i)],
    # 1) winner offers a hand to the other side
    S(A("trophy"), 92, 258, 2, vis((1, 0.1), end(1))),
    S(A("player_a_side"), 147, 252, 2, [k(1, 0.3, x=122), k(1, 1.6, x=147)] + vis((1, 0.1), end(1))),
    S(A("player_b_side_l"), 179, 252, 2, vis((1, 0.1), end(1))),
    S(A("handshake"), 163, 212, 2, pop((1, 1.7), end(1), big=2)),
    # 2) a hand reaching to move a stone is crossed out; tradition = the rule book
    S(A("stone_red_side"), 205, 270, 3, vis((2, 0.0), end(2))),
    S(A("hand"), 152, 262, 3, [k(2, 0.1, x=110), k(2, 0.9, x=152)] + vis((2, 0.0), end(2))),
    S(A("x_mark"), 158, 258, 3, pop((2, 1.0), end(2), big=3)),
    S(A("book_icon"), 100, 210, 3, pop((2, 2.0), end(2), big=3)),
    S("brand/icon_spark.png", 122, 192, 2, vis((2, 2.3), end(2)), loop="twinkle"),
    # 3) scale: "mean win" rises, "defeat" sinks (swap synced with the label move)
    S(A("scale_level"), 165, 225, 2, cut((3, 0.0), (3, 1.7))),
    S(A("scale_tilt"), 165, 225, 2, cut((3, 1.7), end(3))),
    T("비열한 승리", 110, 250, 12, "y", [k(3, 1.7, y=250), k(3, 1.9, y=236)] + vis((3, 0.2), end(3)), font="sans"),
    T("패배", 220, 250, 12, "y", [k(3, 1.7, y=250), k(3, 1.9, y=264)] + vis((3, 0.2), end(3)), font="sans"),
    # 4) skill + sportsmanship
    S(A("delivery"), 115, 255, 2, [k(4, 0.0, x=85), k(4, 0.8, x=115)] + vis((4, 0.0))),
    T("+", 172, 252, 16, "y", pop((4, 1.1))),
    S(A("handshake"), 215, 272, 2, pop((4, 1.3), big=2)),
    S(A("heart"), 215, 232, 3, pop((4, 2.4), big=3), loop="pulse"),
    S("brand/icon_spark.png", 196, 210, 2, vis((4, 3.4)), loop="twinkle"),
    S("brand/icon_spark.png", 238, 250, 2, vis((4, 3.6)), loop="twinkle"),
]}


# ---------------------------------------------------------------- answer: the same moment, now owned up to; handshakes
def answer_objects():
    tx, ty = TARGET
    bx, by = BROOM_AT
    hx, hy = HOLDER_AT
    gone = (1, -0.3)
    sheet = [dict(o, keys=vis((0, -1), gone)) for o in STONES] + [
        S(A("stone_yellow"), tx + 4, ty + 4, 2, vis((0, -1), gone)),
        S(A("broom"), bx, by, 2, vis((0, -1), gone), rot=-90),
        S(A("player_a_side"), hx, hy, 2, cut((0, -1), (0, 0.6))),
        S(A("player_a_raise"), hx, hy, 2, cut((0, 0.6), gone)),
        S(A("bubble"), 108, 60, 1, pop((0, 0.8), gone)),
        T("제가 건드렸어요!", 108, 57, 12, "y", vis((0, 1.0), gone), font="sans"),
        S(A("player_a_back"), 72, 226, 2, cut((0, -1), (0, 1.2))),
        S(A("player_b_back"), 210, 226, 2, cut((0, -1), (0, 1.2))),
        S(A("player_a_front"), 72, 226, 2, cut((0, 1.2), gone)),
        S(A("player_b_front"), 210, 226, 2, cut((0, 1.2), gone)),
        T("스스로 먼저 밝히기", 135, 282, 12, "y", pop((0, 2.0), gone), font="sans"),
    ]
    d = 20  # handshake offset, x1.5 = 30 at scale 3 (hands meet at the centre)
    cx, cy = 135, 150
    shake = [
        S(A("player_a_side"), cx - d, cy, 3, [k(1, 0.0, x=40), k(1, 0.8, x=cx - 3 * d // 2), k(1, 1.5, x=cx - 3 * d // 2),
                                             k(1, 1.8, x=cx - 50), k(1, 2.0, x=cx - 50), k(1, 2.4, x=cx - 3 * d // 2)]
          + vis((1, 0.0))),
        S(A("player_b_side_l"), cx + d, cy, 3, [k(1, 0.0, x=230), k(1, 0.8, x=cx + 3 * d // 2), k(1, 1.5, x=cx + 3 * d // 2),
                                               k(1, 1.8, x=cx + 50), k(1, 2.0, x=cx + 50), k(1, 2.4, x=cx + 3 * d // 2)]
          + vis((1, 0.0))),
        S(A("handshake"), cx, 90, 2, pop((1, 0.8), (1, 1.5), big=2)),
        T("START: good curling!", cx, 64, 12, "y", pop((1, 0.8), (1, 1.6))),
        S(A("handshake"), cx, 90, 2, pop((1, 2.4), big=2)),
        T("END", cx, 64, 16, "y", pop((1, 2.5))),
        H("cheer", 50, 252, 2, vis((1, 2.6)), loop="bob"),
    ]
    return sheet + shake


answer = {"bg": A("bg_sheet"), "objects": answer_objects()}

SFX = {
    "basics": [{"src": "brand/audio/ding.wav", "line": 1, "off": 4.05, "volume": 0.22}],
    "twist": [{"src": "brand/audio/blip.wav", "line": 1, "off": 2.83, "volume": 0.25}],
    "explain": [{"src": "brand/audio/blip.wav", "line": i, "off": -0.2, "volume": 0.2} for i in (1, 2, 3, 4)],
    "answer": [{"src": "brand/audio/blip.wav", "line": 1, "off": -0.2, "volume": 0.2},
               {"src": "brand/audio/ding.wav", "line": 1, "off": 3.16, "volume": 0.22}],
}

scenes = {"hook": hook, "basics": basics, "twist": twist, "explain": explain, "answer": answer,
          "ending": {"bg": A("bg_arena"), "objects": []}}
for sid, s in scenes.items():
    if sid != "ending":
        s["sfx"] = SFX.get(sid, [])
(HERE / "scenes.json").write_text(json.dumps(scenes, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes.json written")
