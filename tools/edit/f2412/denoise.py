"""24/12: no mic on set. DeepFilterNet3 (ONNX, 48 kHz) pulls the voice out of fans, traffic and room noise, then the voice is lifted.
Needs py3.11 + DeepFilterLib, onnxruntime, numpy<2, soundfile and MODEL (huggingface soniqo/DeepFilterNet3-ONNX).
usage: python denoise.py <in 48k mono wav> <out wav> <model.onnx> [max attenuation dB, 0 = no limit] [lag]"""
import sys
import numpy as np, onnxruntime as ort, soundfile as sf
from libdf import DF, erb, erb_norm, unit_norm
NB, ORD, LOOK = 96, 5, 2


def enhance(x, model, limit=0.0, lag=0):
    st = DF(sr=48000, fft_size=960, hop_size=480, nb_bands=32, min_nb_erb_freqs=2)
    w = st.erb_widths(); n = len(x)
    pad = np.concatenate([x, np.zeros(960 + (-n) % 480, np.float32)]).astype(np.float32)[None]
    S = st.analysis(pad)                                              # [1, T, 481]
    fe = erb_norm(erb(S, w), 0.99)[:, None]; u = unit_norm(S[..., :NB].copy(), 0.99)
    fs = np.stack([u.real, u.imag], 1).astype(np.float32)
    if lag:
        sh = lambda a: np.concatenate([a[:, :, lag:], np.zeros_like(a[:, :, :lag])], 2)
        fe, fs = sh(fe), sh(fs)
    m, c = ort.InferenceSession(model, providers=["CPUExecutionProvider"]).run(["erb_mask", "df_coefs"], {"feat_erb": fe.astype(np.float32), "feat_spec": fs})
    gain = np.repeat(m[0, 0], np.asarray(w).astype(int), axis=1)      # [T, 481]
    E = S[0] * gain; T = E.shape[0]
    P = np.pad(S[0, :, :NB], ((ORD - 1 - LOOK, LOOK), (0, 0))); C = c[0, ..., 0] + 1j * c[0, ..., 1]
    E[:, :NB] = sum(P[k:k + T] * C[k] for k in range(ORD))
    if limit:
        a = 10 ** (-limit / 20); E = E * (1 - a) + S[0] * a
    y = st.synthesis(E[None].astype(np.complex64))[0]
    return y[480:480 + n], m[0, 0]


if __name__ == "__main__":
    x, sr = sf.read(sys.argv[1], dtype="float32"); assert sr == 48000 and x.ndim == 1
    y, _ = enhance(x, sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 0, int(sys.argv[5]) if len(sys.argv) > 5 else 0)
    sf.write(sys.argv[2], y, sr)
