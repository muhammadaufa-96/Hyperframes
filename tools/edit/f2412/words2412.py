"""24/12: whisper word timings on wav/aroll_<w>.wav in 6-14 s windows built from cut points -> winA/<w>/words.json"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
W = "/home/user/Hyperframes/f2412"
def go(job):
    w, i, a, b = job
    d = f"{W}/winA/{w}/{i}"; os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", f"{W}/wav/aroll_{w}.wav", f"{d}/a.wav"], check=True)
    subprocess.run("npx hyperframes transcribe a.wav -m large-v3-turbo -l ms --json > log.txt 2>&1", shell=True, cwd=d)
    t = json.load(open(f"{d}/transcript.json")); t = t["words"] if isinstance(t, dict) else t
    return w, [{"text": x["text"], "start": round(x["start"] + a, 3), "end": round(x["end"] + a, 3)} for x in t]
jobs = []
for w in sys.argv[1:] or "mt":
    s = json.load(open(f"{W}/edit/segs_{w}.json")); c = [0.0]
    for p in [x["out_in"] for x in s["segments"]][1:]:
        if p - c[-1] >= 6: c.append(p)
    if s["duration"] - c[-1] < 1.5: c.pop()
    c.append(s["duration"]); jobs += [(w, i, c[i], c[i + 1]) for i in range(len(c) - 1)]
out = {}
with ThreadPoolExecutor(1) as ex:
    for w, x in ex.map(go, jobs): out.setdefault(w, []).extend(x)
for w, x in out.items():
    json.dump(x, open(f"{W}/winA/{w}/words.json", "w"), indent=0)
    print("##", w); print(" ".join(f"{y['start']:.2f}[{y['text']}]{y['end']:.2f}" for y in x))
