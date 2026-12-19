"""19/12 commercial: tight cut of the four Higgsfield clips (f1912/ads/c1..c4.mp4) -> assets/footage/f1912/ad_aroll.mp4.
Story order c4 c3 c1 c2 (the user's order: takeover + handover third, the call-Enoxin aftercare last); cuts land on natural shot changes; only the floor shot and transition frames are dropped.
Writes f1912/edit/segs_ad.json with each piece's output time.
usage: python3 -I cut_ad1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
# (clip, in, out, beat)
SEGS = [  # cut only on the clips' own shot changes (scdet); continuous takes stay whole
    ("c4", 0.000, 4.500, "deal"),       # "Dua minggu siap, Doktor!" + grin with the envelope
    ("c4", 5.933, 9.800, "phone"),      # doctor checks the phone (floor / feet shot 4.5-5.9 dropped)
    ("c4", 10.000, 12.800, "vanish"),   # contractor fades into the wall
    ("c3", 0.000, 4.000, "ceiling"),    # peels off the wall, escapes through the ceiling
    ("c3", 4.000, 5.600, "search"),     # doctor searching
    ("c3", 5.600, 7.500, "plants"),     # hides in the plants
    ("c3", 7.500, 10.100, "wheelchair"),  # escapes in a wheelchair
    ("c3", 10.433, 15.000, "rain"),     # site leaking, doctor kneels, cries
    ("c1", 0.300, 2.500, "clock"),      # 9 o'clock
    ("c1", 2.500, 8.000, "handover"),   # walks in, hands over the file
    ("c1", 8.000, 15.000, "read"),      # reads, happy tears, hugs the file, he smiles
    ("c2", 1.000, 14.800, "desk"),      # aftercare, one continuous take: something broken, she calls "Enoxin!", he pops up at once, both laugh
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad_parts"; os.makedirs(tmp, exist_ok=True); os.makedirs(f"{W}/edit", exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/adprep/p{c[1]}.mp4",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", p], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad_aroll.mp4"], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-sseof", "-0.15", "-i", f"{OUT}/ad_aroll.mp4", "-frames:v", "1", "-q:v", "2",
                    f"{OUT}/last_ad.jpg"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
