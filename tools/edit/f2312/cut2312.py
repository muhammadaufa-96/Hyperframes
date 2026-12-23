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
    (A, 50.09, 56.68, "insyaAllah install site Alor Setar"), (A, 57.45, 60.70, "big boss kita"),
    (A, 60.87, 62.47, "sekarang tengah testing"), (A, 63.06, 68.03, "finishing top notch"), (A, 68.55, 71.19, "terbaik untuk klien"),
    (A, 72.12, 75.42, "like and share"), (A, 75.77, 79.16, "follow"), (A, 79.75, 81.62, "see you, assalamualaikum"),
]
cu.CUTS["s"] = [
    (C, 0.80, 5.62, "HOOK: pemasangan pintu X-ray"), (C, 7.00, 7.48, "pintu"), (C, 8.05, 12.50, "X-ray, ketebalan dan berat berbeza"),
    (C, 13.08, 17.65, "sebab lead plumbum, elak radiasi"), (C, 19.66, 25.70, "spec 1: lebih 2.0mm"), (C, 26.30, 30.85, "spec 2: both sides"),
    (C, 31.47, 37.04, "spec 3: 1200mm"), (C, 45.60, 50.15, "this week handover Alor Setar"),
    (C, 50.86, 55.80, "pintu sliding dah siap"), (C, 56.72, 61.08, "pun cun-cun, bahagian"), (C, 61.30, 67.10, "casting cun-cun, laci tutup sendiri"),
    ("softclose", 0.0, 2.60, "soft close"),   # slow-mo close-up from softclose.sh
    (C, 74.77, 82.10, "komen Part 2, aku akan share"), (C, 82.95, 90.32, "like share follow"),
]
cu.DROPS.clear()



def frames(segs):
    """Put every piece on whole 30 fps frames so the cut list and the file agree to the frame."""
    out = 0
    for x in segs:
        a, b = round(x["src_in"] * 30), round(x["src_out"] * 30)
        x.update(src_in=round(a / 30, 5), src_out=round(b / 30, 5), out_in=round(out / 30, 4), out_out=round((out + b - a) / 30, 4), f=[a, b])
        out += b - a
    return segs, round(out / 30, 4)


def render(w, segs):
    """One pass, frame-exact trims, one audio stream (the older per-piece concat gained ~35 ms a cut)."""
    clips = sorted({x["clip"] for x in segs}); i = {c: n for n, c in enumerate(clips)}; f = []
    for n, x in enumerate(segs):
        a, b = x["f"]; d = (b - a) / 30; c = i[x["clip"]]
        f.append(f"[{c}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{n}]")
        f.append(f"[{c + len(clips)}:a]atrim=start_sample={a * 1600}:end_sample={b * 1600},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d - 0.03:.4f}:d=0.03[a{n}]")
    f.append("".join(f"[v{n}][a{n}]" for n in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][a]")
    dst = f"{cu.OUT}/aroll_{w}.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *sum((["-i", f"{W}/sdr/{c}.mp4"] for c in clips), []), *sum((["-i", f"{W}/audio/{c}_clean.wav"] for c in clips), []),
                    "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-g", "30", "-keyint_min", "30",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", dst], check=True)
    return dst


if __name__ == "__main__":
    for w in [x for x in sys.argv[1:] if x in "ps"] or "ps":
        segs, dur = frames(cu.segs_for(w)[0])
        json.dump({"segments": segs, "duration": dur}, open(f"{W}/edit/segs_{w}.json", "w"), indent=1)
        print(f"{w}: {len(segs)} pieces, {dur:.2f}s")
        if "--audio" in sys.argv:
            f = "".join(f"[{'ABC'.index({A:'A',B:'B',C:'C'}[x['clip']])}]atrim={x['src_in']}:{x['src_out']},asetpts=N/SR/TB[a{i}];" for i, x in enumerate(segs))
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *sum((["-i", f"{W}/audio/{c}_clean.wav"] for c in (A, B, C)), []),
                            "-filter_complex", f + "".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1", "-ar", "16000", f"{W}/wav/aroll_{w}.wav"], check=True)
        if "--hq" in sys.argv:
            print(render(w, segs))
