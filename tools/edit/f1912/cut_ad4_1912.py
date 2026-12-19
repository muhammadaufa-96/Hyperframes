"""19/12 commercial, story 4 ("Janji Pukul 9", user's script): adprep4/s1..s3 (prep_ad4.sh) -> assets/footage/f1912/ad4_aroll.mp4.
Script order, clips used whole (hard cuts, no transitions); only the static tail after the blind is down is dropped.
Writes f1912/edit/segs_ad4.json with each piece's output time.
usage: python3 -I cut_ad4_1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
# (clip, in, out, beat)
SEGS = [  # (clip, in, out, beat); clip "jN" -> adprep4/sN.mp4; pieces split on the clips' own shot changes
    ("j1", 0.000, 4.958, "wait"),     # night rain, Dr. Nur at the window, phone to her chest
    ("j1", 4.958, 9.958, "flash"),    # dreamy flashback: batik man from behind - "Esok saya datang. Janji."
    ("j1", 9.958, 15.000, "call"),    # she calls, no answer, a tear
    ("j2", 0.000, 4.958, "knock"),    # morning, a knock, she goes to the door
    ("j2", 4.958, 9.625, "door"),     # backlit hero at the door - "Awak... betul-betul datang."
    ("j2", 9.625, 15.000, "watch"),   # the watch at 9:00, "Saya kata pukul 9, kan?", hand on her chest
    ("j3", 0.000, 4.958, "twist"),    # he turns: Bos Lan, gold tooth, stuffs the deposit in his batik, runs
    ("j3", 4.958, 10.125, "plan"),    # present: plan on the table, workers plastering, she wipes tears and laughs
    ("j3", 10.125, 14.300, "blind"),  # Bos Lan peeks from the pillar, she pulls the blind down on him
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad4_parts"; os.makedirs(tmp, exist_ok=True); os.makedirs(f"{W}/edit", exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/adprep4/s{c[1]}.mp4",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", p], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad4_aroll.mp4"], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-sseof", "-0.15", "-i", f"{OUT}/ad4_aroll.mp4", "-frames:v", "1", "-q:v", "2",
                    f"{OUT}/last_ad4.jpg"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad4.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
