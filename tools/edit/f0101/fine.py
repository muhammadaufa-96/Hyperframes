"""speech islands (gap >= 0.18 s) per clip from wav/<c>_c16.wav -> start-end list with words from w0"""
import json, os, sys, numpy as np, soundfile as sf
for c in sys.argv[1:]:
    x, sr = sf.read(f"wav/{c}_c16.wav"); n = 160; e = np.sqrt(np.convolve(x ** 2, np.ones(400) / 400, "same"))[::n]; db = 20 * np.log10(e + 1e-6)
    th = np.percentile(db, 90) - float(os.environ.get('D','20')); on = db > th; I = []; s = None
    for i, v in enumerate(np.append(on, False)):
        if v and s is None: s = i
        if not v and s is not None:
            if I and s - I[-1][1] < 7: I[-1][1] = i
            else: I.append([s, i])
            s = None
    I = [(a / 100, b / 100) for a, b in I if b - a > 6]; W = []
    for o in (0, 48, 96, 144):
        p = f"w0/{c}-{o}/transcript.json"
        if os.path.exists(p):
            t = json.load(open(p)); t = t["words"] if isinstance(t, dict) else t; W += [(w["start"] + o, w["end"] + o, w["text"]) for w in t if w["start"] + o >= (o + 1 if o else 0) and w["start"] < 49]
    print("##", c, round(th, 1))
    for a, b in I: print(f"{a:.2f}-{b:.2f}", " ".join(w for s, f, w in W if a <= (s + f) / 2 < b + .2))
