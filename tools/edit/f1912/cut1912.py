"""19/12: cut IMG_8076 -> assets/footage/f1912/aroll_x.mp4 (reuses the 11/12 cutter with f1912 paths).
Keeps every sentence; pauses (>0.4 s) trimmed; stutter 'dan dia perlukan' and the second 'so itu sahaja' removed.
usage: python3 -I cut1912.py [--rough|--hq]"""
import json, os, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
import cuts as cu

cu.W = "/home/user/Hyperframes/f1912"
cu.OUT = "/home/user/Hyperframes/assets/footage/f1912"
# silences (silencedetect -38 dB, >0.4 s) in source time
PAUSES = [(47.45, 48.03), (93.16, 93.86), (109.60, 110.11), (116.16, 116.66)]
DROPS = [(61.62, 63.30),     # "dan dia perlukan" + pause, restarted as "dan dia hubungi kita"
         (144.47, 145.36)]   # second "so itu sahaja" before "see you in the next video"
gaps = sorted([(a + 0.15, b - 0.12) for a, b in PAUSES] + DROPS)
keep, s = [], 0.70
for a, b in gaps:
    keep.append(("8076", s, a, "")); s = b
keep.append(("8076", s, 146.95, "cta"))
cu.CUTS["x"] = keep
cu.DROPS.pop("x", None)

if __name__ == "__main__":
    os.makedirs(f"{cu.W}/edit", exist_ok=True)
    segs, dur = cu.segs_for("x")
    json.dump({"segments": segs, "duration": dur}, open(f"{cu.W}/edit/segs_x.json", "w"), indent=1)
    print(f"x: {len(segs)} pieces, {dur:.2f}s")
    if "--rough" in sys.argv or "--hq" in sys.argv:
        print(cu.render("x", segs, "--hq" in sys.argv))
