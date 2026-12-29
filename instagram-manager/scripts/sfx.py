#!/usr/bin/env python3
"""Makes the sound effects for Reels from scratch, so there is nothing to license and nothing to download.
usage: sfx.py OUT_DIR [names...]     tap pop thud chime whoosh rise
Each one starts at once, with no silence in front. whoosh and rise swell and are loudest at 0.20 s and 0.55 s;
kit.tsx knows this and lines them up."""
import math, random, struct, sys, wave
from pathlib import Path

R = 48000
def tone(sec, f): return [f(i / R) for i in range(int(sec * R))]
def noise(sec, seed=1):
    r = random.Random(seed); return [r.uniform(-1, 1) for _ in range(int(sec * R))]
def lowpass(x, cut):  # cut may change over time: a function of seconds
    y, out = 0.0, []
    for i, v in enumerate(x):
        a = 1 - math.exp(-2 * math.pi * cut(i / R) / R); y += a * (v - y); out.append(y)
    return out
S = math.sin; T = 2 * math.pi
def tap():
    n = lowpass(noise(.05), lambda t: 5200)
    return [.8 * n[i] * math.exp(-i / R * 260) + .7 * S(T * 1450 * i / R) * math.exp(-i / R * 170) for i in range(len(n))]
def pop(): return tone(.16, lambda t: S(T * (300 * t + 1400 * (1 - math.exp(-t * 26)) / 26)) * math.exp(-t * 26))
def thud(): return tone(.35, lambda t: S(T * (52 * t + 90 * (1 - math.exp(-t * 30)) / 30)) * math.exp(-t * 13))
def chime():
    notes = [(0, 659.3), (.09, 880), (.18, 1318.5)]
    return tone(1.5, lambda t: sum((S(T * f * (t - s)) + .3 * S(T * 2.76 * f * (t - s)) * math.exp(-(t - s) * 9)) * math.exp(-(t - s) * 4.2) for s, f in notes if t >= s) * .4)
def swell(sec, peak, lo, hi):
    env = lambda t: (t / peak) ** 2.2 if t < peak else math.exp(-(t - peak) * 11)
    n = lowpass(noise(sec, 7), lambda t: lo + (hi - lo) * min(1, env(t))); n2 = lowpass(n, lambda t: lo + (hi - lo) * min(1, env(t)))
    return [v * env(i / R) for i, v in enumerate(n2)]
def whoosh(): return swell(.6, .20, 300, 3600)
def rise(): return swell(.8, .55, 200, 5200)
MAKE = dict(tap=tap, pop=pop, thud=thud, chime=chime, whoosh=whoosh, rise=rise)

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[2:] or MAKE:
        x = MAKE[name](); top = max(abs(v) for v in x); fade = int(.004 * R)
        x = [v / top * .82 * min(1, (len(x) - i) / fade) for i, v in enumerate(x)]
        with wave.open(str(out / f'{name}.wav'), 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(b''.join(struct.pack('<h', int(v * 32767)) for v in x))
        print(name, f'{len(x) / R:.2f} s, loudest at {max(range(len(x)), key=lambda i: abs(x[i])) / R:.3f} s')
