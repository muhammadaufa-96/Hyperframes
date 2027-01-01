"""1/1: blur the plate of his truck. OCR finds it every 4th frame inside RANGES, optical flow (logoblur.py, 30/12) carries it between.
usage: $PY plate.py det|sheet|render <clip>"""
import cv2, importlib.util, json, re, subprocess, sys, numpy as np
s = importlib.util.spec_from_file_location("lb", "/home/user/Hyperframes/tools/edit/f3012/logoblur.py"); lb = importlib.util.module_from_spec(s); s.loader.exec_module(lb)
R = lb.R = "/home/user/Hyperframes/f0101/"; W, H = 1080, 1920
RANGES = {"8579": [(0, 200), (5330, 5572)], "8568": [(330, 600)]}
HAND = {}      # clip -> {frame: [boxes]} added to the OCR ones


def det(c):
    from rapidocr_onnxruntime import RapidOCR
    o = RapidOCR(intra_op_num_threads=2, inter_op_num_threads=1); v = cv2.VideoCapture(f"{R}sdr/{c}.mp4"); K = {}
    for a, z in RANGES[c]:
        v.set(1, a)
        for f in range(a, z):
            ok, im = v.read()
            if not ok: break
            if (f - a) % 4: continue
            r, _ = o(im[1000:1700], use_cls=False)
            for b, t, p in r or []:
                t = t.upper().replace(" ", "")
                if re.search(r"73|13$|VV|WV|^7\d|31", t) and len(t) < 9:
                    b = np.array(b); K.setdefault(f, []).append([float(b[:, 0].min()), float(b[:, 1].min()) + 1000, float(b[:, 0].max()), float(b[:, 1].max()) + 1000]); print(f, t, round(float(p), 2), [int(q) for q in K[f][-1]])
    json.dump(K, open(f"{R}det/{c}.json", "w"))


def boxes(c):
    K = {int(k): v for k, v in json.load(open(f"{R}det/{c}.json")).items()}
    for f, b in HAND.get(c, {}).items(): K[f] = b
    json.dump({f: b for f, b in sorted(K.items()) if b}, open(f"{R}det/{c}.json", "w")); P = {}
    for a, z in RANGES[c]: P.update(lb.plan(c, list(range(a, z))))
    return P


def sheet(c, step=10):
    P = boxes(c); v = cv2.VideoCapture(f"{R}sdr/{c}.mp4"); out = []
    for a, z in RANGES[c]:
        v.set(1, a)
        for f in range(a, z):
            ok, im = v.read()
            if not ok: break
            if (f - a) % step: continue
            for b in P.get(f, []): cv2.rectangle(im, (int(b[0]) - 8, int(b[1]) - 8), (int(b[2]) + 8, int(b[3]) + 8), (0, 255, 0), 3)
            im = cv2.resize(im[1000:1700], None, fx=.25, fy=.25); cv2.putText(im, str(f), (5, 20), 0, .6, (0, 255, 255), 2); out.append(im)
    out += [out[0] * 0] * (-len(out) % 8); cv2.imwrite(f"{R}sheets/det{c}.jpg", np.vstack([np.hstack(out[i:i + 8]) for i in range(0, len(out), 8)]))


def render(c):
    P = boxes(c); v = cv2.VideoCapture(f"{R}sdr/{c}.mp4"); f = 0
    ff = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt601:out_range=tv", "-c:v", "libx264", "-crf", "15", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", f"{R}sdr/{c}_b.mp4"], stdin=subprocess.PIPE)
    while True:
        ok, im = v.read()
        if not ok: break
        ff.stdin.write((lb.blur(im, P[f], lb.matte(im), False) if P.get(f) else im).tobytes()); f += 1
    ff.stdin.close(); ff.wait(); print(c, f, sum(1 for b in P.values() if b), "blurred")


{"det": det, "sheet": sheet, "render": render}[sys.argv[1]](sys.argv[2])
