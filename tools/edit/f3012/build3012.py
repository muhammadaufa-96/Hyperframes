"""30/12: two BangFasz videos from a clinic makeover (client's name on the banners is blurred). Both open on a hook lifted from the middle.
n v3012-klinik-malam (IMG_8500) · b v3012-bos-pandai (IMG_8507)
usage: python3 build3012.py [n b]   (needs f3012/edit/segs_*.json, f3012/winA/*/words.json, assets/footage/f3012/*)"""
import importlib.util, sys
sys.path[:0] = ["/home/user/Hyperframes/tools/edit/f1112d", "/home/user/Hyperframes/tools/edit/f2312"]
import kit1112 as k
from kit1112 import at, norm
import broll_anim as b23
sp = importlib.util.spec_from_file_location("br3012", "/home/user/Hyperframes/tools/edit/f3012/broll_anim.py")
br = importlib.util.module_from_spec(sp); sp.loader.exec_module(br)
b23.F = br.F
embed = b23.embed

k.gen.CSS += b23.gen.CSS[len(k.gen.CSS):] if b23.gen is not k.gen else ""
k.ICON.update({"clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M12 7v5l3.5 2" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>',
               "wrench": '<svg viewBox="0 0 24 24"><path d="M21 6.5a5 5 0 0 1-6.7 4.7L7 18.5a2.1 2.1 0 0 1-3-3l7.3-7.3A5 5 0 0 1 16.5 2l-3 3 1 3 3 1z" fill="currentColor"/></svg>'})
k.W = "/home/user/Hyperframes/f3012"
k.F = F = "../assets/footage/f3012/"


def put(ws, a, b, text):
    """Replace the words that start in [a, b) by text (as BangFasz said it), spread by word length over the same time."""
    i = [n for n, x in enumerate(ws) if a - 0.005 <= x[1] < b - 0.005]
    if not i: raise KeyError((a, b, text))
    t0, t1 = ws[i[0]][1], ws[i[-1]][2]; r = [x.replace("_", " ") for x in text.split()]
    tot = sum(len(x) + 2 for x in r); out = []; t = t0
    for x in r:
        d = (t1 - t0) * (len(x) + 2) / tot; out.append([x, t, t + d]); t += d
    ws[i[0]:i[-1] + 1] = out


def segs(w):
    s = k.json.load(open(f"{k.W}/edit/segs_{w}.json"))["segments"]
    return lambda lab: next(x["out_in"] for x in s if x["label"].startswith(lab))


def breaks(ws, times):
    """Start a new caption at the word nearest each time (captions_box splits on gaps over 0.45 s)."""
    for t in times:
        i = min(range(len(ws)), key=lambda n: abs(ws[n][1] - t))
        if i: ws[i - 1][2] = min(ws[i - 1][2], ws[i][1] - 0.46)


