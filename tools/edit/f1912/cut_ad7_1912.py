"""19/12 commercial, story 7 ("Pinterest vs Bajet", user's script): adprep7/w1..w3 (prep_ad7.sh) ->
assets/footage/f1912/ad7_aroll.mp4. The three clips already follow the script (Pinterest swipes, Aiman ageing; the budget,
the contractor at the door with the 3D design; Aiman young again, then the rooftop pool and the faint onto the sofa), so
each is used whole with a hard cut between them, as the script's timeline asks; only static tails are trimmed (~43.5 s).
Writes f1912/edit/segs_ad7.json.
usage: python3 -I cut_ad7_1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
# (clip, in, out, beat); clip "pN" -> adprep7/wN.mp4
SEGS = [
    ("p1", 0.000, 15.000, "p1"),   # keys + "save sikit idea"; phone 3/6/9, Aiman older at 4/7/10; old two-shot 12.08
    ("p2", 0.000, 14.500, "p2"),   # old Aiman + calculator, "Lima puluh... ribu"; door 4.96; contractor + tablet 8.17
    ("p3", 0.000, 14.000, "p3"),   # young again ~2.2, hug; rooftop pool line, white at ~9.5; falls onto the sofa ~11.8
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad7_parts"; os.makedirs(tmp, exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/adprep7/w{c[1]}.mp4",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04"] + ENC + [p], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad7_aroll.mp4"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad7.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
