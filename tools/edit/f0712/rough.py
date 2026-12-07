"""21/11 rough cuts: keep-lists over several clips -> segs json + 540p preview (picture from sdr/, sound from audio/*_clean.wav).
usage: python3 rough.py a|b [--render]"""
import json, subprocess, sys
import numpy as np

W = "/home/user/Hyperframes/f0712"

# (clip, start, end, label) in clip seconds; boundaries sit in pauses found by silencedetect
CUTS = {
    "a": [  # Masjid KLIA site: ducting + security system
        ("7348", 5.78, 14.30, "sekarang jam 12, on the way ke KLIA2, alang-alang singgah site"),
        ("7348", 14.99, 16.57, "dekat sini kita buat ducting"),
        ("7348", 17.69, 20.68, "kerja-kerja ducting, kerja-kerja security system"),
        ("7348", 21.76, 27.17, "untuk projek masjid, berdekatan KLIA"),
        ("7348", 27.66, 29.21, "jom kita tengok, let's go"),
        ("7348", 41.11, 44.58, "dekat sini mereka buat makeover"),
        ("7348", 45.27, 50.69, "penambahbaikan, kita buat sebahagian sahaja"),
        ("7348", 51.30, 55.75, "jom tengok hasil progres kerja team kita"),
        ("7348", 82.70, 84.64, "ok, ni bilik satu lagi"),
        ("7348", 87.93, 100.83, "sekarang tengah buat struktur, lay piping elektrikal mekanikal"),
        ("7348", 101.48, 103.39, "waktu struktur tengah berjalan"),
        ("7348", 105.68, 122.90, "besar kan? dah lay sebahagian, ducting belum"),
        ("7348", 128.40, 138.56, "ni lah dia: masjid KLIA makeover, kawasan ablution, bilik-bilik"),
        ("7348", 140.85, 144.40, "like dan share, see you, Assalamualaikum"),
    ],
    "b": [  # Klinik Perak makeover
        ("7491", 0.64, 18.60, "kita di Perak, makeover klinik sedia ada, inilah kliniknya"),
        ("7489", 16.10, 20.45, "inilah kondisi asal klinik tersebut"),
        ("7491", 21.28, 50.30, "cabaran: limited space comply CKAPS + tambah bilik; tempoh singkat"),
        ("7489", 40.50, 48.43, "toilet pun kena ubah ikut CKAPS, pembukaan pintu"),
        ("7489", 54.05, 62.84, "ini akan convert jadi bilik treatment, ni bilik consultation"),
        ("7491", 50.95, 57.45, "kita akan fully transform klinik ni kepada berwajah baru"),
        ("7491", 59.57, 77.80, "nak tahu hasil komen bawah, like share follow, see you"),
    ],
    "c": [  # Unit baru: custom cabinet sendiri
        ("7500", 0.88, 12.75, "hari tu aku cakap nak share something untuk target 2027... tadaa"),
        ("7500", 13.10, 27.20, "showroom tengah buat, dapat satu lagi unit untuk custom cabinet sendiri"),
        ("7500", 31.20, 49.20, "lepas ni everything custom sendiri: counter, feature wall, supply ke site"),
        ("7500", 49.30, 62.60, "tengah buat counter, janitor rak, tengah potong"),
        ("7500", 63.30, 81.13, "projek akan datang, mula cari partnership dengan ID"),
        ("7500", 84.85, 92.30, "like and share, follow untuk support, see you"),
    ],
}


def load(clip, sr=16000):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{W}/wav/{clip}_c16.wav", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(b, np.int16).astype(np.float32)
    return np.sqrt(np.convolve(a ** 2, np.ones(400) / 400, "same"))[::160]   # 10 ms rms


def main(which, render):
    cuts = CUTS[which]
    env, segs, out = {}, [], 0.0
    for clip, s, e, lab in cuts:
        if clip not in env:
            env[clip] = load(clip)
        r = env[clip]
        def snap(t, rad=0.06):
            i0, i1 = max(0, int((t - rad) * 100)), min(len(r) - 1, int((t + rad) * 100))
            return (i0 + int(np.argmin(r[i0:i1 + 1]))) / 100
        s2, e2 = snap(s), min(snap(e), len(r) / 100)
        segs.append({"clip": clip, "src_in": s2, "src_out": e2, "out_in": round(out, 3), "out_out": round(out + e2 - s2, 3), "label": lab})
        out += e2 - s2
    json.dump({"segments": segs, "duration": round(out, 3)}, open(f"{W}/edit/segs_{which}.json", "w"), indent=1)
    print(f"{which}: {len(segs)} pieces, {out:.2f}s")
    if not render:
        return
    import os
    tmp = f"{W}/edit/parts_{which}"; os.makedirs(tmp, exist_ok=True)
    lst = []
    for i, x in enumerate(segs):
        d = x["src_out"] - x["src_in"]; p = f"{tmp}/{i:03d}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{x['src_in']:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/sdr/IMG_{x['clip']}.mp4",
                        "-ss", f"{x['src_in']:.3f}", "-t", f"{d:.3f}", "-i", f"{W}/audio/{x['clip']}_clean.wav",
                        "-map", "0:v", "-map", "1:a", "-vf", "scale=540:960,fps=30",
                        "-af", f"aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.03):.3f}:d=0.03",
                        "-c:v", "libx264", "-crf", "24", "-preset", "veryfast", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", p], check=True)
        lst.append(f"file '{p}'")
    open(f"{tmp}/list.txt", "w").write("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", "-movflags", "+faststart",
                    f"{W}/edit/draft/rough_{which}.mp4"], check=True)
    print("rendered", f"{W}/edit/draft/rough_{which}.mp4")


if __name__ == "__main__":
    main(sys.argv[1], "--render" in sys.argv)
