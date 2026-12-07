"""Per-piece check: transcribe each kept piece on its own (no timing drift)."""
import json, os, subprocess, sys
W = "/home/user/Hyperframes/f0712"
w = sys.argv[1]; only = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
segs = json.load(open(f"{W}/edit/segs_{w}.json"))["segments"]
for i, s in enumerate(segs):
    if only is not None and i not in only:
        continue
    d = f"{W}/edit/pc_{w}/{i:02d}"; os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(s["src_in"]), "-to", str(s["src_out"]), "-i", f"{W}/wav/{s['clip']}_c16.wav", f"{d}/a.wav"], check=True)
    subprocess.run(f"cd {d} && npx hyperframes transcribe a.wav -m large-v3-turbo -l ms --json > log.txt 2>&1", shell=True)
    try:
        t = " ".join(x["text"] for x in json.load(open(f"{d}/transcript.json")))
    except Exception:
        t = "(none)"
    print(f"{i:2d} {s['clip']} {s['src_in']:7.2f}-{s['src_out']:7.2f} | {t}", flush=True)
