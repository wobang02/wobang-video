"""Generate scenes.json for banana-curve from ABSOLUTE frames (timeline.json line starts).
Run: python public/episodes/banana-curve/make_scenes.py   (then produce.py --from timeline)
Every key is written as {"line": i, "off": sec} so it stays locked to the narration."""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent
TL = json.loads((EP / "timeline.json").read_text(encoding="utf-8"))
LINES = {}
for l in TL["lines"]:
    LINES.setdefault(l["scene"], []).append(l["from"])

A = "assets/"
OUT = {}
cur = None


def scene(sid, bg, sfx=()):
    global cur
    cur = sid
    OUT[sid] = {"bg": bg, "objects": [], "sfx": list(sfx)}


def K(f, **p):
    """key at absolute frame f, anchored to the latest line that started at or before f."""
    starts = LINES[cur]
    i = max([j for j, s in enumerate(starts) if s <= f] or [0])
    return {"line": i, "off": round((f - starts[i]) / 30, 4), **p}


def obj(o, keys=()):
    o["keys"] = list(keys)
    OUT[cur]["objects"].append(o)
    return o


def spr(src, x, y, s, keys=(), **kw):
    return obj({"type": "sprite", "src": src if src.startswith("brand/") else A + src, "x": x, "y": y, "scale": s, **kw}, keys)


def txt(text, x, y, size, color, keys=(), **kw):
    return obj({"type": "text", "text": text, "x": x, "y": y, "size": size, "color": color, **kw}, keys)


def on(a, b=None):
    """hard cut visible in [a, b)."""
    ks = [K(a - 1, opacity=0), K(a, opacity=1)]
    if b is not None:
        ks += [K(b - 1, opacity=1), K(b, opacity=0)]
    return ks


def fade(a, b=None, d=4):
    ks = [K(a, opacity=0), K(a + d, opacity=1)]
    if b is not None:
        ks += [K(b - d, opacity=1), K(b, opacity=0)]
    return ks


def blink(times, end=None):
    """on/off toggles: times = [on, off, on, ...]; optional final off at end."""
    ks, v = [], 1
    for t in times:
        ks += [K(t - 1, opacity=1 - v), K(t, opacity=v)]
        v = 1 - v
    if end is not None:
        ks += [K(end - 1, opacity=1), K(end, opacity=0)]
    return ks


def pop(a, s, over=1.3):
    return [K(a, scale=0), K(a + 3, scale=round(s * over, 2)), K(a + 6, scale=s)]


def seq(frames, starts, end, x, y, s):
    """frame-by-frame swap of a same-canvas sprite set (hard cuts, no alpha mixing)."""
    for i, (src, a) in enumerate(zip(frames, starts)):
        b = starts[i + 1] if i + 1 < len(starts) else end
        spr(src, x, y, s, on(a, b))


def flash(a, n=3, end=None, gap=5):
    """arrow appears with n blinks then stays (until end)."""
    t = [a]
    for _ in range(n - 1):
        t += [t[-1] + gap, t[-1] + 2 * gap]
    return blink(t, end)


# -------------------------------------------------------------------------------- hook (0-95), line 3-81
scene("hook", A + "bg_sky.png", [{"src": "brand/audio/blip.wav", "line": 0, "off": 2.7, "volume": 0.25}])
spr("banana.png", 135, 150, 4, [K(0, y=-60), K(12, y=150), K(17, y=138), K(22, y=150)])
spr("banana_dots.png", 135, 150, 4, fade(38, d=15))  # curve traced on "휘어"
obj({"type": "hero", "pose": "idle", "x": 225, "y": 235, "scale": 3})
spr("brand/icon_question.png", 225, 180, 0, pop(84, 3, 1.3), loop="float")

# -------------------------------------------------------------------------------- basics (95-313), lines 105, 208
scene("basics", A + "bg_room.png", [
    {"src": "brand/audio/whoosh.wav", "line": 0, "off": -0.4, "volume": 0.3},
    {"src": "brand/audio/blip.wav", "line": 1, "off": -0.2, "volume": 0.25}])
