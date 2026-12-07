"""Generate scenes.json for sangaji-counting-rods from ABSOLUTE frames (timeline.json line starts).
Run: python public/episodes/sangaji-counting-rods/make_scenes.py   (then produce.py --from timeline)
Every key is written as {"line": i, "off": sec} so it stays locked to the narration; offsets are exact frames."""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent
TL = json.loads((EP / "timeline.json").read_text(encoding="utf-8"))
SCN = {s["id"]: s["from"] for s in TL["scenes"]}
LINES = {}
for l in TL["lines"]:
    LINES.setdefault(l["scene"], []).append(l["from"])

A = "assets/"
OUT = {}
cur = None  # scene id being built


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
    """fade in over [a, a+d], fade out over [b-d, b]."""
    ks = [K(a, opacity=0), K(a + d, opacity=1)]
    if b is not None:
        ks += [K(b - d, opacity=1), K(b, opacity=0)]
    return ks


def blink(times, end=None):
    """on/off toggles: times = [on, off, on, off, on...]; optional final off at end."""
    ks, v = [], 1
    for t in times:
        ks += [K(t - 1, opacity=1 - v), K(t, opacity=v)]
        v = 1 - v
    if end is not None:
        ks += [K(end - 1, opacity=1), K(end, opacity=0)]
    return ks


def pop(a, s, over=1.3):
    return [K(a, scale=0), K(a + 3, scale=round(s * over, 2)), K(a + 6, scale=s)]


# -------------------------------------------------------------------------------- hook (0-102)
scene("hook", A + "bg_room.png", [{"src": "brand/audio/blip.wav", "line": 0, "off": 2.9, "volume": 0.25}])
spr("bundle.png", 135, 204, 4, [K(0, y=-40), K(14, y=204), K(19, y=192), K(24, y=204)])
spr("bundle_flash.png", 135, 204, 4, on(14, 16))
obj({"type": "hero", "pose": "idle", "x": 222, "y": 250, "scale": 3})
spr("q_yellow.png", 222, 192, 0, pop(87, 3, 1.2), loop="float")

# -------------------------------------------------------------------------------- basics (102-348)
scene("basics", A + "bg_room.png", [
    {"src": "brand/audio/whoosh.wav", "line": 0, "off": -0.5, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 1, "off": 4.0, "volume": 0.25}])
# (1) bundle unties into a fan, one rod every 0.1 s (3 frames)
F0, OUT1 = 104, 212
spr("bundle.png", 135, 204, 4, on(0, F0 + 6))
for k in range(1, 8):
    a = F0 + 3 * (k - 1)
    spr(f"fan_{k}.png", 135, 198, 4, on(a, a + 3 if k < 7 else None) + ([] if k < 7 else [K(OUT1 - 4, opacity=1), K(OUT1, opacity=0)]))
txt("산가지", 135, 100, 20, "y", [K(126, y=60, opacity=0), K(136, y=100, opacity=1), K(OUT1 - 4, opacity=1), K(OUT1, opacity=0)])
txt("대나무 막대", 135, 252, 10, "W", fade(158, OUT1))
# (2) not a machine: calculator crossed out; rods are moved by hand into a counting board
spr("calculator.png", 40, 100, 2, fade(214))
spr("red_x.png", 40, 100, 2, pop(222, 2) + [K(222, opacity=1)])
spr("board_4.png", 120, 200, 2, fade(248))
txt("셈판", 120, 162, 12, "W", fade(250))
obj({"type": "hero", "pose": "idle", "x": 245, "y": 212, "scale": 2})
for a, tx in ((281, 190), (323, 200)):  # 2 vertical rods into the 일 cell (cell 3 centre x=195), last lands on the blip (338)
    spr("rod_v.png", 0, 0, 2, [K(a - 2, x=232, y=214, opacity=0), K(a, opacity=1), K(a + 15, x=tx, y=200)])

# -------------------------------------------------------------------------------- twist (348-635)
# rods land behind the scene wipe (stripes over y 0-120 clear by ~f+4..7), 2 f apart, last blip ends at 359 = line start
scene("twist", A + "bg_dark.png", [
    {"src": "brand/audio/blip.wav", "line": 0, "off": -0.2333, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 0, "off": -0.1667, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 0, "off": -0.1, "volume": 0.25},
    {"src": "brand/audio/ding.wav", "line": 1, "off": 4.93, "volume": 0.3}])
for x, land in ((120, 352), (135, 354), (150, 356)):  # three bare rods land on the blips
    spr("rod_v.png", x, 76, 3, [K(land - 4, y=58, opacity=0), K(land - 3, opacity=1), K(land, y=76)])
    spr("rod_v_flash.png", x, 76, 3, on(land, land + 3))
spr("q_red.png", 180, 70, 2, blink([401, 408, 413, 420, 425]), loop="float")
BUB = [("bubble_3.png", "3", 69, 150, 481), ("bubble_12.png", "12", 201, 150, 504),
       ("bubble_21.png", "21", 69, 246, 529), ("bubble_111.png", "111", 201, 246, 556)]
