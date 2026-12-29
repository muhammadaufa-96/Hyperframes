"""30/12: cut lists for two clinic renovation videos -> assets/footage/f3012/aroll_<w>.mp4 (cutter from 23/12). The first piece is the hook, moved to the front.
n: Reno 11 malam - 7 pagi (IMG_8500) · b: Bos kena pandai semua? (IMG_8507).   usage: python3 cut3012.py [n b] [--audio|--hq]"""
import json, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import cut2312 as c23
cu = c23.cu
cu.W = c23.W = W = "/home/user/Hyperframes/f3012"
cu.OUT = "/home/user/Hyperframes/assets/footage/f3012"
L = {
"n": ("8500", [
    (64.84, 67.95, "HOOK: hanya ada masa daripada pukul 11"), (68.30, 70.92, "malam sampai 7 pagi"),
    (0.45, 3.55, "okay guys sekarang ni"), (5.25, 7.15, "dah pukul 12 malam lebih"), (7.93, 17.30, "kita berada dekat mana, klinik lama"),
    (17.50, 22.20, "20 tahun, enhance rupa"), (22.88, 23.50, "wajah dia"), (23.80, 24.96, "jadi lebih cantik"), (25.28, 27.90, "persediaan 2027"), (31.30, 33.10, "tim kita tengah buat"),
    (34.55, 35.92, "cabaran yang"), (36.03, 38.70, "paling besar"), (39.48, 41.30, "ialah kita nak kena"), (42.42, 42.92, "buat"), (43.33, 44.72, "makeover klinik ni"), (45.15, 48.65, "tapi tak boleh ganggu"),
    (49.20, 51.30, "client request"), (51.50, 54.00, "operasi tetap jalan"), (54.35, 56.70, "lagi mencabar"), (57.45, 59.30, "klinik ni dia buka"), (60.28, 64.00, "setiap hari, tutup 11 malam"),
    (71.62, 73.22, "aku sebenarnya kan"), (73.40, 74.40, "suka"), (75.12, 77.25, "bisnes klinik ni"), (77.42, 78.98, "sebab apa tau"), (81.86, 83.10, "pukul 7 je"), (83.36, 84.12, "klinik ni"), (84.50, 85.60, "dah ramai orang"),
    (86.20, 86.95, "beratur"), (87.45, 88.80, "nak dapatkan perkhidmatan"), (89.05, 91.98, "mungkin salah satunya"), (93.22, 95.82, "bertapak dekat sini"), (95.92, 96.48, "bagus"),
    (99.08, 101.92, "nanti aku share"), (102.33, 103.78, "macam mana kita orang"), (105.50, 107.58, "susun rancang"), (107.88, 109.98, "okay itu saja"), (110.12, 111.50, "assalamualaikum")]),
"b": ("8507", [
    (8.98, 10.68, "HOOK: ini tak pandai cakap je"), (10.82, 13.36, "suruh buat kerja barai"),
    (3.52, 5.74, "kata CEO business renovation"), (5.94, 7.93, "kena pandai semua benda"), (8.32, 8.80, "kan"), (13.68, 14.18, "haa"), (14.46, 16.85, "suruh buat wiring"), (16.98, 18.20, "so macam mana tu"),
    (26.20, 28.78, "adakah kita kata owner"), (29.18, 31.82, "ataupun bos ni"), (32.20, 33.44, "jawapan"), (33.86, 35.05, "aku adalah"), (35.34, 39.25, "tak perlu pandai semua"), (40.47, 41.06, "jadi"), (41.17, 42.41, "hasil-hasil kerja"), (43.48, 47.76, "yang lebih halus"),
    (50.24, 52.86, "bahagian kayu"), (53.08, 54.14, "wiring, wireman"), (56.31, 57.62, "orang wireman buat"), (58.02, 59.00, "partition"), (59.04, 61.66, "ceiling"), (63.08, 72.15, "serahkan kepada ahlinya"), (72.25, 73.80, "setiap pekerja"), (73.88, 81.15, "hasil tangan berbeza"),
    (81.20, 84.20, "kemahiran leader"), (84.30, 88.15, "setiap ketua, contoh aku"), (88.78, 92.76, "bukit changgang"), (96.25, 99.18, "ini siling lama"), (99.34, 101.30, "ganti baru"), (101.48, 103.66, "lantai juga"),
    (103.94, 107.86, "luar pun, cabaran"), (112.05, 124.40, "makeover, tak ganggu operasi"), (125.00, 126.52, "klien bising"), (126.58, 129.66, "rugi"), (129.76, 134.26, "bagi yang terbaik"), (134.34, 136.55, "adakah benda ni"), (136.84, 140.25, "nak serah kepada carpenter"),
    (140.42, 144.68, "itu saja perkongsian"), (145.00, 148.24, "like share follow"), (149.52, 151.30, "see you")]),
}
for w, (clip, x) in L.items():
    cu.CUTS[w] = [(clip, *y) for y in x]
cu.DROPS.clear()

def render(w, segs):
    """Hook and the rest in two passes: the hook comes from later in the clip, and select only plays in file order."""
    c = L[w][0]; h = 2; tmp = f"{W}/cut/v_{w}"; parts = []
    ff = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    for n, p in enumerate((segs[:h], segs[h:])):
        a0 = p[0]["f"][0]      # seek to the first piece, then count frames from there; pictures come from the blurred copy (logoblur.py)
        f = "[0:v]select='" + "+".join(f"between(n,{x['f'][0] - a0},{x['f'][1] - a0 - 1})" for x in p) + "',setpts=N/30/TB[v]"      # one select, no branches: 38 trims queue frames until memory runs out
        subprocess.run([*ff, "-ss", f"{a0 / 30:.5f}", "-i", f"{W}/sdr/{c}_b.mp4", "-filter_complex", f, "-map", "[v]", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-g", "30", "-keyint_min", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", f"{tmp}_{n}.mp4"], check=True)
        parts.append(f"file '{tmp}_{n}.mp4'")
    open(f"{tmp}.txt", "w").write("\n".join(parts))
    f = ";".join(f"[1:a]atrim=start_sample={x['f'][0] * 1600}:end_sample={x['f'][1] * 1600},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={(x['f'][1] - x['f'][0]) / 30 - 0.03:.4f}:d=0.03[a{i}]" for i, x in enumerate(segs))
    f += ";" + "".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1[a]"
    subprocess.run([*ff, "-f", "concat", "-safe", "0", "-i", f"{tmp}.txt", "-i", f"{W}/audio/{c}_clean.wav", "-filter_complex", f, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f"{cu.OUT}/aroll_{w}.mp4"], check=True)


if __name__ == "__main__":
    for w in [x for x in sys.argv[1:] if x in L] or L:
        segs, dur = c23.frames(cu.segs_for(w)[0])
        json.dump({"segments": segs, "duration": dur}, open(f"{W}/edit/segs_{w}.json", "w"), indent=1)
        print(f"{w}: {len(segs)} pieces, {dur:.2f}s")
        if "--audio" in sys.argv:
            f = "".join(f"[0]atrim={x['src_in']}:{x['src_out']},asetpts=N/SR/TB[a{i}];" for i, x in enumerate(segs))
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{W}/audio/{L[w][0]}_clean.wav", "-filter_complex", f + "".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1", "-ar", "16000", f"{W}/wav/aroll_{w}.wav"], check=True)
        if "--hq" in sys.argv:
            render(w, segs)
