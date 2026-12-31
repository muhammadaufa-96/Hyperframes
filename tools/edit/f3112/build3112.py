"""31/12: year-end video (IMG_8542) with his 2026 photos.   usage: python3 build3112.py   (needs f3112/edit/segs_e.json, f3112/winA/e/words.json, assets/footage/f3112/*)
Transition story: corporate -> business down -> back to what he does best; then Feb-Dis prints, curtain, workshop, 2027, prayers, team."""
import importlib.util, sys
sys.path[:0] = ["/home/user/Hyperframes/tools/edit/f1112d", "/home/user/Hyperframes/tools/edit/f2312"]
import kit1112 as k
from kit1112 import at
import broll_anim as b23
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
br = load("br3112", "/home/user/Hyperframes/tools/edit/f3112/broll_anim.py")
h = load("b3012", "/home/user/Hyperframes/tools/edit/f3012/build3012.py")      # put / breaks
b23.F = br.F; embed = b23.embed; put, breaks = h.put, h.breaks
k.W = "/home/user/Hyperframes/f3112"; k.F = F = "../assets/footage/f3112/"
k.gen.CSS += """
.pr { position: absolute; inset: 0; } .pr img { position: absolute; left: 50%; box-shadow: 0 26px 60px rgba(0,0,0,0.55); }
.pr-bg { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }
.mo { position: absolute; left: 0; right: 0; top: 250px; display: flex; justify-content: center; }
.mo div { background: #f5c22e; color: #15171a; font-weight: 800; font-size: 64px; line-height: 1; padding: 16px 38px; border-radius: 16px; box-shadow: 0 14px 34px rgba(0,0,0,0.4); }
"""
SZ = {"feb": (1024, 779), "mac": (1024, 697), "apr": (884, 1164), "ogs1": (791, 1164), "nov": (884, 1164), "dis1": (884, 1164), "dis2": (674, 1164)}


def prints(c, items, end):
    """items: (photo, month, time). Every print drops on the pile and stays until end."""
    t0 = items[0][2]; p = c.uid("pr"); J = c.js.append
    c.layers.append(f'<section id="{p}" class="clip" data-start="{t0:.3f}" data-duration="{end - t0:.3f}" data-track-index="4"><img class="pr-bg" src="{F}pr_bg.jpg" alt=""></section>')
    for i, (n, mo, t) in enumerate(items):
        w, hh = SZ[n]; e = f"{p}i{i}"; r = (-4, 3, -2, 4, -3, 2)[i % 6]; nx = items[i + 1][2] if i + 1 < len(items) else end
        c.layers.append(f'<section id="{e}" class="clip" data-start="{t:.3f}" data-duration="{end - t:.3f}" data-track-index="{5 + i}"><div class="pr"><img id="{e}g" src="{F}pr_{n}.jpg" alt="" style="width:{w}px;height:{hh}px;margin-left:{-w // 2}px;top:{960 - hh // 2}px"></div></section>')
        c.layers.append(f'<section id="{e}m" class="clip" data-start="{t:.3f}" data-duration="{nx - t:.3f}" data-track-index="14"><div class="mo"><div id="{e}t">{mo}</div></div></section>')
        J(f'tl.fromTo("#{e}g", {{ scale: 1.5, rotation: {r * 3}, opacity: 0 }}, {{ scale: 1, rotation: {r}, opacity: 1, duration: 0.24, ease: "power3.out" }}, {t:.3f});')
        J(f'tl.fromTo("#{e}t", {{ y: -30, scale: 0.8 }}, {{ y: 0, scale: 1, duration: 0.2, ease: "back.out(2.4)" }}, {t:.3f});')
        c.sfx("click", t, 0.3)


def fulls(c, items, end, vol=0.25):
    for i, (n, t) in enumerate(items):
        nx = items[i + 1][1] if i + 1 < len(items) else end
        if n.endswith(".mp4"): c.broll(F + n, t, nx - t, 0.4, zoom=(1.02, 1.08))
        else: c.image(F + f"ph_{n}.jpg", t, nx - t, zoom=((1.02, 1.1), (1.1, 1.02))[i % 2])
        c.sfx("whoosh-short", t - 0.05, vol)