for src, label, x, y, a in BUB:
    spr(src, x, y, 2, pop(a, 2, 1.15) + [K(a, opacity=1)])
    txt(label, x, y + 21, 14, "b", on(a + 5))
spr("bubble_111_hl.png", 201, 246, 2, on(623))
txt("111", 201, 267, 14, "y", on(623))
obj({"type": "hero", "pose": "idle", "x": 40, "y": 84, "scale": 2}, fade(475))
for i, (x, y) in enumerate(((22, 58), (40, 50), (58, 58))):
    spr("q_yellow.png", x, y, 2, pop(567 + 4 * i, 2), loop="float")

# -------------------------------------------------------------------------------- explain (635-1289)
scene("explain", A + "bg_dark.png", [
    {"src": "brand/audio/blip.wav", "line": 0, "off": 5.0333, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 1, "off": 3.83, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 2, "off": 4.23, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 3, "off": 3.53, "volume": 0.25},
    {"src": "brand/audio/whoosh.wav", "line": 4, "off": 3.53, "volume": 0.25}])
# (1) "1~5는 막대 개수" (652-699): 1..5 vertical rods, 5 = five rods counted one by one.
#     "6부터는 방향이 다른 막대가 5예요" (708-771): 6 (T) placed NEXT to 5, its top bar flashes, "<- 5" label.
#     No morph, no = / arrow between 5 and 6. Row fits 270: 1:6-12 2:22-38 3:48-74 4:84-120 5:130-176 6:190-222 arrow:224-248 "5":~254-263
E1, RY = 817, 150
for n, x, a in ((1, 9, 650), (2, 30, 659), (3, 61, 668), (4, 102, 677), (5, 153, 686)):
    spr(f"num_v{n}.png", x, RY, 2, [K(a, y=RY - 10, opacity=0), K(a + 4, y=RY, opacity=1), K(E1 - 4, opacity=1), K(E1, opacity=0)])
    txt(str(n), x, RY + 32, 14, "W", fade(a, E1))
for i, dx in enumerate((-20, -10, 0, 10, 20)):  # count the five rods of 5, left to right
    spr("rod_v_hl.png", 153 + dx, RY, 2, on(690 + 2 * i, 693 + 2 * i))
SX, SY = 206, RY - 4  # 16x20 sprite, bottoms aligned with the 16-px digits; top bar centre = SY - 17
spr("num_six.png", SX, SY, 2, pop(708, 2, 1.2) + [K(708, opacity=1), K(E1 - 4, opacity=1), K(E1, opacity=0)])
# flash on "방향이 다른" and again with the "<- 5" label, then end OFF so the plain brown T reads as one shape
spr("six_top_hl.png", SX, SY, 2, blink([718, 724, 728, 734, 738, 744, 752, 758, 762, 768]))
spr("arrow_left.png", 236, SY - 17, 2, fade(752, E1, 3))
txt("5", 258, SY - 17, 16, "y", fade(752, E1, 3))
txt("5+1=6", SX, RY + 58, 14, "W", pop(797, 1, 1.3) + [K(797, opacity=1), K(E1 - 4, opacity=1), K(E1, opacity=0)])
# (2) same three rods, four different numbers once places alternate | - |
E2 = 931
for name, x in (("백", 85), ("십", 135), ("일", 185)):
    txt(name, x, 48, 10, "W", fade(817, E2))
for (src, label, y), a in zip((("arr_3.png", "3", 86), ("arr_12.png", "12", 144), ("arr_21.png", "21", 202), ("arr_111.png", "111", 260)),
                              (819, 843, 867, 891)):
    spr(src, 135, y, 2, [K(a, y=y - 10, opacity=0), K(a + 5, y=y, opacity=1), K(E2 - 4, opacity=1), K(E2, opacity=0)])
    txt(label, 30, y, 12, "W", fade(a, E2))
    spr("check.png", 236, y, 2, pop(a + 8, 2) + [K(a + 8, opacity=1), K(E2 - 4, opacity=1), K(E2, opacity=0)])
for x1, y1, x2, y2 in ((53, 57, 217, 57), (53, 291, 217, 291), (53, 57, 53, 291), (217, 57, 217, 291)):
    obj({"type": "line", "x1": x1, "y1": y1, "x2": x2, "y2": y2, "color": "y", "width": 2}, on(918, E2))
# (3) 4-cell board: 일·백 vertical, 십·천 horizontal
E3 = 1057
CX4 = {"천": 60, "백": 110, "십": 160, "일": 210}
spr("board_4.png", 135, 150, 2, fade(930, E3, 3))
for name, x in CX4.items():
    txt(name, x, 104, 14, "W", fade(930, E3, 3))
