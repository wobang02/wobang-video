"""Procedural chiptune BGM + SFX. Everything is synthesized here, so the studio
owns the audio outright (no third-party samples, commercial use OK)."""
import wave
from pathlib import Path
import numpy as np

SR = 44100


def note(n):  # MIDI -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def square(f, dur, duty=0.25, vol=1.0):
    t = np.arange(int(SR * dur)) / SR
    return vol * np.where((t * f) % 1.0 < duty, 1.0, -1.0)


def triangle(f, dur, vol=1.0):
    t = np.arange(int(SR * dur)) / SR
    return vol * (2 * np.abs(2 * ((t * f) % 1.0) - 1) - 1)


def noise(dur, vol=1.0, seed=0):
    return vol * np.random.default_rng(seed).uniform(-1, 1, int(SR * dur))


def env(x, a=0.005, r=0.05):
    n = len(x)
    e = np.ones(n)
    ai, ri = min(n, int(SR * a)), min(n, int(SR * r))
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri: e[n - ri:] *= np.linspace(1, 0, ri)
    return x * e


def mix_at(buf, x, t):
    i = int(t * SR)
    j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i]


def write_wav(path, x, stereo=True):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    x = np.clip(x / max(1e-9, np.max(np.abs(x))) * 0.89, -1, 1)  # peak ~ -1 dBFS
    pcm = (x * 32767).astype(np.int16)
    if stereo:
        pcm = np.repeat(pcm[:, None], 2, axis=1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2 if stereo else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return path


def bgm(seconds=64.0, bpm=112):
    """Brand loop: C - G - Am - F, soft arpeggio lead, triangle bass, light hats."""
    beat = 60 / bpm
    e8 = beat / 2
    chords = [(60, 64, 67), (55, 59, 62), (57, 60, 64), (53, 57, 60)]
    melody = [  # one 8th-note line per chord (8 steps), 0 = rest
        [72, 0, 76, 79, 76, 0, 74, 72],
        [71, 0, 74, 79, 74, 0, 72, 71],
        [69, 0, 72, 76, 72, 0, 74, 76],
        [77, 0, 76, 74, 72, 0, 67, 0],
    ]
    buf = np.zeros(int(SR * seconds) + SR)
    t, bar = 0.0, 0
    while t < seconds:
        ch, mel = chords[bar % 4], melody[bar % 4]
        for s in range(8):
            ts = t + s * e8
            arp = ch[s % 3] + 12
            mix_at(buf, env(square(note(arp), e8 * 0.9, 0.125, 0.10), r=0.03), ts)
            if mel[s] and bar % 8 >= 4:  # lead only on every other phrase
                mix_at(buf, env(square(note(mel[s]), e8 * 0.95, 0.25, 0.13), r=0.04), ts)
            if s % 2 == 0:
                mix_at(buf, env(triangle(note(ch[0] - 24), beat * 0.9, 0.32), r=0.06), ts)
            mix_at(buf, env(noise(0.03, 0.05 if s % 2 else 0.08, seed=s), r=0.02), ts)
        t += 8 * e8
        bar += 1
    buf = buf[: int(SR * seconds)]
    fade = int(SR * 1.5)
    buf[-fade:] *= np.linspace(1, 0, fade)
    return buf


def sfx_blip():
    return np.concatenate([env(square(note(n), 0.05, 0.5, 0.6), r=0.01) for n in (84, 91)])


def sfx_whoosh():
    x = noise(0.35, 0.5, seed=7)
    # crude sweep: moving-average low-pass with shrinking window
    out = np.zeros_like(x)
    for i, k in enumerate(np.linspace(40, 4, 8).astype(int)):
        seg = slice(i * len(x) // 8, (i + 1) * len(x) // 8)
        out[seg] = np.convolve(x, np.ones(k) / k, "same")[seg]
    return env(out * np.hanning(len(out)), r=0.05)


def sfx_ding():
    return np.concatenate([env(square(note(n), d, 0.25, 0.5), r=0.08)
                           for n, d in ((88, 0.08), (93, 0.35))])


def sfx_powerup():
    notes = [60, 64, 67, 72, 76, 79, 84, 88]
    up = np.concatenate([env(square(note(n), 0.06, 0.5, 0.45), r=0.01) for n in notes])
    return np.concatenate([up, env(square(note(91), 0.45, 0.25, 0.45), r=0.3)])
