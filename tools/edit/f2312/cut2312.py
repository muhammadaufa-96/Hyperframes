"""23/12: cut the two contents -> assets/footage/f2312/aroll_<w>.mp4 (reuses the 11/12 cutter).
p: Pintu kalis radiasi (IMG_8110 + IMG_8111, factory) · s: Pasang pintu X-ray (IMG_8159, Alor Setar clinic)
usage: python3 cut2312.py [--audio|--hq]   (--audio: wav only, for word timings)"""
import json, os, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
import cuts as cu

cu.W = W = "/home/user/Hyperframes/f2312"
cu.OUT = "/home/user/Hyperframes/assets/footage/f2312"
A, B, C = "8110", "8111", "8159"
cu.CUTS["p"] = [
    (B, 4.12, 8.30, "HOOK: ini pintu bukan sebarang pintu, luar biasa punya"),
    (A, 0.95, 4.70, "hari dah malam, masih di kilang"), (A, 5.10, 9.28, "setelkan barang untuk supply"),
    (A, 9.64, 11.50, "install Alor Setar"), (A, 12.13, 17.32, "Perak juga, contoh ini counter tak siap lagi"),
    (A, 17.76, 18.65, "kena siapkan"), (A, 19.14, 20.37, "untuk site Perak"), (A, 20.87, 26.60, "sambung kerja Alor Setar"),
    (B, 8.86, 10.55, "ini pintu"), (B, 11.45, 14.30, "kalis radiasi, custom kat kilang"), (B, 15.00, 21.10, "x-ray room, requirement radiation specs"),
    (B, 21.60, 23.45, "mesti ada lead plumbum"), (B, 24.97, 25.78, "untuk pintu"),
    (A, 47.40, 56.68, "insyaAllah install site Alor Setar"), (A, 57.45, 60.70, "big boss kita"),
    (A, 60.87, 62.47, "sekarang tengah testing"), (A, 63.06, 68.03, "finishing top notch"), (A, 68.55, 71.19, "terbaik untuk klien"),
    (A, 71.80, 75.42, "like and share"), (A, 75.77, 79.16, "follow"), (A, 79.75, 81.62, "see you, assalamualaikum"),
]
cu.CUTS["s"] = [
    (C, 0.62, 5.62, "HOOK: pemasangan pintu X-ray"), (C, 7.00, 7.48, "pintu"), (C, 8.05, 12.50, "X-ray, ketebalan dan berat berbeza"),
    (C, 13.08, 17.65, "sebab lead plumbum, elak radiasi"), (C, 18.30, 25.70, "spec 1: lebih 2.0mm"), (C, 26.30, 30.85, "spec 2: both sides"),
    (C, 31.47, 37.04, "spec 3: 1200mm"), (C, 43.08, 43.94, "this"), (C, 44.52, 50.15, "week handover Alor Setar"),
    (C, 50.86, 55.80, "pintu sliding dah siap"), (C, 56.72, 61.08, "pun cun-cun, bahagian"), (C, 61.30, 65.70, "casting cun-cun"),
    (C, 74.77, 82.10, "komen Part 2, aku akan share"), (C, 82.95, 90.05, "like share follow"),
]
cu.DROPS.clear()

if __name__ == "__main__":
    for w in "ps":
        segs, dur = cu.segs_for(w)
        json.dump({"segments": segs, "duration": dur}, open(f"{W}/edit/segs_{w}.json", "w"), indent=1)
        print(f"{w}: {len(segs)} pieces, {dur:.2f}s")
        if "--audio" in sys.argv:
            f = "".join(f"[{'ABC'.index({A:'A',B:'B',C:'C'}[x['clip']])}]atrim={x['src_in']}:{x['src_out']},asetpts=N/SR/TB[a{i}];" for i, x in enumerate(segs))
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *sum((["-i", f"{W}/audio/{c}_clean.wav"] for c in (A, B, C)), []),
                            "-filter_complex", f + "".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1", "-ar", "16000", f"{W}/wav/aroll_{w}.wav"], check=True)
        if "--hq" in sys.argv:
            print(cu.render(w, segs, True))
