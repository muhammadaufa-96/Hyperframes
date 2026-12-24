"""24/12: two BangFasz videos about a restaurant makeover that keeps trading (client's name/logo/3D design blurred on request).
m v2412-makeover (IMG_8398) · t v2412-siapa-cakap (IMG_8401)
usage: python3 build2412.py [m t]   (needs f2412/edit/segs_*.json, f2412/winA/*/words.json, assets/footage/f2412/*)"""
import importlib.util, sys
sys.path[:0] = ["/home/user/Hyperframes/tools/edit/f1112d", "/home/user/Hyperframes/tools/edit/f2312"]
import kit1112 as k
from kit1112 import at, norm
import broll_anim as b23
sp = importlib.util.spec_from_file_location("br2412", "/home/user/Hyperframes/tools/edit/f2412/broll_anim.py")
br = importlib.util.module_from_spec(sp); sp.loader.exec_module(br)
b23.F = br.F
embed = b23.embed

k.gen.CSS += b23.gen.CSS[len(k.gen.CSS):] if b23.gen is not k.gen else ""
k.W = "/home/user/Hyperframes/f2412"
k.F = F = "../assets/footage/f2412/"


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


def retime(ws):
    """Video m was tightened after the first delivery: words.json and the times below stay on the first cut (segs_m_first.json); move them to the new one."""
    old, new = (k.json.load(open(f"{k.W}/edit/segs_{x}.json"))["segments"] for x in ("m_first", "m"))
    def N(t):
        o = next((x for x in old if x["out_in"] <= t < x["out_out"]), old[-1]); v = o["src_in"] + t - o["out_in"]
        for x in new:
            if v < x["src_in"]: return x["out_in"]
            if v < x["src_out"]: return x["out_in"] + v - x["src_in"]
        return new[-1]["out_out"] + v - new[-1]["src_out"]
    def O(v): return next(x["out_in"] + v - x["src_in"] for x in new if x["src_in"] <= v < x["src_out"])
    src = {"di": (15.38, 15.50), "saat": (15.50, 15.78), "tengah": (15.92, 16.22), "renovasi": (16.35, 16.80), "nanti": (16.80, 17.10),     # the clean second takes
           "yang": (26.65, 26.85), "mana": (26.85, 27.12), "klien": (27.14, 27.50), "request": (27.57, 27.97)}
    for x in ws:
        a = norm(x[0])
        if a in src and (13.4 <= x[1] < 16.5 or 21.2 <= x[1] < 25.2): x[1], x[2] = O(src[a][0]), O(src[a][1])
        elif a == "aku" and 13.1 < x[1] < 13.2: x[1], x[2] = O(13.32), O(13.62)
        else: x[1], x[2] = N(x[1]), max(N(x[1]) + 0.06, N(x[2] - 0.002))
    for a, b in zip(ws, ws[1:]): a[2] = min(a[2], b[1])
    return N


