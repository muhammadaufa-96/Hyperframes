"""31/12: own soft piano + pad bed (synthesised here, so no licence) -> assets/footage/f3112/music.wav.   usage: music3112.py [seconds]"""
import os, sys, wave
import numpy as np
SR = 48000; D = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
N = int((D + 6) * SR); rng = np.random.default_rng(7); dry = np.zeros(N); pad = np.zeros(N)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
B = 60 / 66; BAR = 4 * B
CH = [(48, 64, 67, 71, 74), (45, 60, 64, 67, 71), (41, 60, 65, 69, 72), (43, 59, 62, 67, 69)]      # Cmaj9 Am9 F G


def note(t, m, v, dur=3.2):
    n = int(dur * SR); i = int(t * SR)
    if i + n > N: return
    x = np.arange(n) / SR; f = hz(m); y = np.zeros(n)
    for h, a in enumerate((1, .42, .16, .07, .03), 1):
        y += a * np.sin(2 * np.pi * f * h * (1 + 0.0004 * h * h) * x + h) * np.exp(-x * (1.0 + .55 * h) * (f / 260) ** .35)
    y *= np.minimum(1, x / .012) * np.minimum(1, (dur - x) / .25)      # soft hammer
    dry[i:i + n] += v * y


def chord(t, ms, v):
    n = int((BAR + 2.4) * SR); i = int(t * SR); n = min(n, N - i); x = np.arange(n) / SR
    e = np.minimum(1, x / 1.6) * np.clip((BAR + 2.4 - x) / 2.4, 0, 1)
    for m in ms:
        for d in (-.12, .11): pad[i:i + n] += v * e * np.sin(2 * np.pi * hz(m) * 2 ** (d / 12 * .5) * x + rng.uniform(0, 6))


bars = int(D / BAR) + 1
for b in range(bars):
    t = b * BAR; c = CH[b % 4]; lift = .8 if t < 16 else 1.0 if t < .64 * D else 1.18
    chord(t, c[1:4], .05 * lift); chord(t, (c[0],), .06 * lift); note(t, c[0], .30 * lift, 3.6)
    pat = (1, 2, 3, 4, 3, 2) if b % 2 else (1, 3, 2, 4, 2, 3)
    for k, p in enumerate(pat): note(t + (k + 1) * B * .5 + rng.uniform(-.008, .008), c[p], (.17 + .03 * (k == 3)) * lift * rng.uniform(.85, 1.1))
    if t > 16 and b % 4 in (1, 3): note(t + 3.5 * B, c[4] + (12 if t > .64 * D else 0), .11)
n = int(2.6 * SR); ir = rng.standard_normal((2, n)) * np.exp(-np.arange(n) / SR * 2.6); k = np.exp(-np.arange(64) / 9.0); ir = np.stack([np.convolve(r, k / k.sum(), "same") for r in ir]); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
L = 1 << int(np.ceil(np.log2(N + n))); src = np.fft.rfft(dry + pad * .6, L)
st = np.stack([dry + pad + .33 * np.fft.irfft(src * np.fft.rfft(r, L), L)[:N] for r in ir])[:, :int(D * SR)]
f = np.ones(st.shape[1]); a = int(1.2 * SR); z = int(3.5 * SR); f[:a] = np.linspace(0, 1, a); f[-z:] = np.linspace(1, 0, z); st *= f; st *= .5 / np.abs(st).max()
o = "/home/user/Hyperframes/assets/footage/f3112"; os.makedirs(o, exist_ok=True)
with wave.open(o + "/music.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st.T * 32767).astype("<i2").tobytes())