def n():
    cid = "v3012-klinik-malam"
    c, A, ws = k.base("n", cid, {})
    put(ws, 2.92, 3.7, "11"); put(ws, 4.81, 5.1, "7"); put(ws, 7.50, 8.95, "menunjukkan jam"); put(ws, 13.49, 13.95, "Changgang."); put(ws, 16.15, 17.5, "makeover")
    put(ws, 30.47, 30.54, "tim"); put(ws, 35.77, 36.3, "Ialah"); put(ws, 38.81, 39.5, "klinik ni"); put(ws, 45.76, 46.1, "tetap"); put(ws, 55.11, 55.6, "11"); put(ws, 58.00, 59.1, "suka")
    i = next(j for j, x in enumerate(ws) if x[1] > 61.9); ws[i:i + 4] = [["sebab", 60.98, 61.45], ["apa", 61.5, 61.85], ["tau?", 61.85, 62.3], ["Pukul", 62.65, 63.05], ["7", 63.1, 63.5], ["je,", 63.5, 63.85]]; put(ws, 66.03, 66.5, "beratur")
    put(ws, 68.25, 68.6, "sebab"); put(ws, 71.63, 72.45, "bertapak dekat sini"); put(ws, 78.63, 79.4, "susun")
    cut = segs("n"); T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("sebelas", 0) if any(norm(x[0]) == "sebelas" for x in ws) else T("11"), 0.8), (T("cabaran"), 0.8), (T("ganggu"), 0.8), (T("bagus"), 0.8)], shakes=[])
    e0 = cut("okay guys")
    c.hook21("Masa nak reno cuma", "11 MALAM", "KE 7 PAGI", 0.0, e0 - 0.05, icon="clock", sub="Klinik ni buka tiap hari")
    c.trans(e0, "zoom")
    c.mtag("Pukul 12 lebih", cut("dah pukul") + 0.1, cut("kita berada") - cut("dah pukul") - 0.15, icon="clock", top=330, small="Tengah malam")
    c.pin2("Bukit Changgang", "Klinik klien", T("bukit") - 0.15, 3.2, top=330)
    c.mtag("Lebih 20 tahun", cut("20 tahun") + 0.1, cut("jadi lebih") - cut("20 tahun") - 0.2, icon="star", top=330, small="Beroperasi")
    s0, s1 = cut("persediaan"), cut("tim kita")
    c.mtag("Sedia untuk 2027", s0 + 0.1, s1 - s0 - 0.2, icon="star", top=330, small="Rupa baru")
    c.trans(s1, "whip")
    c.mtag("Tim tengah buat", s1 + 0.25, cut("cabaran yang") - s1 - 0.3, icon="hammer", top=330)
    c.stamp2("Cabaran besar?", T("cabaran") + 0.4, cut("ialah") - T("cabaran") - 0.45, top=330, cls="y")
    x0, x1 = cut("tapi"), cut("client request")
    c.stamp2("Tak boleh ganggu", T("ganggu") - 0.55, x1 - T("ganggu") + 0.45, top=330, cls="g")
    d1 = cut("lagi mencabar")
    embed(c, "d", x1, d1 - x1, [(0.5, x1 + 0.45), (2.3, T("operasi", 44.5) - 0.1), (5.0, d1)])
    q0, q1 = cut("klinik ni dia buka"), cut("setiap hari")
    c.mtag("Lagi mencabar", d1 + 0.1, q0 - d1 - 0.15, icon="bolt", top=330)
    c.mtag("Buka setiap hari", q0 + 0.1, T("tutup") - q0 - 0.4, icon="door", top=330)
    t0, t1 = T("tutup") - 0.2, cut("aku sebenarnya")
    embed(c, "c", t0, t1 - t0, [(0.6, T("11", 54) - 0.1), (1.2, T("11", 54) + 0.05), (2.65, t1 - 0.75), (4.0, t1)])
    c.trans(t1, "glitch")
    c.mtag("Suka bisnes klinik ni", cut("suka") + 0.1, cut("sebab apa") - cut("suka") - 0.2, icon="heart", top=330)
    c.stamp2("Sebab apa tau?", cut("sebab apa") + 0.05, 1.5, top=330, cls="y")
    z0, z1 = cut("pukul 7 je"), cut("mungkin salah")
    embed(c, "q", z0, z1 - z0, [(0.35, z0 + 0.3), (1.0, cut("klinik ni") + 0.4 if cut("klinik ni") > z0 else z0 + 1.6), (3.4, z0 + 4.3), (5.0, z1)])
    b0 = cut("bertapak")
    c.mtag("Dah lama bertapak", z1 + 0.2, T("dan", b0) - z1 - 0.3, icon="pin2", top=330)
    n0, o0 = cut("nanti aku"), cut("okay itu")
    c.mtag("Service pun bagus", T("dan", b0), n0 - T("dan", b0) - 0.1, icon="check", top=330)
    c.trans(n0, "whip")
    c.nextup(n0 + 0.3, o0 - 0.3, "Next video", "Reno malam", icon="hammer")
    c.trans(o0, "dip")
    c.cta(o0 + 0.35, A - 0.1, t_like=o0 + 0.8, t_share=o0 + 1.3, t_follow=o0 + 1.8, topics=[])
    breaks(ws, [T("pukul", 2.2), T("sampai"), 6.11, 6.75, 7.5, 8.99, 10.74, 12.28, 13.22, 13.98, 15.44, 16.15, 18.66, 20.47, 22.2, 24.36, 27.03, 29.74, 30.5, 31.37, 33.42, 35.77, 38.19, 39.69, 40.93, 43.45, 44.5, 45.27, 46.71, 47.7, 50.65, 52.57, 53.65, 56.21, 58.0, 59.89, 60.98, 62.65, 64.0, 64.99, 66.03, 66.85, 68.25, 69.31, 70.26, 71.24, 72.47, 74.43, 74.92, 75.73, 77.41, 78.63, 79.81, 81.07, 81.99, 83.89])
    hot = {"11", "7", "12", "malam", "pagi", "20", "tahun", "2027", "bukit", "changgang", "makeover", "enhance", "cantik", "menarik", "cabaran", "ganggu", "operasi", "request", "tetap", "mencabarnya", "setiap", "hari", "suka", "ramai", "beratur", "bertapak", "bagus", "next", "video", "susun", "rancang"}
    k.finish(c, "n", A, ws, hot, "30/12: Reno klinik 11 malam sampai 7 pagi", cid)