def m():
    cid = "v2412-makeover"
    c, A, ws = k.base("m", cid, {})
    put(ws, 16.50, 18.0, "so macam mana nak buat?"); put(ws, 27.1, 29.29, "sambil tu diorang makeover juga.")
    put(ws, 34.39, 34.64, "4"); put(ws, 46.77, 47.94, "tengah makeover,"); put(ws, 47.93, 49.8, "sambil tu terus beroperasi.")
    put(ws, 49.79, 51.5, "macam korang tengok kedai sebelum ni,"); put(ws, 51.65, 53.3, "inilah dia rupa kedai sebelum ni.")
    put(ws, 53.29, 54.4, "So kita"); put(ws, 54.74, 55.5, "enhancekan"); put(ws, 59.40, 61.6, "persiapan korang pada tahun_baru 2027 nanti.")
    put(ws, 61.66, 63.4, "So inilah dia guys."); put(ws, 65.73, 66.6, "custom,"); put(ws, 67.45, 67.9, "khas"); put(ws, 68.68, 69.6, "China.")
    put(ws, 71.71, 75.2, "So nantikanlah video seterusnya, macam mana hasil dia nanti."); put(ws, 75.30, 77.9, "Kalau nak tengok hasil dia, jangan lupa komen dekat bawah nak.")
    put(ws, 78.03, 78.2, "Dan"); put(ws, 80.74, 81.8, "Dan jom support aku dengan"); put(ws, 83.02, 83.85, "Itu saja."); put(ws, 85.30, 85.7, "Assalamualaikum.")
    put(ws, 20.0, 20.4, "berlaku")
    N = retime(ws)
    T = lambda tok, after=0.0: at(ws, tok, N(after) - 0.02 if after else 0.0)
    cut = segs("m")
    c.camera21(punches=[(T("rugi", 35), 0.8), (T("challenge"), 0.8), (T("komen"), 0.9)], shakes=[])

    c.hook21("Kedai tak payah tutup lama", "MAKEOVER", "360 DARJAH", 0.0, 5.3, icon="hammer", sub="Duit tetap masuk")
    c.mtag("Masih generate duit", T("still") - 0.1, min(2.3, T("tak", 9.9) - T("still") - 0.15), icon="bolt", top=330)
    c.mtag("Pelanggan tetap selesa", T("tak", 9.9) - 0.1, 3.0, icon="heart", top=330)
    q = cut("mana nak buat")
    c.stamp2("Macam mana?", T("macam", 16.4) - 0.05, 1.75, top=330, cls="y")
    c.mtag("Request klien", cut("yang mana klien") + 0.05, T("teruskan") - cut("yang mana klien") - 0.1, icon="chat", top=330, small="Jangan tutup lama")
    c.mtag("Reno waktu malam", T("teruskan") + 0.1, cut("sebab bagi") - T("teruskan") - 0.35, icon="hammer", top=330, small="Lepas tutup")

    t0, t1 = cut("kena tutup"), cut("jadi")
    embed(c, "k", t0, t1 - t0, [(1.1, T("4", 32.4) - 0.05), (3.4, T("berpuluh") - 0.1), (5.0, t1 - 0.1)])
    c.trans(t1, "whip")
    c.stamp2("Ambil challenge!", T("challenge") - 0.1, 2.5, top=330, cls="g")
    s0 = cut("yang kita buat")
    c.trans(s0, "zoom")
    c.pin2("Kedai klien", "Seri Permaisuri", s0 + 0.5, cut("sambil tu terus") - s0 - 0.6, top=250)
    c.mtag("Terus beroperasi", cut("sambil tu terus") + 0.05, cut("macam korang") - cut("sambil tu terus") - 0.1, icon="check", top=250, small="Reno malam")
    c.mtag("Kedai sebelum ni", cut("macam korang") + 0.1, cut("so kita") - cut("macam korang") - 0.2, icon="door", top=330)
    t0, t1 = cut("cuba enhancekan"), cut("persiapan")
    embed(c, "v", t0, t1 - t0, [(0.5, t0 + 0.35), (2.1, T("nampak") - 0.2), (3.0, T("cantik", 57) - 0.1), (5.0, t1)])
    c.mtag("Siap untuk 2027", T("persiapan") + 0.1, cut("ini kita tempah") - T("persiapan") - 0.3, icon="star", top=330, small="Tahun baru")
    p0, p1, p2 = cut("ini kita tempah"), cut("kita tempah khas"), cut("ini pun sama")
    c.mtag("Panel merah", p0 + 0.2, p1 - p0 - 0.3, icon="layers", top=330, small="Custom")
    embed(c, "c", p1, p2 - p1, [(0.3, p1 + 0.12), (0.6, p1 + 0.2), (3.05, T("china") + 0.05), (5.0, p2)])
    n0 = cut("so")
    n0 = next(x["out_in"] for x in k.json.load(open(f"{k.W}/edit/segs_m.json"))["segments"] if x["label"] == "so")
    c.mtag("Panel metalik", p2 + 0.1, n0 - p2 - 0.15, icon="layers", top=330, small="Custom juga")
    c.trans(n0, "whip")
    ask = cut("kalau nak tengok")
    c.mtag("Next, hasil siap", T("video", 71) - 0.1, ask - T("video", 71) - 0.1, icon="star", top=330, small="Nantikan")
    end = cut("button like")
    c.comment_ask(ask + 0.15, end - 0.15, "nak", T("komen") - 0.1)
    c.trans(end, "dip")
    c.cta(end + 0.5, A - 0.2, t_like=T("like"), t_share=T("support"), t_follow=T("follow"), topics=[])
    breaks(ws, [N(x) for x in [0.72, 2.3, 3.4, 5.62, 7.57, 9.48, 13.4, 16.5, 17.38, 18.14, 21.27, 25.25, 27.1, 29.29, 30.26, 31.6, 32.58, 33.9, 35.07, 35.95, 37.5, 39.98, 42.3, 43.2, 44.86, 45.56, 47.93, 49.8, 51.65, 53.29, 55.96, 58.34, 59.14, 61.66, 63.46, 66.77, 69.7, 71.71, 73.3, 75.3, 75.8, 76.4, 78.03, 79.7, 80.06, 80.74, 81.6, 83.02, 84.0, 85.3]])
    hot = {"makeover", "360", "darjah", "cantik", "generate", "duit", "keselesaan", "pelanggan", "klien", "request", "beroperasi", "4", "minggu", "rugi", "berpuluh", "ribu", "ringgit",
           "challenge", "happen", "enhancekan", "menarik", "2027", "tahunbaru", "tahun baru", "custom", "khas", "china", "seterusnya", "komen", "nak.", "like", "support", "follow"}
    k.finish(c, "m", A, ws, hot, "24/12: Makeover kedai 360 darjah tanpa tutup lama", cid)


