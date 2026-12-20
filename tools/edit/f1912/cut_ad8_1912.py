"""19/12 commercial, story 8 ("Kerusi Paling Mahal", user's brief): adprep8/v1..v4 (prep_ad8.sh) ->
assets/footage/f1912/ad8_aroll.mp4 (+ ad8_flash.mp4, the flashback alone and silent, for its own Film Memory grade; ad8_tail.m4a, klip 4's music
tail for the end card).

Cut (~56 s):
  klip 1 from 0.7 s (empty reception trimmed), Mak finds the red chair, "Kenapa simpan kerusi buruk ni?", Nur smiles
  -> 1.0 s dissolve (picture and sound) into klip 2, the warung flashback in the rain (to 14.6, its glow ends the memory)
  -> 0.6 s dissolve back to klip 3: Mak Som arrives, "Dulu Mak Som bagi Nur tempat belajar...", her tears
  -> hard cut to klip 4: Mak wipes her tears, "...lima lagi kerusi macam ni." - a 0.5 s held beat (first frame of the next
     shot, bed sound from the clip) so the punchline lands - "Nak semua sekali tak?", laughter, the group with the chair;
     cut at 13.3 before the clip's own fade.
Writes f1912/edit/segs_ad8.json (beat -> output time, source in).
usage: python3 -I cut_ad8_1912.py"""
import json, subprocess

W = "/home/user/Hyperframes/f1912"
OUT = "/home/user/Hyperframes/assets/footage/f1912"
V = lambda n: f"{W}/adprep8/v{n}.mp4"
ENC = ["-c:v", "libx264", "-crf", "16", "-preset", "fast", "-g", "30", "-r", "30",
       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
A = (1, 0.7, 15.0)     # klip 1
B = (2, 0.0, 14.6)     # klip 2 (flashback)
C = (3, 0.0, 14.6)     # klip 3
D1 = (4, 0.0, 5.5)     # klip 4 up to "...kerusi macam ni."
HOLD, HOLD_SND = 0.5, 1.8   # held beat; its sound is klip 4 1.8-2.3 (music bed between words)
D2 = (4, 5.5, 13.3)    # "Nak semua sekali tak?" -> laughter -> group shot
X1, X2 = 1.0, 0.6      # dissolves A->B, B->C

if __name__ == "__main__":
    d = lambda s: s[2] - s[1]
    tB = d(A) - X1
    tC = tB + d(B) - X2
    tD1 = tC + d(C)
    tH = tD1 + d(D1)
    tD2 = tH + HOLD
    total = tD2 + d(D2)
    trim = lambda i, s: (f"[{i}:v]trim={s[1]}:{s[2]},setpts=PTS-STARTPTS,fps=30,format=yuv420p,settb=1/30[v{i}];"
                         f"[{i}:a]atrim={s[1]}:{s[2]},asetpts=PTS-STARTPTS[a{i}];")
    fc = (trim(0, A) + trim(1, B) + trim(2, C) + trim(3, D1) + trim(4, D2) +
          f"[5:v]trim=5.5:5.534,setpts=PTS-STARTPTS,fps=30,format=yuv420p,tpad=stop_mode=clone:stop_duration={HOLD},"
          f"trim=0:{HOLD},setpts=PTS-STARTPTS,settb=1/30[vh];"
          f"[5:a]atrim={HOLD_SND}:{HOLD_SND + HOLD},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={HOLD - 0.05}:d=0.05[ah];"
          f"[v0][v1]xfade=transition=fade:duration={X1}:offset={tB:.3f}[vab];"
          f"[vab][v2]xfade=transition=fade:duration={X2}:offset={tC:.3f}[vabc];"
          f"[a0][a1]acrossfade=d={X1}:c1=tri:c2=tri[aab];[aab][a2]acrossfade=d={X2}:c1=tri:c2=tri,afade=t=out:st={tD1 - 0.04:.3f}:d=0.04[aabc];"
          f"[a3]afade=t=in:d=0.03,afade=t=out:st={d(D1) - 0.04:.3f}:d=0.04[a3f];[a4]afade=t=in:d=0.03[a4f];"
          f"[vabc][aabc][v3][a3f][vh][ah][v4][a4f]concat=n=4:v=1:a=1[v][a]")
    ins = sum([["-i", V(s[0])] for s in (A, B, C, D1, D2)], []) + ["-i", V(4)]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]"] + ENC +
                   ["-movflags", "+faststart", f"{OUT}/ad8_aroll.mp4"], check=True)
    # flashback alone, silent - laid over the a-roll with the Film Memory grade, aligned to its start
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{B[1]}", "-t", f"{d(B):.3f}", "-i", V(2), "-an",
                    "-vf", "fps=30"] + ENC[:-10] + ["-movflags", "+faststart", f"{OUT}/ad8_flash.mp4"], check=True)
    # klip 4's own music tail after the cut (13.3 -> its fade), carried under the end card
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{D2[2]}", "-i", V(4), "-vn", "-af", "afade=t=in:d=0.04",
                    "-c:a", "aac", "-b:a", "192k", f"{OUT}/ad8_tail.m4a"], check=True)
    segs = [("klip1", A, 0.0), ("flash", B, tB), ("klip3", C, tC), ("klip4a", D1, tD1), ("klip4b", D2, tD2)]
    json.dump({"segments": [{"clip": f"r{s[0]}", "beat": b, "src_in": s[1], "src_out": s[2], "out_in": round(t, 3)} for b, s, t in segs],
               "hold": {"out_in": round(tH, 3), "dur": HOLD}, "dissolves": [X1, X2], "duration": round(total, 3)},
              open(f"{W}/edit/segs_ad8.json", "w"), indent=1)
    for b, s, t in segs:
        print(f"{t:6.2f}  {b}")
    print(f"total {total:.2f}s")