def b():
    cid = "v3012-bos-pandai"
    c, A, ws = k.base("b", cid, {})
    put(ws, 4.13, 4.75, "Kata CEO"); put(ws, 4.93, 5.5, "bisnes"); put(ws, 10.07, 10.55, "wiring"); put(ws, 31.66, 32.0, "bahagian"); put(ws, 33.25, 33.65, "carpenter")
    put(ws, 44.43, 44.90, "ahlinya."); put(ws, 57.45, 57.9, "Dia punya"); put(ws, 68.81, 69.3, "Changgang."); put(ws, 85.78, 86.5, "makeover"); put(ws, 93.80, 94.3, "klien")
    put(ws, 101.34, 102.8, "berpuluh ribu ringgit."); put(ws, 110.71, 111.7, "carpenter pula"); put(ws, 105.38, 105.6, "untuk") ; put(ws, 104.96, 105.3, "decide") ; put(ws, 104.60, 104.9, "cuba")
    ws[:] = [x for x in ws if not 71.5 < x[1] < 73.9]      # "ini siling baru, eh" (he points at the old ceiling) was cut after words.json was made
    N = lambda t: t - 4.933 if t > 73 else t - 2.6 if t > 38.7 else t      # -2.6: his stumble on "orang wiring, wiring, orang" was cut after words.json was made
    i, j = (next(n for n, x in enumerate(ws) if x[1] > t) for t in (35.2, 40.0))
    for x in ws: x[1], x[2] = N(x[1]), N(x[2])
    ws[i:j] = [["suruh", 34.85, 35.18], ["orang", 35.18, 35.5], ["wireman", 35.52, 35.98], ["buat.", 36.04, 36.42], ["Partition,", 36.53, 37.3]]
    put(ws, N(55.9), N(56.15), "hasil")
    cut = segs("b"); T = lambda tok, after=0.0: at(ws, tok, N(after))
    c.camera21(punches=[(T("barai"), 0.6), (T("tahu", 23), 0.8), (T("mahir"), 0.8), (T("ahlinya"), 0.8), (T("cabaran"), 0.9), (T("betul"), 0.8)], shakes=[])
    e0 = cut("kata CEO")
    c.hook21("Bos renovation", "PANDAI", "CAKAP JE!", 0.0, e0 - 0.05, icon="chat", sub="Hasil kerja pun barai")
    c.trans(e0, "zoom")
    c.mtag("CEO kena pandai semua?", e0 + 0.4, cut("haa") - e0 - 0.5, icon="star", top=330)
    w0, w1 = cut("suruh buat wiring"), cut("so macam")
    c.mtag("Wiring tak tahu", w0 + 0.05, w1 - w0 - 0.1, icon="bolt", top=330, small="Pandai cakap je")
    a0 = cut("adakah kita kata")
    c.stamp2("Macam mana tu?", w1 + 0.05, a0 - w1 - 0.1, top=330, cls="y")
    tp = T("tapi", 22)
    c.quiz(a0 + 0.2, tp - 0.05, "Bos kena pandai semua?", ["Ya, semua benda", "Tak perlu"], [T("mesti", 16) - 0.1, T("mesti", 16) + 0.4], T("perlu", 21) - 0.25, 1, icon="chat")
    c.stamp2("Tapi kena TAHU", tp + 0.25, cut("jadi") - tp - 0.1, top=330, cls="g")
    k0 = cut("bahagian kayu")
    c.mtag("Kerja halus & cantik", cut("yang lebih halus"), T("serahkan", 29) - cut("yang lebih halus") - 0.1, icon="star", top=330)
    c.mtag("Orang lebih mahir", T("serahkan", 29) + 0.05, k0 - T("serahkan", 29) - 0.15, icon="check", top=330, small="Serah pada")
    s0 = cut("serahkan kepada")
    embed(c, "t", k0, s0 - k0, [(0.3, k0 + 0.25), (1.6, T("carpenter") - 0.05), (3.2, cut("wiring, wireman")), (5.0, T("wireman") - 0.05), (6.6, T("partition") - 0.1), (9.0, T("selayaknya") - 0.05), (11.0, s0)])
    c.trans(s0, "whip")
    c.mtag("Serah pada ahlinya", s0 + 0.25, T("tapi", 44) - s0 - 0.3, icon="check", top=330)
    p0 = cut("setiap pekerja")
    c.mtag("Tahu cara kerja", T("ketua") - 0.1, T("berapa") - T("ketua"), icon="wrench", top=330, small="Ketua kena")
    c.mtag("Tahu berapa lama", T("berapa") - 0.05, T("hasil", 55) - T("berapa") - 0.15, icon="clock", top=330)
    c.mtag("Hasil tangan berbeza", T("hasil", 55), T("finishing") - T("hasil", 55) - 0.15, icon="hammer", top=330, small="Pace lain")
    l0 = cut("kemahiran")
    c.mtag("Finishing pun berbeza", T("finishing"), l0 - T("finishing") - 0.05, icon="layers", top=330)
    m0 = T("contoh", 64)
    c.stamp2("Skill seorang leader", T("kemahiran") - 0.1, m0 - T("kemahiran") - 0.05, top=330, cls="g")
    g0, g1, g2, g3, g4 = T("siling", 70), cut("ini siling lama"), cut("ganti baru"), cut("lantai juga"), cut("luar pun")
    c.pin2("Bukit Changgang", "Klinik klien", T("bukit") - 0.3, g0 - T("bukit") + 0.1, top=330)
    c.mtag("Siling baru", g0 - 0.1, g1 - g0 - 0.1, icon="star", top=330, small="Siap")
    c.trans(g1, "whip")
    c.mtag("Siling lama", g1 + 0.3, g2 - g1 - 0.4, icon="x", top=330, small="Nak cabut")
    c.mtag("Ganti sama macam ni", g2 + 0.1, g3 - g2 - 0.2, icon="check", top=330)
    c.mtag("Lantai pun buat", g3 + 0.1, g4 - g3 - 0.2, icon="layers", top=330)
    r0 = cut("makeover, tak")
    c.mtag("Bahagian luar juga", g4 + 0.1, T("cabaran") - g4 - 0.2, icon="door", top=330)
    c.stamp2("Cabaran dekat sini?", T("cabaran") - 0.05, r0 - T("cabaran"), top=330, cls="y")
    c.mtag("Makeover klinik", r0 + 0.1, T("pada", 89) - r0 - 0.2, icon="hammer", top=330, small="Nampak cantik")
    c.mtag("Tak ganggu operasi", T("pada", 89), T("sebab", 92) - T("pada", 89) - 0.1, icon="shield", top=330)
    t0, t1 = T("kalau", 94) - 0.15, cut("bagi yang terbaik")
    embed(c, "r", t0, t1 - t0, [(0.3, t0 + 0.2), (1.0, T("tutup") - 0.05), (2.0, T("hari", 95) + 0.1), (4.0, T("bising") - 0.05), (6.4, T("rugi") - 0.75), (7.6, T("berpuluh") - 0.05), (9.0, t1)])
    c.trans(t1, "glitch")
    j0 = cut("adakah benda")
    c.mtag("Bagi yang terbaik", T("cuba", 104) - 0.1, j0 - T("cuba", 104) - 0.1, icon="star", top=330)
    o0 = cut("itu saja")
    c.mtag("Takkan carpenter fikir?", j0 + 0.2, T("betul") - j0 - 0.35, icon="chat", top=330)
    c.stamp2("Betul tak?", T("betul") - 0.15, o0 - T("betul") - 0.0, top=330, cls="y", shake=False)
    c.trans(o0, "dip")
    c.cta(o0 + 1.0, A - 0.15, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    breaks(ws, [N(x) for x in [1.69, 2.61, 4.13, 6.56, 7.26, 9.17, 10.59, 11.16, 12.17, 13.39, 14.08, 15.84, 16.77, 17.27, 19.93, 20.91, 21.95, 23.01, 24.37, 25.13, 27.03, 28.57, 29.15, 29.93, 31.37, 32.42, 34.17, 34.85, 35.52, 39.13, 40.12, 40.53, 42.35, 43.68, 44.92, 45.73, 46.89, 48.09, 50.12, 50.8, 51.92, 53.18, 54.25, 55.97, 57.45, 58.45, 59.59, 60.77, 62.29, 63.64, 64.95, 66.32, 67.88, 68.59, 69.73, 70.96, 73.98, 74.87, 77.27, 78.59, 79.47, 80.26, 81.91, 82.71, 83.75, 84.63, 85.52, 87.29, 89.67, 90.72, 92.37, 93.46, 94.84, 95.8, 97.88, 99.45, 100.34, 101.34, 103.11, 105.65, 107.17, 109.2, 110.24, 111.9, 112.24, 112.73, 114.93, 117.36, 118.39, 119.24, 120.7, 121.75]])
    hot = {"pandai", "cakap", "barai", "ceo", "renovation", "semua", "wiring", "bos", "tak", "perlu", "tahu", "halus", "cantik", "mahir", "carpenter", "wireman", "partition", "siling", "selayaknya", "ahlinya", "ketua", "tempoh", "berbeza", "berbeza-beza", "pace", "finishing", "kemahiran", "leader", "bukit", "changgang", "baru", "lama", "cabut", "lantai", "cabaran", "makeover", "operasi", "3", "hari", "merana", "bising", "rugi", "berpuluh", "ribu", "ringgit", "terbaik", "like", "share", "follow"}
    k.finish(c, "b", A, ws, hot, "30/12: Bos renovation kena pandai semua benda?", cid)


if __name__ == "__main__":
    for x in sys.argv[1:] or ["n", "b"]:
        {"n": n, "b": b}[x]()
