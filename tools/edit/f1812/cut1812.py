"""18/12: cut IMG_7971 -> assets/footage/f1812/aroll_x.mp4 (reuses the 11/12 cutter with f1812 paths).
Keeps every sentence; long pauses (>0.6 s) trimmed; stutter 'tolong ... tolong' and 'so' before 'itu sahaja' removed.
usage: python3 -I cut1812.py [--rough|--hq]"""
import json, os, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
import cuts as cu

cu.W = "/home/user/Hyperframes/f1812"
cu.OUT = "/home/user/Hyperframes/assets/footage/f1812"
# silences (silencedetect -38 dB, >0.6 s) in source time
PAUSES = [(4.68, 5.33), (12.30, 13.00), (14.71, 15.64), (16.69, 17.30), (20.73, 21.42), (35.70, 36.40), (38.74, 39.37),
          (40.26, 40.87), (42.36, 43.09), (44.22, 45.83), (57.03, 57.82), (60.12, 60.77), (77.63, 78.26), (85.48, 86.19),
          (92.62, 93.27), (93.66, 94.33), (98.07, 99.31), (103.61, 104.43)]
DROPS = [(66.54, 67.86),     # first "tolong" + pause (repeated straight after)
         (107.42, 108.21)]   # pause + "so" before "itu sahaja"
gaps = sorted([(a + 0.15, b - 0.12) for a, b in PAUSES] + DROPS)
keep, s = [], 0.05
for a, b in gaps:
    keep.append(("7971", s, a, "")); s = b
keep.append(("7971", s, 114.30, "cta"))
cu.CUTS["x"] = keep
cu.DROPS.pop("x", None)

if __name__ == "__main__":
    os.makedirs(f"{cu.W}/edit", exist_ok=True)
    segs, dur = cu.segs_for("x")
    json.dump({"segments": segs, "duration": dur}, open(f"{cu.W}/edit/segs_x.json", "w"), indent=1)
    print(f"x: {len(segs)} pieces, {dur:.2f}s")
    if "--rough" in sys.argv or "--hq" in sys.argv:
        print(cu.render("x", segs, "--hq" in sys.argv))
