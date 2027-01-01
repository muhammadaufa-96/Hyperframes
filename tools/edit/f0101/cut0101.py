"""1/1: cut lists for three videos from the Seri Iskandar clinic -> assets/footage/f0101/aroll_<w>.mp4 (cutter from 30/12).
t: Pemulaan tahun baru (IMG_8568) · k: Kabinet (IMG_8580) · c: Klinik siap tapi CKAPS reject (IMG_8579). The number after the clip = pieces lifted to the front.
usage: python3 cut0101.py [t k c] [--audio|--hq]"""
import json, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import cut2312 as c23
cu = c23.cu
cu.W = c23.W = W = "/home/user/Hyperframes/f0101"
cu.OUT = "/home/user/Hyperframes/assets/footage/f0101"
L = {
"t": ("8568", 1, [
    (9.22, 14.02, "HOOK: pemulaan tahun baru"), (0.0, 9.22, "welcome 2027"), (14.02, 17.55, "sekarang aku berada"), (17.55, 21.02, "dah nak handover"), (21.02, 22.60, "so inilah dia"), (24.05, 28.38, "yang kita makeover"),
    (28.38, 30.62, "video lama"), (30.62, 33.30, "yang sekarang"), (33.45, 35.00, "inilah dia 2"), (42.20, 46.25, "contoh kilang"), (52.30, 56.95, "big boss"), (61.25, 64.72, "masa terdekat"), (64.72, 66.10, "gp klinik"),
    (66.35, 70.98, "bantu doktor"), (70.98, 72.70, "follow ckaps"), (73.15, 78.00, "kalau korang"), (78.20, 80.35, "selain klinik"), (80.45, 82.80, "spa butik"), (83.38, 88.40, "contact je"), (88.70, 92.05, "itu sahaja"), (92.10, 97.25, "post akan datang")]),
"k": ("8580", 1, [
    (87.85, 92.50, "HOOK: rosak cacat pecah"), (0.0, 3.47, "progress kabinet"), (3.70, 8.32, "dari kilang"), (8.42, 11.55, "installation"), (11.82, 13.12, "seri iskandar"), (13.68, 20.38, "kabinet pertama"), (21.12, 23.40, "requirement"),
    (24.10, 27.02, "kabinet kita"), (27.60, 30.20, "touch up sikit"), (32.25, 35.08, "aku kena"), (35.60, 39.70, "quality sop"), (39.85, 45.08, "kilang kita"), (46.48, 50.16, "so far so good"), (50.78, 53.95, "yang kedua"), (54.38, 57.10, "custom juga"),
    (58.00, 60.32, "klien request"), (60.45, 64.02, "terengganu"), (64.42, 67.98, "bentuk sama"), (68.15, 71.77, "ikut sizing"), (71.90, 76.25, "laluan 1200"), (77.08, 79.20, "lampu"), (79.55, 82.02, "nak check"), (82.05, 86.72, "hujung formica"), (93.15, 95.20, "makin better"),
    (95.22, 97.92, "depan improve"), (98.00, 100.65, "touch up lagi"), (101.55, 105.35, "nanti aku share"), (105.80, 110.62, "formica pecah"), (113.45, 119.14, "closet"), (120.65, 126.45, "jangan lupa"), (128.60, 131.00, "see you")]),
"c": ("8579", 0, [
    (0.0, 2.74, "klinik dah siap"), (3.10, 8.06, "doktor tak boleh guna"), (9.50, 16.45, "tukang dah ikut"), (16.55, 19.02, "kenapa reject"), (21.28, 23.90, "perak"), (24.42, 25.64, "kita makeover"), (25.90, 31.38, "klinik lama"), (32.15, 35.18, "rupa lebih cantik"),
    (38.20, 42.70, "pintu baru"), (42.72, 45.86, "bilik ubat"), (45.88, 50.50, "close up"), (57.40, 58.16, "toilet pun"), (61.90, 64.26, "refurbish"), (65.20, 67.07, "persoalannya"), (68.02, 68.88, "kenapa tetap"), (69.30, 71.00, "ckaps reject"), (72.05, 73.10, "dah minta"), (73.74, 75.36, "follow requirement"),
    (79.45, 83.60, "toilet 900"), (83.95, 84.90, "kena reject"), (85.28, 87.20, "rupa-rupanya"), (88.20, 89.46, "dia ukur"), (90.22, 92.06, "900 tu"), (92.50, 95.45, "opening size"), (95.45, 97.20, "pintu pasang"), (98.76, 100.80, "isu biasa"), (101.25, 101.74, "dan yang"), (102.62, 104.82, "isu tambahan"),
    (108.00, 111.80, "salah ukur"), (112.40, 117.58, "betulkan"), (117.90, 119.44, "dah deal"), (121.90, 125.10, "tukang tak nak"), (125.42, 126.66, "klien tak bayar"), (127.10, 129.86, "scam"), (130.60, 131.55, "sebagainya"), (139.66, 143.94, "especially doktor"), (145.65, 149.16, "deal elok"), (149.18, 149.94, "make sure"),
    (152.88, 154.97, "ukur bukan opening"), (155.78, 159.55, "clear opening"), (159.58, 161.90, "tak faham"), (161.92, 163.90, "kena guide"), (177.85, 180.20, "itu sahaja"), (180.20, 185.69, "jangan lupa")]),
}
for w, (clip, _, x) in L.items():
    cu.CUTS[w] = [(clip, *y) for y in x]
cu.DROPS.clear()

def render(w, segs):
    """Hook and the rest in two passes: the hook comes from later in the clip, and select only plays in file order."""
    c, h = L[w][:2]; tmp = f"{W}/cut/v_{w}"; parts = []
    ff = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
    for n, p in enumerate([q for q in (segs[:h], segs[h:]) if q]):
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
