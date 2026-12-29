"""30/12 (copied from f2412): blur the client's name/logo in a clip. Boxes at key frames (logodet.mjs, corrected by hand in BOX/DROP) are carried
to every frame in between by optical flow, forwards and backwards, and the two are joined, so one missed key frame leaves no gap.
usage: $PY logoblur.py <clip> [--test frame,frame]   sdr/<clip>.mp4 + det/<clip>.json -> sdr/<clip>_b.mp4"""
import cv2, json, subprocess, sys, numpy as np
R = "/home/user/Hyperframes/f3012/"
W, H = 1080, 1920
import onnxruntime as ort
MOD = "/tmp/claude-0/s/406430557267/scratchpad/modnet.onnx"      # person/hand matte (Xenova/modnet, quantized) keeps BangFasz sharp in front of a logo
S = 2                                  # flow runs at half size


def carry(g0, g1, box):
    x0, y0, x1, y1 = [v / S for v in box]
    m = np.zeros_like(g0); px, py = (x1 - x0) * .25 + 12, (y1 - y0) * .25 + 12
    cv2.rectangle(m, (int(max(0, x0 - px)), int(max(0, y0 - py))), (int(x1 + px), int(y1 + py)), 255, -1)
    p = cv2.goodFeaturesToTrack(g0, 120, 0.01, 5, mask=m)
    if p is None or len(p) < 6: return box
    q, s, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p, None, winSize=(31, 31), maxLevel=4)
    b, t, _ = cv2.calcOpticalFlowPyrLK(g1, g0, q, None, winSize=(31, 31), maxLevel=4)
    ok = (s.ravel() == 1) & (t.ravel() == 1) & (np.abs(b - p).reshape(-1, 2).max(1) < 1.5)
    if ok.sum() < 6: return box
    A, _ = cv2.estimateAffinePartial2D(p[ok], q[ok], ransacReprojThreshold=3)
    if A is None or not .85 < np.hypot(A[0, 0], A[1, 0]) < 1.18: return box
    c = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]) @ A[:, :2].T + A[:, 2]
    return [*(c.min(0) * S), *(c.max(0) * S)]


