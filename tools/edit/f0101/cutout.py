"""person cutouts for the covers: cut/f_<w>.png -> cut/m_<w>.png (MODNet, whole frame)"""
import cv2, sys, numpy as np, onnxruntime as ort
C = "/home/user/Hyperframes/f0101/cut/"
s = ort.InferenceSession("/tmp/claude-0/s/406430557267/scratchpad/modnet.onnx", providers=["CPUExecutionProvider"])
for w in sys.argv[1:]:
    im = cv2.imread(f"{C}f_{w}.png"); H, W = im.shape[:2]
    x = cv2.resize(im, (576, 1024), interpolation=cv2.INTER_AREA)[:, :, ::-1].astype(np.float32) / 127.5 - 1
    a = s.run(None, {s.get_inputs()[0].name: x.transpose(2, 0, 1)[None]})[0][0, 0]
    a = np.clip((a - .1) / .8, 0, 1); big = (a > .5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(big)
    keep = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8); keep = cv2.dilate(keep, np.ones((15, 15)))
    a = cv2.resize((a * keep).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(f"{C}m_{w}.png", np.dstack([im, np.clip(a * 255, 0, 255).astype(np.uint8)]))