PX, PY = 110, 170  # pot 40x64 @3 -> floor at y 266; stem top at y 101
seq(["pot_1.png", "pot_2.png", "pot_3.png", "pot_roots_1.png", "pot_roots_2.png"], [0, 125, 145, 210, 228], None, PX, PY, 3)
spr("arrow_up.png", PX, 80, 2, flash(160))
txt("줄기 ↑", 160, 80, 12, "y", fade(162))
spr("arrow_down.png", 185, 215, 2, flash(205))
txt("뿌리 ↓", 185, 250, 12, "y", fade(232))
obj({"type": "hero", "pose": "idle", "x": 230, "y": 240, "scale": 2},
    [K(150, y=240), K(154, y=244), K(158, y=240), K(250, y=240), K(254, y=244), K(258, y=240)])

# -------------------------------------------------------------------------------- twist (313-548), lines 323, 432
scene("twist", A + "bg_field.png", [
    {"src": "brand/audio/whoosh.wav", "line": 0, "off": -0.5, "volume": 0.3},
    {"src": "brand/audio/blip.wav", "line": 1, "off": -0.2, "volume": 0.25}])
# (1) whole plant, bunch hanging down (plant 96x150 @2 at (110,165): canvas top-left (14,15))
spr("plant_3.png", 110, 165, 2, [K(340, x=110), K(350, x=111), K(360, x=110), K(370, x=109), K(380, x=110), K(433, opacity=1), K(434, opacity=0)])
spr("arrow_down.png", 192, 170, 2, flash(370, end=428))
txt("거꾸로 매달림", 175, 235, 12, "y", fade(375, 428))
# (2) close-up window over the plant: one fruit tip ringed, arrow up
spr("zoom_frame.png", 135, 165, 2, pop(428, 2, 1.1) + [K(428, opacity=1)])
BX, BY = 135, 165  # bunch 48x80 @2, centre-based: tip -> (BX+(tx-24)*2, BY+(ty-40)*2)
spr("bunch_hanging.png", BX, BY, 2, on(431))
RX, RY = BX + (40 - 24) * 2, BY + (6 - 40) * 2  # top-right tip (40,6)
spr("tip_ring.png", RX, RY, 2, blink([438, 446, 452, 460, 466]))
spr("arrow_up.png", RX, RY - 26, 2, fade(470))
txt("열매 끝", RX + 38, RY, 12, "y", fade(472))
obj({"type": "hero", "pose": "idle", "x": 248, "y": 258, "scale": 2})
spr("brand/icon_question.png", 248, 222, 0, pop(480, 2, 1.3), loop="float")

# -------------------------------------------------------------------------------- explain (548-1183)
# lines 558, 686, 798, 938, 1064
scene("explain", A + "bg_field.png", [
    {"src": "brand/audio/whoosh.wav", "line": 0, "off": -0.5, "volume": 0.3},
    {"src": "brand/audio/blip.wav", "line": 2, "off": -0.2, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 3, "off": -0.2, "volume": 0.2},
    {"src": "brand/audio/ding.wav", "line": 4, "off": 3.6, "volume": 0.3}])
# (1) flower stalk comes out at the top, then bends down (bud tip of plant_2 at (146,179))
E1 = 682
seq(["plant_0.png", "plant_1.png", "plant_2.png"], [0, 610, 640], E1, 110, 165, 2)
spr("arrow_down.png", 172, 180, 2, flash(645, end=E1))
txt("꽃 송이 → 아래로", 195, 235, 12, "y", fade(648, E1))
# (2) close-up: cover leaf lifts, small straight green fingers show
E2 = 795
spr("zoom_frame.png", 135, 165, 2, pop(E1, 2, 1.1) + [K(E1, opacity=1), K(E2 - 1, opacity=1), K(E2, opacity=0)])
seq(["bud_closed.png", "bud_open.png"], [E1 + 2, 712], E2, 135, 170, 3)
txt("덮개 잎", 205, 72, 12, "y", fade(714, E2))
# (3)+(4) one hand on a hanging stalk (grow 64x58 @3 at (115,165): canvas top-left (19,78))
GX, GY, E4 = 115, 165, 1058
seq(["grow_1.png", "grow_2.png", "grow_3.png", "grow_4.png"], [E2, 945, 969, 993], E4, GX, GY, 3)
spr("gravity_icon.png", 232, 112, 2, pop(E2 + 3, 2) + [K(E2 + 3, opacity=1), K(E4 - 1, opacity=1), K(E4, opacity=0)])
txt("중력", 232, 142, 12, "W", fade(E2 + 3, E4))
spr("arrow_up.png", 152, 165, 2, flash(835, end=935))  # beside the young fruit, opposite to the gravity arrow
txt("중력 반대쪽 ↑", 152, 272, 12, "y", fade(838, 935))
TIPS4 = [(GX + round((49.2 - 32) * 3), GY + round((12 - 29) * 3)), (GX + round((15 - 32) * 3), GY + round((11.8 - 29) * 3))]
for tx, ty in TIPS4:
    spr("arrow_up.png", tx, ty - 24, 2, flash(1020, end=E4))