def main():
    cid = "v3112-tutup-2026"
    c, A, ws = k.base("e", cid, {})
    put(ws, 7.60, 8.2, "transisi"); put(ws, 9.10, 10.46, "dan terlampau"); put(ws, 14.64, 14.9, "adalah,"); put(ws, 18.55, 19.3, "nikmat"); put(ws, 22.59, 23.1, "insyaAllah"); put(ws, 37.96, 38.2, "Perak.")
    put(ws, 39.50, 39.7, "kaunter."); put(ws, 39.76, 40.9, "Dan dekat"); put(ws, 46.91, 48.2, "di Cheras, Permaisuri,"); put(ws, 53.45, 54.7, "sinki"); put(ws, 59.90, 60.0, "fly"); put(ws, 65.57, 66.1, "2027")
    put(ws, 66.71, 68.2, "terus maju ke hadapan,"); put(ws, 69.65, 69.9, "azam"); put(ws, 76.60, 76.7, "projek"); put(ws, 78.54, 78.6, "tim buat."); put(ws, 79.23, 79.5, "Okay,")
    ws[:] = [x for x in ws if x[0] != "lah." and not (x[0] == "So" and 60.8 < x[1] < 61)]
    s = k.json.load(open(f"{k.W}/edit/segs_e.json"))["segments"]; cut = lambda lab: next(x["out_in"] for x in s if x["label"].startswith(lab)); T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("dapat"), 0.4), (T("alhamdulillah"), 0.9), (T("manfaat"), 0.8), (T("maju"), 0.9), (T("azam"), 0.8)], shakes=[])
    e0 = cut("2026 tahun")
    c.hook21("Tak sangka apa aku dah harungi", "2026", "DAH HABIS", 0.0, e0 - 0.05, icon="star", sub="Tahun transisi untuk aku")
    c.trans(e0, "zoom")
    # 1. corporate -> down -> back up
    p0, p1, p2, p3 = T("tahun", 7) - 0.4, T("dan", 9), 10.46, T("dan", 12.9) - 0.02
    fulls(c, [("corp1", p0), ("corp2", p0 + 0.45), ("corp3", p0 + 0.9), ("down", p1), ("up1", p2), ("up2", p2 + 0.8), ("up3", p2 + 1.6)], p3)
    c.mtag("JV bisnes down teruk", p0 + 0.92, p1 - p0 - 0.92, icon="x", top=330, small="Awal 2026")
    c.mtag("Kerugian 7 angka", p1 + 0.05, p2 - p1 - 0.05, icon="x", top=330); c.sfx("impact-bass-2", p1 + 0.1, 0.35, dur=1.0)
    c.mtag("Aku bangkit semula", p2 + 0.05, 1.5, icon="bolt", top=330)
    c.mtag("Fokus kepakaran aku", p2 + 1.6, p3 - p2 - 1.62, icon="hammer", top=330)
    # 2. alhamdulillah + the year in prints
    q0, q1 = T("kasih") - 0.05, cut("2027 lebih")
    c.stamp2("Alhamdulillah", T("alhamdulillah"), q0 - T("alhamdulillah") - 0.05, top=330, cls="y")
    v0 = q0 + 1.95; v1 = v0 + 1.1; d = (q1 - v1) / 4
    prints(c, [("feb", "FEB", q0), ("mac", "MAC", q0 + 0.65), ("apr", "APR", q0 + 1.3)], v0)
    fulls(c, [("jeep.mp4", v0)], v1)
    c.layers.append(f'<section id="mjul" class="clip" data-start="{v0:.3f}" data-duration="{v1 - v0:.3f}" data-track-index="14"><div class="mo"><div>JUL</div></div></section>')
    prints(c, [("ogs1", "OGOS", v1), ("nov", "NOV", v1 + d), ("dis1", "DIS", v1 + 2 * d), ("dis2", "DIS", v1 + 3 * d)], q1)
    c.trans(q1, "dip")
    m0, m1 = T("menjadi") - 0.1, T("memberi")
    c.mtag("Jadi lebih baik", m0, m1 - m0 - 0.05, icon="star", top=330, small="2027")
    c.mtag("Lebih bagi manfaat", m1, T("lebih", 28.8) - m1 - 0.1, icon="heart", top=330)
    c.mtag("Terus sukses", T("lebih", 28.8), cut("menutup") - T("lebih", 28.8), icon="bolt", top=330)
    # 3. curtain
    t0, t1 = T("penutup") - 0.05, cut("sekarang ni")
    embed(c, "t", t0, t1 - t0, [(0.35, t0 + 0.35), (1.0, T("menutup") - 0.05), (2.3, T("projek", 36) - 0.35), (3.0, T("perak") - 0.05), (5.0, t1 + 0.6)])
    c.trans(t1, "whip")
    s2 = cut("dan dekat"); s3 = cut("custom meja"); s4 = cut("site Cheras"); s5 = cut("ini adalah"); s6 = cut("insyaAllah")
    c.pin2("Perak", "Kaunter klinik", t1 + 0.2, s2 - t1 - 0.25, top=330)
    c.mtag("Meja bentuk bulat", T("custom") - 0.05, s4 - T("custom"), icon="hammer", top=330, small="Custom")
    c.pin2("Cheras, Permaisuri", "Site kita", T("site") - 0.1, T("makan") - T("site"), top=330)
    c.mtag("Meja makan", T("makan"), s5 - T("makan") - 0.02, icon="check", top=330)
    c.pin2("Perak", "Sinki klinik", T("sinki") - 0.1, s6 - T("sinki"), top=330)
    # 4. 2027
    y0, y1 = cut("2027 fly") + 0.05, cut("akhir kata")
    embed(c, "y", y0, y1 - y0, [(0.35, y0 + 0.3), (1.3, T("2027", 58) - 0.05), (2.2, T("nanti", 59) + 0.1), (2.5, T("fly") - 0.1), (4.3, y1)])
    c.trans(y1, "dip")
    g0 = T("doakan", 64)
    c.mtag("Doa aku untuk korang", g0, T("maju") - g0 - 0.15, icon="heart", top=330)
    z0 = T("tercapai", 68)
    c.stamp2("Terus maju", T("maju") - 0.05, z0 - T("maju"), top=330, cls="y", shake=False)
    w0 = cut("doakan aku")
    c.mtag("Azam korang tercapai", z0 + 0.05, w0 - z0 - 0.1, icon="check", top=330)
    v = T("sukses", 75) - 0.05; o0 = T("tim", 78) + 0.95
    c.mtag("Doakan aku dan tim", T("doakan", 71), v - T("doakan", 71) - 0.1, icon="heart", top=330)
    fulls(c, [("tim.mp4", v), ("tim1", v + 1.45), ("tim2", v + 2.4)], o0)
    c.mtag("Aku dan tim", v + 0.1, o0 - v - 0.15, icon="hammer", top=330)
    c.trans(o0, "dip")
    e1 = cut("see you")
    c.stamp2("Jumpa tahun depan", e1 + 0.05, A - e1 - 0.15, top=330, cls="y", shake=False); c.sfx("chime", e1 + 0.2, 0.3)
    breaks(ws, [6.13, 7.3, 9.1, 10.55, 11.68, 12.92, 13.96, 14.90, 15.78, 18.01, 19.37, 22.43, 24.03, 25.01, 26.51, 27.42, 28.21, 29.16, 30.53, 31.72, 33.94, 35.91, 36.91, 38.26, 39.01, 39.76, 42.04, 43.0, 44.88, 46.91, 48.24, 49.1, 50.74, 52.51, 54.71, 56.03, 56.73, 58.13, 59.4, 60.92, 61.82, 62.81, 63.63, 64.28, 65.12, 66.43, 67.37, 68.3, 69.47, 71.07, 73.14, 74.45, 75.09, 76.43, 77.47, 79.23, 80.47, 82.51, 84.31])
    hot = {"2026", "2027", "sangka", "harungi", "transisi", "terlampau", "alhamdulillah", "tuhan", "nikmat", "baik", "manfaat", "sukses", "tirai", "projek", "perak", "kaunter", "custom", "bulat", "cheras", "permaisuri", "makan", "sinki", "klinik", "fly", "jauh", "doakan", "maju", "tercapai", "azam", "tim"}
    c.image(F + "last_e.jpg", A, k.END, zoom=(1.0, 1.06))
    c.end_card("bangfasz", 'Selamat<em>tahun baru</em>', "Jumpa lagi 2027", "+ Follow bangfasz", A, k.END, logo=None)
    c.layers.append(f'<audio id="mus" src="{F}music_d.wav" data-start="0" data-duration="{A + k.END:.3f}" data-track-index="12" data-volume="1"></audio>')
    c.captions_box(ws, hot, hide=[(A, A + k.END)])
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "31/12: 2026 dah habis, jumpa 2027")


if __name__ == "__main__": main()
