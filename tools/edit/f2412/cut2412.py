"""24/12: cut lists for the two Brek-Laju makeover videos -> assets/footage/f2412/aroll_<w>.mp4 (cutter from 23/12).
m: Makeover tanpa tutup lama (IMG_8398) · t: Siapa cakap tak boleh (IMG_8401).   usage: python3 cut2412.py [m t] [--audio|--hq]"""
import json, os, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import cut2312 as c23
cu = c23.cu
cu.W = c23.W = W = "/home/user/Hyperframes/f2412"
cu.OUT = "/home/user/Hyperframes/assets/footage/f2412"
A, B = "8398", "8401"
L = {
"m": (A, [
    (0.50, 7.56, "HOOK: nak makeover"), (8.10, 10.44, "still generate duit"), (10.64, 11.64, "tak mengganggu"), (11.93, 13.58, "keselesaan pelanggan"),
    (15.33, 17.72, "di saat tengah renovasi, so macam"), (18.50, 19.22, "mana nak buat"),
    (19.86, 21.03, "dan yes"), (21.40, 22.08, "ni berlaku"), (22.38, 23.56, "dekat aku"),
    (26.57, 28.05, "yang mana klien request"), (28.42, 30.25, "teruskan beroperasi"), (30.40, 32.70, "sambil tu makeover juga, sebab"), (33.05, 33.70, "apa"),
    (33.92, 35.05, "sebab bagi diorang"), (35.42, 36.48, "kena tutup"), (37.08, 38.10, "4 minggu"), (39.62, 42.95, "tempoh 4 minggu, rugi berpuluh ribu"),
    (46.10, 46.65, "jadi"), (47.55, 48.75, "kita orang ambil"), (49.32, 50.42, "challenge tu"), (51.12, 52.00, "make it happen"), (52.22, 54.08, "lah dan dekat mana"), (55.05, 57.32, "yang kita buat tu ni guys"),
    (58.10, 60.58, "antara kedai yang kita tengah makeover"), (67.22, 69.14, "sambil tu terus beroperasi"),
    (74.57, 76.12, "macam korang tengok"), (76.38, 78.22, "inilah dia rupa sebelum"), (78.52, 79.22, "so kita"), (79.45, 82.98, "cuba enhancekan"), (83.50, 84.82, "cantik lebih menarik"),
    (85.47, 89.66, "persiapan 2027, inilah dia guys"), (93.95, 96.26, "ini kita tempah"), (96.60, 97.31, "custom"), (97.68, 99.12, "kita tempah khas"), (99.92, 101.13, "daripada China"),
    (102.58, 103.52, "ini pun sama"), (104.85, 105.74, "material ni"), (108.70, 109.38, "so"), (109.75, 112.50, "nantikanlah video seterusnya"), (112.98, 115.70, "kalau nak tengok, komen nak"),
    (116.06, 118.97, "button like"), (119.20, 124.05, "follow, see you")]),
"t": (B, [
    (0.93, 5.10, "HOOK: siapa cakap"), (5.42, 6.58, "360 darjah"), (7.26, 8.16, "siapa cakap tak"), (9.30, 11.34, "mesti boleh"), (12.00, 14.78, "macam sekarang ni aku"),
    (15.48, 18.38, "kita bantu klien"), (19.33, 20.40, "ubah suai"), (21.32, 22.58, "sedia ada"), (23.20, 25.33, "sambil diorang terus beroperasi"), (25.70, 28.73, "enhancekan rupa dia"), (29.12, 32.04, "lebih luar biasa"),
    (37.76, 42.04, "sebab klien kita cakap"), (42.40, 44.70, "merugikan"), (45.30, 48.20, "so kita ambil challenge"), (48.50, 50.12, "kita nak enhancekan"), (50.84, 52.08, "sedia ada ni"), (52.32, 56.04, "lebih cantik"),
    (56.15, 57.46, "dan kalau korang"), (57.83, 58.60, "inilah dia"), (59.25, 60.10, "tengah buat"), (61.65, 62.75, "big boss"), (63.57, 65.12, "ini kita custom"), (65.90, 69.30, "dari China, custom khas"),
    (69.57, 71.08, "kedai makan klien"), (71.26, 73.28, "Seri Permaisuri"), (74.13, 75.55, "ini pun kita custom"), (77.47, 79.40, "finishing jenis"), (79.72, 80.30, "kalis"), (80.68, 82.96, "air, sebab kedai makan"),
    (83.83, 85.35, "metalik custom"), (85.57, 87.82, "khas untuk kedai"), (90.29, 92.08, "counter pun"), (92.53, 93.43, "enhancekan dia"), (96.02, 98.14, "so kalau nak tengok"), (98.73, 101.53, "komen nak, aku share"),
    (102.08, 105.97, "meja custom"), (106.85, 107.23, "sini pun"), (108.23, 110.45, "sama ada custom"), (110.69, 112.95, "totally berubah"), (113.78, 116.85, "itu saja")]),
}
for w, (clip, x) in L.items():
    cu.CUTS[w] = [(clip, *y) for y in x]
cu.DROPS.clear()

if __name__ == "__main__":
    for w in [x for x in sys.argv[1:] if x in L] or L:
        segs, dur = c23.frames(cu.segs_for(w)[0])
        json.dump({"segments": segs, "duration": dur}, open(f"{W}/edit/segs_{w}.json", "w"), indent=1)
        print(f"{w}: {len(segs)} pieces, {dur:.2f}s")
        if "--audio" in sys.argv:
            f = "".join(f"[0]atrim={x['src_in']}:{x['src_out']},asetpts=N/SR/TB[a{i}];" for i, x in enumerate(segs))
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{W}/audio/{L[w][0]}_clean.wav", "-filter_complex", f + "".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1", "-ar", "16000", f"{W}/wav/aroll_{w}.wav"], check=True)
        if "--hq" in sys.argv:
            real = subprocess.run      # pictures come from the blurred copy (logoblur.py)
            subprocess.run = lambda a, **k: real([x.replace(f"/sdr/{L[w][0]}.mp4", f"/sdr/{L[w][0]}_b.mp4") if isinstance(x, str) else x for x in a], **k)
            print(c23.render(w, segs)); subprocess.run = real
