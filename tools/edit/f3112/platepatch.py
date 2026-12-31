"""31/12: the silver car that passes at 63 s; its plate (src frames 3598-3613) is blurred on the finished aroll_e.mp4.   usage: $PY platepatch.py"""
import cv2, os, subprocess, numpy as np
from plateblur import lb, W, H
A = "/home/user/Hyperframes/assets/footage/f3112/aroll_e.mp4"; T = A.replace("aroll_e", "aroll_p"); K = {3597: [305, 1095, 365, 1132], 3602: [205, 1088, 268, 1130], 3607: [102, 1076, 184, 1125], 3612: [18, 1069, 98, 1114]}; F0 = 3588 - 1882
c = cv2.VideoCapture(A); ff = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", A, "-map", "0:v", "-map", "1:a", "-c:a", "copy", "-vf", "scale=out_color_matrix=bt601:out_range=tv", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-g", "30", "-keyint_min", "30",
      "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", T], stdin=subprocess.PIPE); n = 0
while True:
    ok, im = c.read()
    if not ok: break
    s = n + F0
    if 3597 <= s <= 3612 and 1882 <= n < 1907: im = lb.blur(im, [[float(np.interp(s, list(K), [b[i] for b in K.values()])) for i in range(4)]], lb.matte(im), False)
    ff.stdin.write(im.tobytes()); n += 1
ff.stdin.close(); ff.wait(); os.replace(T, A); print(n)
