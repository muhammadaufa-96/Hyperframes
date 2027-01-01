"""words heard per window next to the piece labels: show.py <w>"""
import json, sys, os
W = "/home/user/Hyperframes/f0101"; w = sys.argv[1]; s = json.load(open(f"{W}/edit/segs_{w}.json")); c = [0.0]
for p in [x["out_in"] for x in s["segments"]][1:]:
    if p - c[-1] >= 6: c.append(p)
if s["duration"] - c[-1] < 1.5: c.pop()
c.append(s["duration"]); ws = []
for i in range(len(c) - 1):
    p = f"{W}/winA/{w}/{i}/transcript.json"
    if os.path.exists(p):
        t = json.load(open(p)); t = t["words"] if isinstance(t, dict) else t; ws += [(x["start"] + c[i], x["text"]) for x in t]
for x in s["segments"]: print(f"{x['out_in']:.2f}-{x['out_out']:.2f} <{x['label']}>", " ".join(f"{a:.2f}[{t}]" for a, t in ws if x["out_in"] - .05 <= a < x["out_out"] - .05))
