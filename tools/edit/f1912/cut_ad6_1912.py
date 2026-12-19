"""19/12 commercial, story 6 ("Cari Kontraktor Sejati", user's script): adprep6/u1..u3 (prep_ad6.sh) ->
assets/footage/f1912/ad6_aroll.mp4. The three clips already follow the script (show open + Calon 1 voice note + trapdoor;
Bos Lan "Boleh!" + trapdoor, Calon 3 upside-down plan; Calon 4 with BQ + match, Bos Lan carried off), so each is used
whole with a hard cut between them; only the static tails are trimmed (~44 s). Writes f1912/edit/segs_ad6.json.
usage: python3 -I cut_ad6_1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
# (clip, in, out, beat); clip "mN" -> adprep6/uN.mp4
SEGS = [
    ("m1", 0.000, 15.000, "m1"),   # show open, Calon 1 voice note, lights down, buzzer 12.23, trapdoor 12.75
    ("m2", 0.000, 14.750, "m2"),   # Bos Lan "Boleh!" x3, trapdoor ~7.0; Calon 3 (8.125) upside-down plan, face-palm
    ("m3", 0.000, 14.600, "m3"),   # Calon 4 + BQ, heart button 8.1, confetti; Bos Lan carried off (11.25)
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad6_parts"; os.makedirs(tmp, exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/adprep6/u{c[1]}.mp4",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04"] + ENC + [p], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad6_aroll.mp4"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad6.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
