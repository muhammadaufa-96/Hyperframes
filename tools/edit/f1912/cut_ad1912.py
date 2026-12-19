"""19/12 commercial: tight cut of the four Higgsfield clips (f1912/ads/c1..c4.mp4) -> assets/footage/f1912/ad_aroll.mp4.
Story order c4 c3 c2 c1; only the moving / story beats are kept (no floor shots, no long static holds).
Writes f1912/edit/segs_ad.json with each piece's output time.
usage: python3 -I cut_ad1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
# (clip, in, out, beat)
SEGS = [
    ("c4", 0.00, 3.60, "deal"),       # "Dua minggu siap, Doktor!" + grin with the envelope
    ("c4", 6.00, 8.90, "phone"),      # doctor checks the phone
    ("c4", 9.50, 12.00, "vanish"),    # contractor fades into the wall
    ("c3", 0.20, 3.60, "ceiling"),    # peels off the wall, escapes through the ceiling
    ("c3", 4.20, 5.30, "search"),     # doctor searching
    ("c3", 5.60, 7.20, "plants"),     # hides in the plants
    ("c3", 7.60, 9.80, "wheelchair"),  # escapes in a wheelchair
    ("c3", 10.40, 11.50, "rain"),     # site leaking, doctor on her knees
    ("c3", 13.10, 14.90, "cry"),      # close-up crying
    ("c2", 1.40, 4.20, "stress"),     # stressed at the clinic desk
    ("c2", 4.30, 7.00, "arrive"),     # Team Enoxin arrives with the toolbox
    ("c2", 10.00, 11.60, "laugh"),    # both laughing
    ("c1", 0.60, 2.30, "clock"),      # 9 o'clock
    ("c1", 2.50, 5.50, "handover"),   # walks in, hands over the file
    ("c1", 8.00, 9.60, "read"),       # she reads it
    ("c1", 10.00, 12.00, "tears"),    # happy tears, hugs the file
    ("c1", 12.60, 15.00, "smile"),    # looks up, he smiles to camera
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
