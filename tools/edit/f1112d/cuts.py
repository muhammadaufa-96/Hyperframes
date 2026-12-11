"""11/12 cuts: keep-lists per content -> f1112d/edit/segs_<w>.json, rough 540p preview or HQ A-roll.
w: m (makan Thailand), t (site tour), k (kabinet material), f (feature wall), h (hujan hujung tahun)
usage: python3 cuts.py <w> [--rough | --hq]"""
import json, os, subprocess, sys
import numpy as np

W = "/home/user/Hyperframes/f1112d"
OUT = "/home/user/Hyperframes/assets/footage/f1112d"

CUTS = {
    "m": [
        ("7612", 0.70, 9.90, "orang cakap nak rasa Maggi Thailand kena datang Thailand, kita decide makan sendiri"),
        ("7612", 11.05, 19.60, "betul-betul dekat border Kedah, perjalanan je geng"),
        ("7612", 20.80, 28.15, "tapi ya Allah memang sedap"),
        ("7612", 28.15, 39.30, "kalau nak santai, makan mee, ada kuey teow, datang sini"),
        ("7612", 41.60, 45.90, "itu saja, see you, assalamualaikum"),
    ],
    "t": [
        ("7624", 0.00, 15.95, "video kali ni check progress Alor Setar, dental clinic A to Z, sampai handover"),
        ("7624", 16.75, 17.55, "let's go"),
        ("7624", 19.45, 20.40, "ini bahagian depan"),
        ("7624", 21.85, 31.60, "kedai, boss Jamal buat counter, custom counter"),
        ("7624", 32.65, 35.15, "kita buat design feature wall"),
        ("7624", 40.25, 42.15, "ini akan jadi waiting area"),
        ("7624", 42.15, 46.95, "bilik surgery yang pertama"),
        ("7624", 46.95, 49.35, "pintu buat dekat kilang"),
        ("7624", 49.35, 52.00, "bahagian sinki"),
        ("7624", 53.75, 57.65, "ruangan casting area"),
        ("7624", 58.95, 62.85, "x-ray room"),
        ("7624", 69.45, 76.10, "finishing tiling, cat two tone"),
        ("7624", 77.80, 80.60, "oh satu lagi, bahagian belakang ni"),
        ("7624", 80.65, 82.85, "dinding asal kedai"),
        ("7624", 84.75, 91.15, "belakang kosong, kita extend tambah bilik"),
        ("7624", 92.15, 93.75, "ada dua bilik extra"),
        ("7624", 104.95, 110.75, "tabletop finishing tiling"),
        ("7624", 112.25, 113.65, "kawasan bilik air"),
        ("7624", 116.15, 121.00, "dah nak siap, lepas install carpentry"),
        ("7624", 122.95, 124.85, "buat finishing touch up"),
        ("7624", 124.85, 128.95, "menurut korang macam mana"),
        ("7624", 129.10, 136.45, "lawa ke tak, rating 1-10 komen"),
        ("7624", 137.75, 146.70, "like share follow, assalamualaikum"),
    ],
    "k": [
        ("7640", 0.55, 8.95, "ada orang tanya kabinet komersial pakai material apa"),
        ("7640", 8.95, 15.40, "counter reception, drug dispensary, tabletop"),
        ("7640", 17.70, 25.40, "jawapan: blockboard dan plywood"),
        ("7640", 25.73, 37.82, "melamin tak suggest, banyak kelemahan walaupun paling murah"),
        ("7640", 41.95, 51.64, "pertama ketahanan, kedua senang buat bentuk"),
        ("7640", 52.50, 66.25, "contoh: blockboard, surface plywood, flexible plywood, ketebalan"),
        ("7640", 66.25, 71.90, "detail next video kalau ramai berminat"),
        ("7640", 71.90, 77.10, "tengah buat finishing laminate, formica"),
        ("7640", 80.65, 88.19, "counter reception dental clinic, site Alor Setar"),
        ("7640", 90.60, 101.20, "pintu pun blockboard plywood"),
        ("7640", 101.20, 102.75, "semua kita buat sendiri"),
        ("7640", 107.85, 111.90, "soft close"),
        ("7640", 118.10, 130.09, "like share follow, CKAPS commercial residential, assalamualaikum"),
    ],
    "f": [
        ("7642", 93.75, 98.93, "HOOK: dari jauh korang rasa pakai material apa"),
        ("7642", 0.40, 6.95, "ramai tanya feature wall pakai material apa"),
        ("7642", 13.12, 25.73, "Alor Setar dental clinic A to Z"),
        ("7642", 27.03, 51.54, "macam-macam jenis, kita pakai gypsum board partition, kenapa: costing"),
        ("7642", 52.13, 63.70, "kelemahan: workmanship tak pandai nampak buruk"),
        ("7642", 68.79, 73.75, "jom tunjuk waiting area"),
        ("7642", 76.97, 79.13, "ini waiting area"),
        ("7642", 81.85, 93.60, "fokus tempat penting, feature wall style waving"),
        ("7642", 99.27, 108.68, "ni pun partition, dinding asal, LED"),
        ("7642", 109.63, 114.77, "komen nak share apa lagi"),
        ("7642", 124.05, 134.00, "like share follow, assalamualaikum"),
    ],
    "h": [
        ("7643", 0.90, 11.16, "hujung tahun renovation mencabar, hujan lebat"),
        ("7643", 11.57, 26.14, "makin kerap banjir, Puncak Alam kereta tak boleh lalu"),
        ("7643", 26.73, 35.20, "cabaran site Alor Setar, dental clinic, extend belakang"),
        ("7643", 39.05, 47.35, "supaya klinik lebih besar, jom tengok"),
        ("7643", 49.23, 57.05, "hujan setiap hari, tak ada bocor"),
        ("7643", 57.25, 61.55, "nanti share cara extend"),
        ("7643", 62.40, 64.96, "follow dulu like dulu"),
    ],
}


