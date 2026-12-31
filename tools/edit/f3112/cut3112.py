"""31/12: cut list for the year-end video (IMG_8542). usage: cut3112.py [--draft]  -> f3112/pg/vid/draf.mp4 (540p, cuts only, no graphics)"""
import json, subprocess, sys
W = "/home/user/Hyperframes/f3112"
C = [(11.50, 17.60, "HOOK aku pun tak sangka"), (1.34, 3.72, "2026 tahun transisi"), (4.14, 4.86, "untuk aku"), (5.18, 7.58, "banyak perkara berlaku"), (8.16, 9.42, "pada tahun 2026 ni"),
     (17.76, 18.12, "dan"), (18.46, 20.30, "satu kata"), (20.84, 28.18, "Alhamdulillah, terima kasih Tuhan"), (28.18, 34.08, "2027 lebih baik"), (34.36, 36.52, "terus sukses"),
     (38.40, 46.10, "menutup tirai, Perak"), (48.15, 48.90, "sekarang ni"), (50.15, 51.15, "tengah buat kaunter"), (62.05, 63.50, "dan dekat sini"), (69.70, 73.08, "custom meja bulat"), (73.70, 81.10, "site Cheras Permaisuri, meja makan"),
     (85.25, 86.80, "ini adalah"), (87.38, 90.60, "sinki klinik Perak"), (96.12, 97.10, "insyaAllah"), (98.32, 101.32, "2027 fly lebih jauh"),
     (116.90, 118.72, "akhir kata"), (119.60, 120.44, "kepada siapa yang"), (120.66, 124.44, "tengok, aku doakan 2027"), (124.62, 125.56, "maju ke hadapan"), (126.05, 126.44, "terus"), (127.26, 129.66, "tercapai azam"), (130.40, 138.60, "doakan aku dan tim"), (138.60, 140.22, "itu sahaja"), (140.46, 145.70, "see you in 2027")]
F = [(round(a * 30), round(b * 30), n) for a, b, n in C]
if __name__ == "__main__":
    t = 0
    for a, b, n in F: print(f"{t / 30:6.2f}  {(b - a) / 30:5.2f}  {n}"); t += b - a
    print("total", round(t / 30, 2))
    v = ";".join(f"[0:a]atrim=start_sample={a * 1600}:end_sample={b * 1600},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={(b - a) / 30 - .03:.3f}:d=0.03[a{i}]" for i, (a, b, _) in enumerate(F)) + ";" + "".join(f"[a{i}]" for i in range(len(F))) + f"concat=n={len(F)}:v=0:a=1"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{W}/audio/8542_gate.wav", "-filter_complex", v, f"{W}/wav/draf.wav"], check=True)
    if "--draft" in sys.argv:
        P = []
        for k, p in enumerate((F[:1], F[1:])):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{W}/sdr/8542.mp4", "-an", "-vf", "select='" + "+".join(f"between(n,{a},{b - 1})" for a, b, _ in p) + "',setpts=N/30/TB,scale=540:-2,drawtext=text='DRAF':fontsize=26:fontcolor=white@0.8:x=w-tw-20:y=20", "-r", "30", "-c:v", "libx264", "-crf", "27", "-preset", "veryfast", "-pix_fmt", "yuv420p", f"{W}/edit/d{k}.mp4"], check=True); P.append(f"file 'd{k}.mp4'")
        open(f"{W}/edit/d.txt", "w").write("\n".join(P))
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/edit/d.txt", "-i", f"{W}/wav/draf.wav", "-i", "/home/user/Hyperframes/assets/footage/f3112/music.wav", "-filter_complex", "[2:a]aformat=channel_layouts=stereo,volume=-7dB[m];[1:a]aformat=channel_layouts=stereo,asplit[a][k];[m][k]sidechaincompress=threshold=0.05:ratio=3:attack=30:release=600[d];[a][d]amix=2:normalize=0,alimiter=limit=0.85:level=0[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", f"{W}/pg/vid/draf.mp4"], check=True)