for name, a, icon, word, wa in (("일", 935, "rod_v.png", "세로", 959), ("백", 941, "rod_v.png", "세로", 959),
                                ("십", 980, "rod_h.png", "가로", 1011), ("천", 990, "rod_h.png", "가로", 1011)):
    x = CX4[name]
    txt(name, x, 104, 14, "y", on(a) + [K(E3 - 3, opacity=1), K(E3, opacity=0)])
    spr(icon, x, 206, 2, [K(a, y=196, opacity=0), K(a + 4, y=206, opacity=1), K(E3 - 3, opacity=1), K(E3, opacity=0)])
    txt(word, x, 236, 10, "W", on(wa) + [K(E3 - 3, opacity=1), K(E3, opacity=0)])
for name, a in (("일", 1039), ("십", 1043), ("백", 1047), ("천", 1051)):  # zigzag sweep, ends on 천 at the blip
    spr("cell_hl.png", CX4[name], 150, 2, on(a, a + 4 if name != "천" else E3))
# (4) 302: the tens cell is simply empty
E4 = 1286
spr("arr_302.png", 135, 160, 3, fade(1058, E4, 4))
for name, x in (("백", 60), ("십", 135), ("일", 210)):
    txt(name, x, 106, 14, "W", fade(1058, E4, 4))
txt("3", 60, 68, 28, "W", fade(1063, E4))
txt("2", 210, 68, 28, "W", fade(1063, E4))
txt("0", 135, 68, 28, "y", pop(1066, 1, 1.4) + fade(1066, E4))
txt("0", 135, 224, 14, "y", pop(1118, 1, 1.4) + fade(1118, E4))
spr("cell_empty.png", 135, 160, 3, blink([1164, 1171, 1175, 1182, 1186], E4))
# (5) shapes alternate, so the missing 'horizontal' slot is easy to spot
spr("ghost_h.png", 135, 160, 3, [K(1185, y=172, opacity=0), K(1191, y=160, opacity=1), K(1224, opacity=1), K(1230, opacity=0)])
obj({"type": "hero", "pose": "walk", "x": 0, "y": 252, "scale": 2}, [K(1174, x=292), K(1213, x=236), K(1213, opacity=1), K(1214, opacity=0)])
obj({"type": "hero", "pose": "idle", "x": 236, "y": 252, "scale": 2}, on(1214) + [K(E4 - 4, opacity=1), K(E4, opacity=0)])
spr("arrow_left.png", 166, 224, 2, fade(1217, E4))

# -------------------------------------------------------------------------------- answer (1289-1516)
scene("answer", A + "bg_dark.png", [
    {"src": "brand/audio/blip.wav", "line": 0, "off": 3.93, "volume": 0.25},
    {"src": "brand/audio/blip.wav", "line": 1, "off": 2.7, "volume": 0.25}])
CXA = {"천": 60, "백": 110, "십": 160, "일": 210}
spr("arr_2026.png", 135, 170, 2)
for name, x in CXA.items():
    txt(name, x, 128, 12, "W")
for name, a in (("일", 1352), ("십", 1358), ("백", 1364), ("천", 1370)):  # "막대 방향으로" — place labels light up
    txt(name, CXA[name], 128, 12, "y", on(a, 1396))
txt("자릿값", 135, 246, 18, "y", pop(1325, 1, 1.3))
for (d, name, a) in (("2", "천", 1400), ("0", "백", 1406), ("2", "십", 1412), ("6", "일", 1418)):
    txt(d, CXA[name], 88, 28, "y" if d == "0" else "W", pop(a, 1, 1.4))
    spr("cell_hl.png", CXA[name], 170, 2, on(a, a + 6))
spr("cell_empty.png", 110, 170, 2, blink([1439, 1446, 1450, 1457, 1461]))
txt("0", 110, 214, 14, "y", pop(1442, 1, 1.4))
spr("check.png", 132, 214, 2, pop(1505, 2))
obj({"type": "hero", "pose": "idle", "x": 236, "y": 256, "scale": 2}, on(0, 1505))
obj({"type": "hero", "pose": "cheer", "x": 236, "y": 256, "scale": 2, "loop": "bob"}, on(1505))

scene("ending", A + "bg_room.png")


# -------------------------------------------------------------------------------- checks + write
def frame_of(sid, k):
    return LINES[sid][k["line"]] + int(round(k["off"] * 30)) if "line" in k else None


for sid, sc in OUT.items():
    for o in sc["objects"]:
        for prop in ("x", "y", "scale", "opacity", "p", "rot"):
            fs = [frame_of(sid, k) for k in o["keys"] if prop in k]
            assert fs == sorted(fs) and len(set(fs)) == len(fs), (sid, o.get("src") or o.get("text"), prop, fs)
        if o["type"] == "sprite":
            assert (EP / o["src"]).exists(), o["src"]
# sfx frames promised by sound-director (storyboard table)
want = {"hook": [90], "basics": [98, 338], "twist": [352, 354, 356, 623], "explain": [797, 918, 1051, 1164, 1276],
        "answer": [1418, 1505]}
for sid, fr in want.items():
    got = [frame_of(sid, s) for s in OUT[sid]["sfx"]]
    assert got == fr, (sid, got, fr)
# every sfx must sit outside every narration clip [from, from+speechDur) (sync QA compares whole clips)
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
