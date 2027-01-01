"""1/1: 'before' b-roll from the 7/12 walk-through (IMG_7490), client's name blurred -> assets/footage/f0101/broll_hall.mp4 (f48-126), broll_wc.mp4 (f790-905). usage: $PY before.py"""
import cv2, subprocess, sys, numpy as np
sys.argv = ["x", "none", "none"]
import importlib.util
s = importlib.util.spec_from_file_location("lb", "/home/user/Hyperframes/tools/edit/f3012/logoblur.py"); lb = importlib.util.module_from_spec(s); s.loader.exec_module(lb)
R = "/home/user/Hyperframes/f0101/"; v = cv2.VideoCapture(R + "sdr/7490.mp4"); W, H = 1080, 1920
K, B0 = 75, [[630, 1070, 798, 1180], [615, 862, 776, 945]]


def out(name, ims):
    ff = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt601:out_range=tv", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-g", "15", "-pix_fmt", "yuv420p",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", f"/home/user/Hyperframes/assets/footage/f0101/broll_{name}.mp4"], stdin=subprocess.PIPE)
    for i in ims: ff.stdin.write(i.tobytes())
    ff.stdin.close(); ff.wait()


v.set(1, 48); I = [v.read()[1] for _ in range(48, 127)]; G = [cv2.cvtColor(cv2.resize(i, (W // lb.S, H // lb.S), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for i in I]; P = {K - 48: B0}
for st in (1, -1):
    f = K - 48; b = B0
    while 0 <= f + st < len(I): b = [lb.carry(G[f], G[f + st], x) for x in b]; f += st; P[f] = b
J = [lb.blur(i, P[n]) for n, i in enumerate(I)]; out("hall", J)
cv2.imwrite(R + "sheets/hall.jpg", np.hstack([cv2.resize(J[i], (270, 480)) for i in range(0, len(J), 11)]))
v.set(1, 790); out("wc", [i for ok, i in (v.read() for _ in range(790, 906)) if ok])