def t():
    cid = "v2412-siapa-cakap"
    c, A, ws = k.base("t", cid, {})
    put(ws, 1.32, 1.8, "tengah"); put(ws, 3.31, 4.12, "makeover"); put(ws, 5.98, 6.5, "tak boleh?"); put(ws, 8.40, 8.7, "geng!"); put(ws, 10.31, 11.5, "Cheras, Seri_Permaisuri.")
    put(ws, 16.63, 17.0, "ada"); put(ws, 17.48, 17.8, "diorang"); put(ws, 19.10, 20.0, "Kita enhancekan"); put(ws, 24.23, 25.23, "macam korang tengok ni.")
    put(ws, 26.89, 27.05, "diorang"); put(ws, 30.61, 32.0, "diorang berpuluh ribu ringgit."); put(ws, 35.86, 36.7, "enhancekan"); put(ws, 40.93, 41.9, "berpuluh-puluh ribu.")
    put(ws, 44.43, 44.75, "tengah"); put(ws, 45.11, 46.1, "Ini big boss kita."); put(ws, 47.04, 47.8, "custom."); put(ws, 47.75, 48.7, "Ini kita"); ws[:] = [x for x in ws if not (x[0] == "kita" and 51.0 < x[1] < 51.5)]
    put(ws, 50.39, 51.18, "khas untuk"); put(ws, 51.18, 54.76, "kedai makan klien kita yang dekat Seri_Permaisuri ni untuk klien kita ni."); put(ws, 54.76, 56.3, "Ini pun kita custom,")
    put(ws, 58.40, 59.96, "jenis kalis air tu,"); put(ws, 64.31, 65.4, "klien kita kat sini."); put(ws, 65.44, 68.3, "Counter pun, counter pun kita enhancekan dia.")
    put(ws, 70.60, 72.0, "Kalau korang komen nak,"); put(ws, 71.96, 73.3, "nanti aku akan share."); put(ws, 75.30, 75.8, "satu"); put(ws, 80.20, 82.3, "Sini totally akan berubah jadi baru.")
    put(ws, 82.25, 83.15, "Jadi itu saja."); put(ws, 85.01, 85.3, "Assalamualaikum.")
    T = lambda tok, after=0.0: at(ws, tok, after)
    cut = segs("t")
    c.camera21(punches=[(T("mesti"), 0.8), (T("luar"), 0.8), (T("merugikan"), 0.9), (T("komen"), 0.9), (T("totally"), 0.9)], shakes=[])

    c.hook21("Siapa cakap", "MAKEOVER", "TAK BOLEH?", 0.0, 5.3, icon="hammer", sub="Kedai tengah operasi")
    c.stamp2("Mesti boleh!", T("mesti") - 0.1, 1.5, top=330, cls="g")
    c.pin2("Seri Permaisuri", "Cheras", T("cheras") - 0.1, 3.6, top=330)
    c.mtag("Terus beroperasi", cut("sedia ada"), cut("enhancekan rupa") - cut("sedia ada") + 1.1, icon="check", top=330, small="Reno malam")
    c.stamp2("Luar biasa", T("luar") - 0.05, 1.7, top=330, cls="g")
    t3 = T("3", 28)
    c.stamp2("Tutup 3-4 minggu?", t3 - 0.1, T("merugikan") - t3, top=330, cls="y")
    c.stamp2("Rugi puluhan ribu", T("berpuluh") - 0.1, 1.55, top=330, cls="y")
    c.mtag("Ambil challenge", T("challenge") - 0.1, 2.9, icon="bolt", top=330)
    w0, w1 = cut("sedia ada ni"), cut("dan kalau korang")
    c.broll(F + "broll_site.mp4", w0, w1 - w0, media_start=0.0, zoom=(1.0, 1.08))
    c.sfx("whoosh-short", w0 - 0.05, 0.3); c.sfx("whoosh-short", w1 - 0.05, 0.3)
    c.mtag("Kerja waktu malam", w0 + 0.3, w1 - w0 - 0.5, icon="hammer", top=330, small="Esok buka")
    s0 = cut("inilah dia")
    c.trans(s0, "zoom")
    c.mtag("Tengah buat", s0 + 0.3, cut("big boss") - s0 - 0.35, icon="hammer", top=330)
    c.mtag("Big boss kita", cut("big boss") + 0.05, 1.05, icon="star", top=330)
    p0, p1 = cut("dari China"), cut("kedai makan")
    c.mtag("Panel merah", cut("ini kita custom") + 0.15, p0 - cut("ini kita custom") - 0.2, icon="layers", top=330, small="Custom")
    embed(c, "m", p0, p1 - p0, [(0.25, p0 + 0.15), (1.85, T("china") + 0.1), (2.15, T("china") + 0.35), (2.55, T("khas", 50) - 0.1), (3.4, p1)])
    c.mtag("Khas kedai makan", p1 + 0.15, cut("ini pun kita") - p1 - 0.25, icon="bowl", top=330, small="Dari China")
    f0, m0, k0, a0 = cut("finishing"), cut("metalik"), cut("counter pun"), cut("so kalau nak")
    c.trans(cut("ini pun kita"), "whip")
    c.mtag("Kalis air", T("kalis") - 0.1, m0 - T("kalis"), icon="drop", top=330, small="Finishing tiang")
    c.mtag("Panel metalik", m0 + 0.1, k0 - m0 - 0.2, icon="layers", top=330, small="Custom juga")
    c.mtag("Counter", k0 + 0.1, a0 - k0 - 0.2, icon="cabinet", top=330, small="Naik taraf")
    tb = cut("meja custom")
    c.comment_ask(a0 + 0.9, tb - 0.15, "nak", T("komen") + 0.1)
    c.trans(tb, "whip")
    c.mtag("Meja custom", T("satu", 75) - 0.1, 3.0, icon="cabinet", top=330, small="Akan datang")
    c.stamp2("Jadi baru!", T("baru") - 0.35, 1.0, top=330, cls="g")
    end = cut("itu saja")
    c.trans(end, "dip")
    c.cta(end + 0.35, A - 0.15, t_like=end + 0.75, t_share=end + 1.2, t_follow=end + 1.7, topics=[])
    breaks(ws, [0.95, 2.57, 4.12, 5.49, 6.59, 8.77, 9.94, 11.62, 13.11, 14.54, 15.73, 17.04, 19.14, 20.57, 22.23, 23.61, 24.2, 25.23, 26.62, 27.73, 29.58, 30.61, 32.05, 33.55, 35.05, 36.76, 37.31, 38.17, 39.26, 40.09, 40.93, 41.96, 43.27, 44.11, 45.11, 46.19, 47.75, 50.0, 51.4, 54.76, 56.34, 58.4, 59.96, 61.44, 61.95, 63.03, 65.44, 68.4, 69.45, 70.6, 71.96, 73.43, 74.42, 75.56, 77.35, 78.97, 80.2, 82.25, 83.19, 85.01])
    hot = {"siapa", "tak", "boleh", "boleh?", "makeover", "360", "darjah", "mesti", "geng", "cheras", "seri permaisuri", "seripermaisuri", "klien", "beroperasi", "enhancekan", "luar", "3", "4", "minggu", "merugikan",
           "berpuluh", "ribu", "ringgit", "challenge", "cantik", "custom", "china", "khas", "kalis", "air", "counter", "komen", "share", "meja", "totally", "baru"}
    k.finish(c, "t", A, ws, hot, "24/12: Siapa cakap kedai tengah operasi tak boleh makeover", cid)


if __name__ == "__main__":
    for x in sys.argv[1:] or ["m", "t"]:
        {"m": m, "t": t}[x]()
