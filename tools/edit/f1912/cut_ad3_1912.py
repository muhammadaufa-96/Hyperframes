"""19/12 commercial, story 3 ("Pemeriksa Paling Garang", user's script): Higgsfield clips prepped by prep_ad3.sh
(adprep3/r3 = arrival, r4 = the replacement inspection clip, r2 = verdict) -> assets/footage/f1912/ad3_aroll.mp4.
Script order: car first, then "Dia dah sampai", then she walks in; inspection; verdict. Hard cuts on the clips' own shot changes.
Writes f1912/edit/segs_ad3.json with each piece's output time.
usage: python3 -I cut_ad3_1912.py"""
import json, os, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
# (clip, in, out, beat)
SEGS = [  # (clip, in, out, beat); clip "eN" -> adprep3/rN.mp4
    ("e3", 4.633, 9.767, "car"),      # car door, heels, she rises, sunglasses, the shawl lifts in the wind
    ("e3", 0.300, 4.633, "wait"),     # inside: Dr. + Bang Fasz frozen at the door - "Dia dah sampai." (src 1.4-3.4)
    ("e3", 9.767, 14.500, "enter"),   # she pushes the glass door and walks in; Bang Fasz swallows
    ("e4", 0.000, 3.500, "dust"),     # finger along the counter, Dr. holds her breath
    ("e4", 3.500, 7.000, "knock"),    # knocks, ear to the wall; Bang Fasz's eye twitch
    ("e4", 7.000, 10.800, "level"),   # spirit level out of the handbag, bubble dead centre, suspicious squint
    ("e4", 10.800, 15.000, "sink"),   # flat on the floor under the sink with a phone torch; Dr. bites her nails
    ("e2", 0.300, 5.500, "verdict"),  # rises, silence, then the smile - "Siapa buat ni? Rumah mak pun nak buat macam ni."
    ("e2", 5.500, 9.933, "kahwin"),   # "Dah kahwin belum?" - Bang Fasz panics at camera
    ("e2", 9.933, 15.000, "ring"),    # the wedding ring, "Alaa...", everyone laughs
]

if __name__ == "__main__":
    tmp = f"{W}/edit/ad3_parts"; os.makedirs(tmp, exist_ok=True); os.makedirs(f"{W}/edit", exist_ok=True)
    lst, out, t = [], [], 0.0
    for i, (c, a, b, beat) in enumerate(SEGS):
        d = b - a; p = f"{tmp}/{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/adprep3/r{c[1]}.mp4",
                        "-vf", "fps=30", "-af", f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", p], check=True)
        lst.append(f"file '{p}'")
        out.append({"clip": c, "beat": beat, "src_in": a, "src_out": b, "out_in": round(t, 3)})
        t += d
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{OUT}/ad3_aroll.mp4"], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-sseof", "-0.15", "-i", f"{OUT}/ad3_aroll.mp4", "-frames:v", "1", "-q:v", "2",
                    f"{OUT}/last_ad3.jpg"], check=True)
    json.dump({"segments": out, "duration": round(t, 3)}, open(f"{W}/edit/segs_ad3.json", "w"), indent=1)
    for s in out:
        print(f'{s["out_in"]:6.2f}  {s["clip"]} {s["beat"]}')
    print(f"total {t:.2f}s")
