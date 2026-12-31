"""31/12: number plates in the car-park shots. Text detector (rapidocr) on the car strip every 5th used frame -> det/8542.json {frame: [boxes]}. $PY platedet.py"""
import cv2, json, numpy as np, os
from concurrent.futures import ProcessPoolExecutor
W = "/home/user/Hyperframes/f3112/"
RUNS = [(345, 528), (40, 288), (533, 1096), (1152, 1383), (3507, 4371)]


def go(j):
    from rapidocr_onnxruntime import RapidOCR
    cv2.setNumThreads(1)
    o = RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1).text_det
    a, b, y0, y1 = j; c = cv2.VideoCapture(W + "sdr/8542.mp4"); c.set(1, a); out = {}
    for f in range(a, b):
        ok, im = c.read()
        if (f - a) % 5: continue
        s = cv2.resize(im[y0:y1], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); B = []
        for x0 in (0, 960):
            r = o(s[:, x0:x0 + 1200])[0]
            for q in (r if r is not None else []):
                q = np.array(q); x, y = q.min(0); X, Y = q.max(0); x, X = (x + x0) / 2, (X + x0) / 2; y, Y = y / 2 + y0, Y / 2 + y0
                if 14 < X - x < 150 and 6 < Y - y < 50 and (X - x) > 1.2 * (Y - y): B.append([int(x), int(y), int(X), int(Y)])
        out[f] = B
    return out


if __name__ == "__main__":
    J = []
    for a, b in RUNS:
        for s in range(a, b, 60): J.append((s, min(b, s + 60), *((820, 1240) if a < 3000 else (840, 1260))))
    D = {}
    with ProcessPoolExecutor(3) as x:
        for d in x.map(go, J): D.update(d)
    os.makedirs(W + "det", exist_ok=True); json.dump(D, open(W + "det/auto.json", "w")); print(len(D), sum(map(len, D.values())))