# second pass: fillers/stutters found after the first assembly, in v1 A-roll time (edit/segs_<w>_v1.json)
DROPS = {
    "t": [(19.10, 20.71), (30.02, 30.78), (93.42, 94.77), (95.62, 96.28)],
    "k": [(41.55, 42.96), (44.92, 45.95), (53.74, 53.88), (58.76, 59.60)],
    "f": [(18.00, 18.96), (47.06, 47.70), (68.33, 69.80), (89.90, 91.08)],
}


def cut_list(w):
    """CUTS[w] minus DROPS[w] (mapped to source time through the v1 assembly)."""
    cuts = [list(c) for c in CUTS[w]]
    if not DROPS.get(w):
        return cuts
    v1 = json.load(open(f"{W}/edit/segs_{w}_v1.json"))["segments"]
    for a, b in DROPS[w]:
        seg = next(x for x in v1 if x["out_in"] - 1e-6 <= a < x["out_out"])
        assert b <= seg["out_out"] + 0.05, (w, a, b)
        sa = seg["src_in"] + a - seg["out_in"]; sb = seg["src_in"] + b - seg["out_in"]
        out = []
        for c in cuts:
            if c[0] == seg["clip"] and c[1] - 0.1 <= sa and sb <= c[2] + 0.1:
                if sa - c[1] > 0.05: out.append([c[0], c[1], sa, c[3]])
                if c[2] - sb > 0.05: out.append([c[0], sb, c[2], c[3] + " (cont)"])
            else:
                out.append(c)
        cuts = out
    return cuts


def env(clip):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{W}/wav/{clip}_c16.wav", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(b, np.int16).astype(np.float32)
    return np.sqrt(np.convolve(a ** 2, np.ones(400) / 400, "same"))[::160]   # 10 ms rms


def segs_for(w):
    E, segs, out = {}, [], 0.0
    for clip, s, e, lab in cut_list(w):
        r = E.setdefault(clip, env(clip))
        def snap(t, rad=0.08):
            i0, i1 = max(0, int((t - rad) * 100)), min(len(r) - 1, int((t + rad) * 100))
            return (i0 + int(np.argmin(r[i0:i1 + 1]))) / 100
        s2, e2 = snap(s), min(snap(e), len(r) / 100)
        segs.append({"clip": clip, "src_in": s2, "src_out": e2, "out_in": round(out, 3), "out_out": round(out + e2 - s2, 3), "label": lab})
        out += e2 - s2
    return segs, round(out, 3)


def render(w, segs, hq):
    tmp = f"{W}/edit/{'hq' if hq else 'parts'}_{w}"; os.makedirs(tmp, exist_ok=True); lst = []
    vf = "fps=30" if hq else "scale=540:960,fps=30"
    venc = ["-c:v", "libx264", "-crf", "18", "-preset", "fast", "-g", "30", "-keyint_min", "30", "-r", "30",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"] if hq else ["-c:v", "libx264", "-crf", "24", "-preset", "veryfast"]
    for i, x in enumerate(segs):
        d = x["src_out"] - x["src_in"]; p = f"{tmp}/{i:03d}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{x['src_in']:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/sdr/{x['clip']}.mp4",
                        "-ss", f"{x['src_in']:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/audio/{x['clip']}_clean.wav", "-map", "0:v", "-map", "1:a", "-vf", vf,
                        "-af", f"aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.03):.3f}:d=0.03",
                        *venc, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", p], check=True)
        lst.append(f"file '{p}'")
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    dst = f"{OUT}/aroll_{w}.mp4" if hq else f"{W}/edit/draft/rough_{w}.mp4"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy",
                    "-movflags", "+faststart", dst], check=True)
    return dst


if __name__ == "__main__":
    w = sys.argv[1]
    os.makedirs(f"{W}/edit", exist_ok=True)
    segs, dur = segs_for(w)
    json.dump({"segments": segs, "duration": dur}, open(f"{W}/edit/segs_{w}.json", "w"), indent=1)
    print(f"{w}: {len(segs)} pieces, {dur:.2f}s")
    if "--rough" in sys.argv or "--hq" in sys.argv:
        print(render(w, segs, "--hq" in sys.argv))
