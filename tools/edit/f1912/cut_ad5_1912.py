"""19/12 commercial, story 5 ("Cantik Luar Je", user's script): adprep5/t1..t3 (prep_ad5.sh) -> assets/footage/f1912/ad5_aroll.mp4.
Script order: flash-forward hook (klip 2's cracking corridor wall, 2 s, silent - SFX added in the build), then the same 2 s
reversed at 2x as a tape rewind (1 s, silent; also written alone as ad5_rewind.mp4 for the VHS-treated overlay), then klip 1,
klip 2, klip 3 near-whole with hard cuts on the clips' own shot changes. Only static tails are trimmed (~44 s total).
Writes f1912/edit/segs_ad5.json with each piece's output time.
usage: python3 -I cut_ad5_1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
# (clip, in, out, beat, mode); clip "kN" -> adprep5/tN.mp4; mode: "" normal, "mute" silent, "rev" reversed 2x silent
SEGS = [
    ("k2", 0.500, 2.500, "hook", "mute"),      # flash-forward: corridor wall cracks top to bottom, plaster falls
    ("k2", 0.500, 2.500, "rewind", "rev"),     # same shot rewound fast - "3 minggu sebelum..."
    ("k1", 0.000, 5.500, "lux", ""),           # gold clinic; Bos Lan: "Cantik kan, doktor? Murah lagi!"
    ("k1", 5.542, 9.875, "enter", ""),         # contractor walks in: "Saya check dulu ikut CKAPS, ya."
    ("k1", 9.875, 13.000, "sweat", ""),        # Bos Lan close-up, grin twitches, sweat
    ("k2", 0.000, 2.500, "corridor", ""),      # "Laluan tak cukup 1200." - the wall cracks
    ("k2", 2.500, 5.250, "short", ""),         # Bos Lan, shorter, next to Dr. Nur
    ("k2", 5.250, 7.500, "doorw", ""),         # tape across the door frame, it cracks: "Lebar pintu tak cukup."
    ("k2", 7.500, 10.083, "toilet", ""),       # toilet, bare wall: "Toilet pesakit takde grab bar. Pintu kecik."
    ("k2", 10.083, 12.708, "sink", ""),        # torch under the sink, flexible hose pops off: "Paip outlet guna flexible..."
    ("k2", 12.708, 14.400, "tin", ""),         # palm-sized Bos Lan dives into the paint tin
    ("k3", 0.000, 4.958, "ruin", ""),          # wrecked clinic; "Kita buat betul, dari pelan."
    ("k3", 4.958, 9.167, "rebuilt", ""),       # rebuilt clinic, Dr. Nur relieved
    ("k3", 9.167, 14.000, "peek", ""),         # tiny Bos Lan peeks out of the tin; her foot shuts the lid
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad5_parts"; os.makedirs(tmp, exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat, mode) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"; src = f"{W}/adprep5/t{c[1]}.mp4"
        if mode == "rev":
            d = d / 2
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", src,
                   "-f", "lavfi", "-t", f"{d:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
                   "-filter_complex", "[0:v]reverse,setpts=0.5*PTS,fps=30[v]", "-map", "[v]", "-map", "1:a", "-shortest"] + ENC + [p]
        else:
            af = "volume=0" if mode == "mute" else f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04"
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src,
                   "-vf", "fps=30", "-af", af] + ENC + [p]
        subprocess.run(cmd, check=True)
        if mode == "rev":
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", p, "-an", "-c:v", "copy", "-movflags", "+faststart",
                            f"{OUT}/ad5_rewind.mp4"], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad5_aroll.mp4"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad5.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
