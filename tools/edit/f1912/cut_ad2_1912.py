"""19/12 commercial, story 2 (hantu layout): four Higgsfield clips (f1912/ads2/d1..d4.mp4, prepped by prep_ad2.sh) -> assets/footage/f1912/ad2_aroll.mp4.
Story order d1 d2 d4 d3; cuts land on natural shot changes; only the floor shot and transition frames are dropped.
Writes f1912/edit/segs_ad2.json with each piece's output time.
usage: python3 -I cut_ad2_1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
# (clip, in, out, beat)
SEGS = [  # cut only on the clips' own shot changes (scdet); a shot may lose its head or tail, never its middle
    ("d1", 0.500, 3.500, "night"),      # late night, doctor reading the floor plans
    ("d1", 3.500, 4.967, "close"),      # close-up, lamp
    ("d1", 4.967, 9.433, "wind"),       # plans flutter, she turns, scared
    ("d1", 10.300, 15.000, "ghost"),    # door: the bloody ghost - "Bilik tak cukup saiz..."
    ("d2", 1.400, 4.933, "scream"),     # screams (sink shot at the head dropped)
    ("d2", 4.933, 10.033, "chase"),     # paper ghost with red X marks chases her
    ("d2", 10.033, 13.600, "faint"),    # looks up, faints on the chairs (static tail dropped)
    ("d4", 0.000, 5.000, "enter"),      # hero entrance: the door bursts open, Enoxin walks in with the blueprints (kept whole, user's call)
    ("d4", 5.000, 9.967, "plan"),       # faces the ghost, plan glows - "Ikut garis panduan CKAPS"
    ("d4", 9.967, 11.100, "measure"),   # measures it
    ("d4", 11.100, 13.800, "boom"),     # ghost explodes into paper, paper settles (fade to black over the tail)
    ("d3", 0.000, 2.267, "wake"),       # morning, she wakes up (fades in from black)
    ("d3", 2.267, 5.000, "doc"),        # the document, reads it, happy
    ("d3", 5.000, 6.933, "coffee"),     # he drinks coffee
    ("d3", 7.400, 10.133, "sweep"),     # sweeps the tiny ghost doll into the dustpan
    ("d3", 10.767, 12.267, "laugh"),    # she laughs
    ("d3", 12.267, 15.000, "both"),     # both laughing
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad2_parts"; os.makedirs(tmp, exist_ok=True); os.makedirs(f"{W}/edit", exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/adprep2/q{c[1]}.mp4",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", p], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad2_aroll.mp4"], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-sseof", "-0.15", "-i", f"{OUT}/ad2_aroll.mp4", "-frames:v", "1", "-q:v", "2",
                    f"{OUT}/last_ad2.jpg"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad2.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