def plan(clip, frames):
    """frames: sorted frame numbers to do; returns {frame: [boxes]}"""
    K = {int(k): v for k, v in json.load(open(f"{R}det/{clip}.json")).items()}
    cap = cv2.VideoCapture(f"{R}sdr/{clip}.mp4"); G = {}
    lo, hi = min(frames), max(frames); cap.set(cv2.CAP_PROP_POS_FRAMES, lo)
    need = set(frames)
    for f in range(lo, hi + 1):
        ok, im = cap.read()
        if not ok: break
        if f in need: G[f] = cv2.cvtColor(cv2.resize(im, (W // S, H // S), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    out = {f: [] for f in G}; ks = sorted(k for k in K if k in G); gap = 15
    for i, k in enumerate(ks):
        out[k] += K[k]
        for step, stop in ((1, ks[i + 1] if i + 1 < len(ks) else k + gap), (-1, ks[i - 1] if i else k - gap)):
            bs, f = K[k], k
            while bs and f != stop and f + step in G:
                bs = [carry(G[f], G[f + step], b) for b in bs]; f += step
                bs = [b for b in bs if b[2] > 4 and b[3] > 4 and b[0] < W - 4 and b[1] < H - 4]
                if f != stop: out[f] += bs
    return out


_s = None
SO = ort.SessionOptions(); SO.intra_op_num_threads = 2
def matte(im, clean=False):
    global _s
    _s = _s or ort.InferenceSession(MOD, providers=["CPUExecutionProvider"], sess_options=SO)
    x = cv2.cvtColor(cv2.resize(im, (288, 512), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB).astype(np.float32) / 127.5 - 1
    a = _s.run(None, {"input": x.transpose(2, 0, 1)[None]})[0][0, 0]
    if clean: a[:int(a.shape[0] * clean / 1920)] = 0; a = a * cv2.dilate(cv2.morphologyEx((a > .5).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (45, 45))), np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8))
    if n < 2: return np.zeros((H, W), np.float32)
    i = 1 + st[1:, 4].argmax()
    a = np.where(lab == i, a, 0) if st[i, 4] > 4000 else a * 0
    return cv2.resize(a.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)


def blur(im, boxes, person=None, red=True):
    if not boxes: return im
    m = np.zeros((H, W), np.float32)
    for x0, y0, x1, y1 in boxes:
        p = 14
        cv2.rectangle(m, (int(x0 - p), int(y0 - p)), (int(x1 + p), int(y1 + p)), 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]
    s = cv2.resize(cv2.GaussianBlur(im, (0, 0), 14), (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    s = cv2.resize(cv2.GaussianBlur(s, (0, 0), 6), (W, H), interpolation=cv2.INTER_CUBIC)
    m = np.clip(m * 1.6, 0, 1)
    if person is not None:      # the matte sometimes swallows a sign touching his hair or hand: pure red/yellow is never skin
        h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); lit = cv2.inRange(h, (0, 205, 90), (36, 255, 255)) | cv2.inRange(h, (168, 205, 90), (180, 255, 255))
        lit |= cv2.inRange(h, (0, 160, 50), (5, 255, 255)) | cv2.inRange(h, (171, 160, 50), (180, 255, 255))      # the red flag in shade
        lit = cv2.dilate(cv2.morphologyEx(lit, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), np.ones((41, 41), np.uint8))
        if not red: lit[:] = 0
        if 0: lit[cv2.erode((person > .5).astype(np.uint8), np.ones((61, 61), np.uint8)) > 0] = 0      # his glasses mirror the red wall here: keep the middle of the face
        person = person * (1 - cv2.GaussianBlur(lit, (0, 0), 5).astype(np.float32) / 255)
        m = m * (1 - np.clip((person - .35) / .4, 0, 1))[..., None]
    return (im * (1 - m) + s * m).astype(np.uint8)


def shade(im):
    """His face against the light at 8500 f2186-2340: the matte finds nothing there, but he is far darker than the banners. Dark blob joined to his shirt/hair -> 1."""
    v = cv2.GaussianBlur(im.max(2), (0, 0), 3)
    d = cv2.morphologyEx((v < 118).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); d = cv2.morphologyEx(d, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(d)
    d = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
    return cv2.GaussianBlur(cv2.dilate(d, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 3)


def used(clip):
    return {f for w in "nb" for x in json.load(open(f"{R}edit/segs_{w}.json"))["segments"] if x["clip"] == clip for f in range(x["f"][0], x["f"][1])}


if __name__ == "__main__":
    clip = sys.argv[1]; K = [int(k) for k in json.load(open(f"{R}det/{clip}.json"))]
    u = sorted(f for f in used(clip) if min(K) - 15 <= f <= max(K) + 15)
    P = plan(clip, u); json.dump({f: b for f, b in P.items()}, open(f"{R}det/{clip}_plan.json", "w"))
    # OpenCV decodes with the BT.601 matrix; going back with the same matrix leaves every untouched pixel as it was
    cap = cv2.VideoCapture(f"{R}sdr/{clip}.mp4"); U = used(clip); last = None
    ff = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt601:out_range=tv", "-c:v", "libx264", "-crf", "15", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", f"{R}sdr/{clip}_b.mp4"], stdin=subprocess.PIPE)
    f = 0
    while True:
        ok, im = cap.read()
        if not ok: break
        if f in U or last is None: last = (blur(im, P[f], shade(im) if clip == '8500' and 2186 <= f <= 2340 else matte(im, False), False) if P.get(f)      # clean: big logo right above his hair, no hands up there
                              else im).tobytes()      # frames the edit never uses just hold
        ff.stdin.write(last); f += 1
    ff.stdin.close(); ff.wait(); print(clip, f, "frames", sum(1 for b in P.values() if b), "blurred")
