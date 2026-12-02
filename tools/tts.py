"""Narration TTS: one mp3 per script line -> audio/<scene>_<i>.mp3 + audio/voice.json.
Usage: python tools/tts.py <slug>
Cached by text hash, so only changed lines are re-synthesized."""
import asyncio
import hashlib
import sys

import edge_tts

from common import VOICE, VOICE_RATE, STRUCTURE, ep_dir, read_json, write_json, duration


async def synth(text, path):
    await edge_tts.Communicate(text, VOICE, rate=VOICE_RATE).save(str(path))


def main(slug):
    ep = ep_dir(slug)
    script = read_json(ep / "script.json")
    adir = ep / "audio"
    adir.mkdir(exist_ok=True)
    vpath = adir / "voice.json"
    old = read_json(vpath)["clips"] if vpath.exists() else {}
    clips = {}
    for scene, _, _ in STRUCTURE:
        for i, line in enumerate(script["scenes"][scene]):
            say = line.get("say", line["text"]).replace("\n", " ")
            key = f"{scene}_{i}"
            h = hashlib.sha1(f"{VOICE}|{VOICE_RATE}|{say}".encode()).hexdigest()[:12]
            mp3 = adir / f"{key}.mp3"
            if not (mp3.exists() and old.get(key, {}).get("hash") == h):
                try:
                    asyncio.run(synth(say, mp3))
                except Exception as e:  # network/service failure must not look like success
                    raise SystemExit(f"TTS FAILED for {key}: {e!r}")
            d = duration(mp3)
            if d < 0.3:
                raise SystemExit(f"TTS output suspiciously short for {key}: {d:.2f}s")
            clips[key] = {"file": mp3.name, "say": say, "hash": h, "sec": round(d, 3)}
            print(f"{key:10s} {d:5.2f}s  {say}")
    write_json(vpath, {"voice": VOICE, "rate": VOICE_RATE, "engine": "edge-tts", "clips": clips})
    print(f"total speech {sum(c['sec'] for c in clips.values()):.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