spr("arrow_down.png", GX - 24, 232, 2, fade(1000, E4))
txt("송이 ↓ / 열매 끝 ↑", 135, 272, 12, "y", fade(1022, E4))
# (5) pot lying on its side lifts its stem tip  =  curved banana; same up arrow, gravity below
seq(["pot_side_0.png", "pot_side_1.png", "pot_side_2.png"], [E4, 1086, 1102], None, 78, 150, 2)
spr("grow_4.png", 210, 136, 2, on(E4))
txt("누운 줄기", 78, 205, 12, "W", fade(E4 + 2))
txt("바나나", 210, 250, 12, "W", fade(E4 + 2))
for ax in (102, 244):
    spr("arrow_up.png", ax, 92, 2, flash(1110, n=4))
txt("=", 147, 126, 20, "y", pop(1114, 1, 1.4) + [K(1114, opacity=1)])
spr("gravity_icon.png", 147, 222, 2, fade(1110))
txt("중력", 147, 252, 12, "W", fade(1110))

# -------------------------------------------------------------------------------- answer (1183-1449), lines 1193, 1330
scene("answer", A + "bg_sky.png", [{"src": "brand/audio/blip.wav", "line": 1, "off": -0.2, "volume": 0.25}])
spr("bunch_ripe.png", 70, 130, 2)
spr("gravity_icon.png", 130, 175, 2, fade(1200))
txt("중력", 130, 203, 12, "W", fade(1200))
txt("+ 송이는 아래로", 198, 84, 12, "W", fade(1215))
txt("+ 열매는\n중력 반대쪽으로", 198, 128, 12, "y", fade(1260))
obj({"type": "hero", "pose": "idle", "x": 230, "y": 230, "scale": 2}, on(0, 1290))
obj({"type": "hero", "pose": "cheer", "x": 230, "y": 230, "scale": 2, "loop": "bob"}, on(1290, 1326))
for i, x in enumerate((60, 135, 210)):
    spr(f"variety_{i + 1}.png", x, 258, 2, pop(1326 + 4 * i, 2) + [K(1326 + 4 * i, opacity=1)])
txt("품종마다 달라요", 135, 228, 12, "y", fade(1345))

scene("ending", A + "bg_sky.png")


# -------------------------------------------------------------------------------- checks + write
def frame_of(sid, k):
    return LINES[sid][k["line"]] + int(round(k["off"] * 30))


for sid, sc in OUT.items():
    for o in sc["objects"]:
        for prop in ("x", "y", "scale", "opacity", "p", "rot"):
            fs = [frame_of(sid, k) for k in o["keys"] if prop in k]
            assert fs == sorted(fs) and len(set(fs)) == len(fs), (sid, o.get("src") or o.get("text"), prop, fs)
        if o["type"] == "sprite":
            assert (EP / o["src"]).exists() or (EP.parents[1] / o["src"]).exists(), o["src"]
want = {"hook": [84], "basics": [93, 202], "twist": [308, 426], "explain": [543, 792, 932, 1172], "answer": [1324]}
for sid, fr in want.items():
    got = [frame_of(sid, s) for s in OUT[sid]["sfx"]]
    assert got == fr, (sid, got, fr)
SFXLEN = {"blip": 3, "ding": 13, "whoosh": 11}
CLIPS = [(l["from"], l["from"] + l["speechDur"]) for l in TL["lines"]]
for sid, sc in OUT.items():
    for s in sc["sfx"]:
        a = frame_of(sid, s)
        b = a + SFXLEN[Path(s["src"]).stem]
        hit = [c for c in CLIPS if a < c[1] and c[0] < b]
        assert not hit, (sid, s["src"], a, b, hit)
(EP / "scenes.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes.json:", {k: len(v["objects"]) for k, v in OUT.items()})
