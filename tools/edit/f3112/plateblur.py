"""31/12: blur car plates. det/auto.json (text boxes) minus the ones on his body, plus hand boxes (HAND), carried between frames by optical flow (logoblur.py, 30/12).
usage: $PY plateblur.py plan | sheet out.jpg f f f .. | render"""
import cv2, importlib.util, json, subprocess, sys, numpy as np
s = importlib.util.spec_from_file_location("lb", "/home/user/Hyperframes/tools/edit/f3012/logoblur.py"); lb = importlib.util.module_from_spec(s); s.loader.exec_module(lb)
R = lb.R = "/home/user/Hyperframes/f3112/"; W, H = 1080, 1920
C = R + "sdr/8542.mp4"


REF = [(655, (345, 1096), (560, 780, 1080, 1050), [[797, 972, 819, 985], [913, 969, 938, 983], [961, 958, 979, 974], [1066, 940, 1086, 952]]),      # plates read off one frame, moved to the others with the parked row (SIFT + similarity)
       (1182, (1152, 1201), (0, 900, 420, 1110), [[192, 1056, 248, 1084]])]


def plan():
    V = json.load(open(R + "det/vis.json")); P = {}; c = cv2.VideoCapture(C); sf = cv2.SIFT_create(900); bf = cv2.BFMatcher(); bad = []
    g = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    for rf, (a, z), (x0, y0, x1, y1), bx in REF:
        c.set(1, rf); im = g(c.read()[1]); m = np.zeros_like(im); m[y0:y1, x0:x1] = 255; k0, d0 = sf.detectAndCompute(im, m); c.set(1, a); last = None
        for f in range(a, z):
            ok, im = c.read()
            if f not in V: continue
            k1, d1 = sf.detectAndCompute(g(im[700:1130]), None)
            q = [n[0] for n in bf.knnMatch(d0, d1, k=2) if len(n) == 2 and n[0].distance < .75 * n[1].distance]; M = None
            if len(q) >= 8: M, inl = cv2.estimateAffinePartial2D(np.float32([k0[n.queryIdx].pt for n in q]), np.float32([k1[n.trainIdx].pt for n in q]) + np.float32([0, 700]), ransacReprojThreshold=4)
            if M is None or inl.sum() < 8 or not .5 < np.hypot(M[0, 0], M[1, 0]) < 1.8: bad.append(f); M = last
            last = M
            if M is None: continue
            for b in bx:
                w = np.array([[b[0], b[1]], [b[2], b[1]], [b[2], b[3]], [b[0], b[3]]]) @ M[:, :2].T + M[:, 2]; b = [*w.min(0), *w.max(0)]
                if b[2] > 0 and b[0] < W: P.setdefault(f, []).append([round(float(v), 1) for v in b])
    A = {int(f): b for f, b in json.load(open(R + "det/auto.json")).items()}      # the van that drives past: text boxes, carried by flow
    K = {f: [b for b in bs if (b[0] < 115 and f > 3800 or f < 3800) and 930 < b[1] < 1110] for f, bs in A.items() if 3780 <= f <= 3872}
    K.update({f: [b for b in bs if b[1] > 1036 and b[2] - b[0] < 66] for f, bs in A.items() if 1150 <= f <= 1201})      # quick pan: red car's plate
    json.dump({f: b for f, b in K.items() if b}, open(R + "det/8542.json", "w"))
    for a, z in ((1152, 1201), (3782, 3793), (3818, 3873)): P.update(lb.plan("8542", [f for f in V if a <= f < z]))
    json.dump({f: b for f, b in sorted(P.items()) if b}, open(R + "det/plan.json", "w")); print(sum(1 for b in P.values() if b), "frames; no match:", bad)


def sheet(o, fs):
    P = {int(f): b for f, b in json.load(open(R + "det/plan.json")).items()}; c = cv2.VideoCapture(C); out = []
    for f in fs:
        c.set(1, f); _, im = c.read()
        for b in P.get(f, []): cv2.rectangle(im, (int(b[0]) - 3, int(b[1]) - 3), (int(b[2]) + 3, int(b[3]) + 3), (0, 255, 0), 2)
        im = im[840:1180]; cv2.putText(im, str(f), (5, 28), 0, .9, (0, 255, 255), 2); out.append(im)
    out += [out[-1] * 0] * (-len(out) % 2); cv2.imwrite(o, cv2.resize(np.vstack([np.hstack(out[i:i + 2]) for i in range(0, len(out), 2)]), None, fx=.9, fy=.9))


def render():
    P = {int(f): b for f, b in json.load(open(R + "det/plan.json")).items()}; c = cv2.VideoCapture(C)
    ff = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt601:out_range=tv", "-c:v", "libx264", "-crf", "15", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", R + "sdr/8542_b.mp4"], stdin=subprocess.PIPE)
    U = {f for x in json.load(open(R + "edit/segs_e.json"))["segments"] for f in range(*x["f"])}; last = None; f = 0
    while True:
        if f in U or last is None:
            ok, im = c.read()
            if not ok: break
            last = (lb.blur(im, P[f], lb.matte(im), False) if P.get(f) else im).tobytes()
        elif not c.grab(): break
        ff.stdin.write(last); f += 1
    ff.stdin.close(); ff.wait(); print(f, "frames")


if __name__ == "__main__":
    if sys.argv[1] == "plan": plan()
    elif sys.argv[1] == "sheet": sheet(sys.argv[2], [int(x) for x in sys.argv[3:]])
    else: render()
