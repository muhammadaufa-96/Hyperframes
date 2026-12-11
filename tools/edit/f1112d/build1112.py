"""11/12 edits, usual style: m (Maggi Thailand), t (site tour klinik gigi), k (kabinet material), f (feature wall), h (hujan hujung tahun).
usage: python3 build1112.py m|t|k|f|h"""
import re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
from kit1112 import base, finish, at, norm, tmap, Y, G, R


def plyfix(ws):
    for x in ws:
        x[0] = re.sub(r"(?i)play ?wood", "plywood", x[0])
        x[0] = re.sub(r"(?i)jipson", "gypsum", x[0])
        x[0] = re.sub(r"(?i)c-caps", "CKAPS", x[0])
        x[0] = re.sub(r"(?i)alostar", "Alor Setar", x[0])
    return ws


# ---------------------------------------------------------------- m: Maggi Thailand
def build_m():
    cid = "v1112m-maggi-thailand"
    fix = {0.03: "Orang", 1.66: None, 9.25: "Dekat,", 14.12: None, 14.60: "Kedah", 16.27: "Perjalanan je, geng.", 30.31: None, 30.46: None,
           30.61: None, 33.25: "kuey teow.", 33.79: "Bolehlah", 35.36: None, 35.49: "datang", 35.65: None, 35.86: None, 36.17: "guys.",
           36.79: "itu", 38.90: "the next", 39.10: "video."}
    c, A, ws = base("m", cid, fix)
    T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("thailand"), 0.8), (T("sendiri"), 0.7), (T("santai-santai"), 0.8)], shakes=[T("allah")])
    c.hook21("Orang cakap", "MAGGI", "THAILAND", 0.0, 3.3, icon="bowl", sub="Kena makan sendiri")
    c.trans(9.18, "whip")
    c.pin2("Danok", "Sempadan Kedah · Thailand", T("border") - 0.3, 3.2, top=470)
    c.trans(17.88, "zoom")
    c.broll_snd("7613", 18.30, 1.95, 3.2, vol=0.08)
    c.stamp2("Memang<br>sedap!", T("memang") - 0.05, 1.9, top=520, cls="y")
    c.broll_snd("7613", 21.20, 1.4, 15.6, vol=0.08)
    c.hearts("Sedap kan?", 22.68, 2.2, top=180)
    c.trans(25.17, "wipe", "Nak santai?", "Singgah<br>sini")
    c.glass("Menu dia", ["Mee Maggi", "Kuey teow"], 27.6, 6.6, top=430, at=[T("maggi", 28), T("kueyteow")])
    c.broll_snd("7613", 33.95, 2.35, 21.8, label="Gerai tepi jalan", vol=0.08)
    c.trans(36.35, "dip")
    c.cta(36.4, A - 0.3, t_like=36.9, t_share=37.5, t_follow=38.1, topics=[])
    hot = {"maggi", "thailand", "sedap", "sendiri", "border", "kedah", "santai-santai", "mee", "kuey", "teow", "sini"}
    finish(c, "m", A, ws, hot, "11/12: Maggi Thailand di Danok", cid)


# ---------------------------------------------------------------- t: site tour
def build_t():
    cid = "v1112t-site-tour-klinik"
    fix = {4.42: "spot", 6.92: "Alor Setar.", 13.24: "renovation", 15.08: "handover", 21.37: "Jamal", 35.99: "pertama.", 40.75: "bahagian",
           41.11: None, 41.31: "sinki.", 55.55: "two tone.", 67.82: "So", 68.27: None, 75.16: "bawah kabinet.", 81.41: None, 81.59: "carpentry,",
           91.84: "rating", 18.96: None, 30.89: "ini akan jadi", 96.52: "korang boleh"}
    c, A, ws = base("t", cid, fix)
    M = tmap("t")
    T = lambda tok, after=0.0: at(ws, tok, M(after))
    c.camera21(punches=[(T("z"), 0.8), (T("custom"), 0.9), (T("kilang"), 0.8), (T("extend"), 0.9), (T("lawa"), 0.9)])
    c.hook21("Site check · Alor Setar", "KLINIK", "GIGI", 0.0, 3.0, icon="tooth", sub="Progress kerja")
    c.pin2("Alor Setar", "Kedah", T("alorsetar") - 0.1, 2.6, top=470)
    c.atoz(T("daripada") - 0.15, M(15.9), ["Submission", "Design", "Renovation", "Handover"],
           [T("submission"), T("design"), T("renovation"), T("handover")], T("z"))
    c.trans(M(16.02), "wipe", "Jom", "Tengok<br>site")
    c.chip("Boss Jamal", T("bos", 20.5), 2.2, x=70, y=560, yellow=True)
    c.broll_snd("7628", T("custom") - 0.2, M(27.35) - T("custom") + 0.2, 4.0, label="Kaunter custom")
    c.broll_snd("7633", M(27.35), 2.45, 0.6)
    c.mtag("Feature wall", M(27.45), 2.3, icon="wave", top=440)
    c.mtag("Waiting area", T("waiting") - 0.1, 1.8, icon="star", top=440)
    c.mtag("Bilik surgery", T("bilik", 33), 2.9, icon="tooth", top=440, small="01")
    c.broll_snd("7632", M(36.55), 2.3, 0.3, label="Pintu · buat di kilang")
    c.trans(M(38.89), "whip")
    c.mtag("Sinki", M(38.95), 2.4, icon="drop", top=440)
    c.mtag("Casting area", T("ruangan") - 0.1, 2.6, icon="layers", top=440)
    c.trans(M(45.34), "zoom")
    c.mtag("X-ray room", T("x-ray") - 0.1, 2.0, icon="shield", top=440)
    c.broll_snd("7636", T("tiling") - 0.3, 2.3, 0.6, label="Finishing tiling")
    c.mtag("Cat two tone", T("cat") - 0.1, 1.7, icon="layers", top=440)
    c.trans(M(56.06), "wipe", "Satu lagi", "Extend<br>belakang")
    c.mtag("Dinding asal kedai", T("dinding") - 0.2, 2.2, icon="door", top=440)
    c.stamp2("Asal: laman<br>kosong", T("kosong") - 0.1, 1.8, top=520)
    c.mtag("Extend", T("extend") - 0.1, 2.4, icon="hammer", top=440, small="+ bilik")
    c.stamp2("+ Bilik extra", T("extra") - 0.3, 1.5, top=520, cls="y")
    c.broll_snd("7647", M(69.4), 2.9, 1.4, label="Tabletop")
    c.broll_snd("7638", M(72.3), 2.85, 0.8, label="Tiling bawah kabinet")
    c.trans(M(75.16), "glitch")
    c.mtag("Bilik air", T("kawasan") - 0.1, 2.2, icon="drop", top=440)
    c.stamp2("Hampir<br>siap!", T("siap") - 0.05, 1.6, top=520, cls="y")
    c.broll_snd("7638", M(81.36), 1.95, 3.6, label="Carpentry")
    c.scale10(T("menurut") - 0.1, M(94.74), T("skala"), q="Lawa ke tak?")
    c.trans(M(94.78), "dip")
    c.cta(M(94.80), A - 0.3, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    hot = {"spot", "check", "progress", "dental", "clinic", "a", "z", "handover", "kaunter", "custom", "feature", "wall", "waiting",
           "surgery", "kilang", "sinki", "casting", "x-ray", "tiling", "two", "tone", "extend", "bilik-bilik", "extra", "tabletop", "kabinet",
           "siap", "carpentry", "lawa", "rating", "1", "10", "komen", "like", "share", "follow", "jamal"}
    finish(c, "t", A, ws, hot, "11/12: Site check klinik gigi Alor Setar", cid)


# ---------------------------------------------------------------- k: kabinet material
def build_k():
    cid = "v1112k-kabinet-material"
    fix = {11.59: "drug", 23.28: "plywood.", 24.51: "melamin,", 27.32: "melamin", 30.93: "kelemahan", 31.04: "dan", 35.16: None,
           69.15: "Formica.", 99.61: "for", 103.37: "See", 44.84: None}
    c, A, ws = base("k", cid, fix)
    ws = plyfix(ws)
    M = tmap("k")
    T = lambda tok, after=0.0: at(ws, tok, M(after))
    c.camera21(punches=[(T("blockboard"), 0.9), (T("murah"), 0.8), (T("flexible"), 0.9), (T("sendiri"), 0.8)], shakes=[T("kelemahan")])
    c.hook21("Ramai tanya", "KABINET", "PAKAI APA?", 0.0, 3.2, icon="cabinet", sub="Untuk projek komersial")
    c.glass("Kabinet komersial", ["Counter reception", "Drug dispensary", "Tabletop"], M(8.5), M(14.9) - M(8.5), top=430,
            at=[T("counter"), T("dispensary"), T("tabletop")])
    c.trans(M(14.95), "wipe", "Jawapan", "Blockboard<br>+ plywood")
    c.versus(M(22.8), M(35.95), ("Melamin", "Paling murah", "Tak suggest", R, "x"), ("Blockboard<br>+ plywood", "Tahan & senang dibentuk", "Pilihan kami", G, "check"),
             t_a=T("melamin", 24) - 0.1, t_b=T("melamin", 24) + 0.6, t_no=T("kelemahan"), t_win=T("murah") + 0.3)
    c.glass("Kenapa blockboard + plywood", ["01 · Lebih tahan", "02 · Senang buat bentuk"], M(36.0), M(44.8) - M(36.0), top=430,
            at=[T("pertama"), T("bentuk")])
    c.trans(M(44.84), "zoom")
    c.mtag("Rangka: blockboard", T("blockboard", 47) - 0.1, 2.2, icon="layers", top=440)
    c.mtag("Surface: plywood", T("surface") - 0.2, 2.0, icon="layers", top=440)
    c.mtag("Flexible plywood", T("flexible") - 0.2, 3.0, icon="wave", top=440, small="Ikut ketebalan")
    c.trans(M(58.59), "glitch")
    c.nextup(M(59.4), M(64.15), "Next video", "Ketebalan plywood", icon="layers")
    c.trans(M(64.24), "whip")
    c.broll_snd("7647", M(65.0), 2.6, 3.0, label="Laminate · Formica")
    c.pin2("Counter reception", "Klinik gigi · Alor Setar", T("counter", 70) - 0.2, 3.6, top=470)
    c.trans(M(77.10), "wipe", "Pintu", "Material<br>sama")
    c.broll_snd("7632", T("prefer", 81) - 0.2, M(85.6) - T("prefer", 81) + 0.2, 0.4, label="Pintu · blockboard + plywood")
    c.stamp2("Semua buat<br>sendiri!", T("semua", 87.5) - 0.1, 1.7, top=520, cls="y")
    c.broll_snd("7638", M(89.4), 4.0, 1.0, label="Soft close")
    c.trans(M(93.46), "dip")
    c.cta(M(93.5), A - 0.3, t_like=T("like"), t_share=T("share", 94), t_follow=T("follow", 97),
          topics=[("CKAPS", T("ckaps")), ("Commercial", T("commercial")), ("Residential", T("residential"))])
    hot = {"kabinet", "komersial", "material", "counter", "reception", "dispensary", "tabletop", "blockboard", "plywood", "plywood.",
           "melamin", "kelemahan", "murah", "ketahanan", "bentuk", "mudah", "flexible", "ketebalan-ketebalan", "laminate", "formica",
           "pintu", "sendiri", "soft", "close", "like", "share", "follow", "ckaps"}
    finish(c, "k", A, ws, hot, "11/12: Kabinet komersial pakai material apa", cid)


# ---------------------------------------------------------------- f: feature wall
def build_f():
    cid = "v1112f-feature-wall"
    fix = {0.02: None, 5.41: "Ramai", 5.71: None, 13.44: "Alor Setar.", 17.26: "A to Z.", 18.29: "site", 22.90: "renovation",
           25.32: "design", 50.42: "gypsum", 50.79: "board", 59.75: "skim,", 75.93: "bahagian", 76.19: "waiting", 76.37: "area,",
           79.29: "style waving.", 80.01: "Cuba", 83.01: None, 83.25: "korang,", 85.01: "Ni", 88.52: "main dengan", 89.56: None, 91.44: "Korang boleh"}
    c, A, ws = base("f", cid, fix)
    ws = plyfix(ws)
    M = tmap("f")
    T = lambda tok, after=0.0: at(ws, tok, M(after))
    c.camera21(punches=[(T("partition", 33), 0.9), (T("premium"), 0.7), (T("buruk"), 0.8), (T("led"), 0.8)], shakes=[T("buruk")])
    opts = ["Kayu", "Batu bata", "Gypsum board"]
    c.quiz(0.1, M(5.2), "Korang rasa material apa?", opts, [2.4, 2.9, 3.4], None, 2)
    c.trans(M(5.29), "whip")
    c.pin2("Alor Setar", "Klinik gigi · A to Z", T("alorsetar") - 0.1, 2.6, top=470)
    c.atoz(T("atoz") - 0.2, M(24.5), ["Submission", "Design 3D", "Renovation", "Handover"],
           [T("submission", 19), T("3d"), T("renovation"), T("handover")], T("atoz") + 0.2)
    c.trans(M(24.65), "wipe", "Feature wall", "Material<br>kami")
    c.quiz(M(29.4), M(34.6), "Jawapan", opts, [M(29.5), M(29.6), M(29.7)], T("gypsum") - 0.1, 2)
    c.glass("Kenapa gypsum board?", ["Kos sederhana", "Tak terlalu premium", "Tak terlalu murah"], M(40.0), M(47.4) - M(40.0), top=430,
            at=[T("costing"), T("premium"), T("low")])
    c.trans(M(49.30), "glitch")
    c.mtag("Kelemahan", T("kelemahan") - 0.1, 2.4, icon="x", top=440)
    c.mtag("Workmanship", T("workmanship") - 0.1, 2.6, icon="hammer", top=440)
    c.stamp2("Nampak<br>buruk!", T("buruk") - 0.05, 1.8, top=520)
    c.mtag("Partition", M(61.05), 2.0, icon="layers", top=440)
    c.trans(M(66.04), "zoom")
    c.mtag("Waiting area", T("waiting", 66.5) - 0.1, 1.6, icon="star", top=440)
    c.trans(M(68.33), "whip")
    c.mtag("Fokus tempat penting", T("fokus") - 0.2, 2.8, icon="star", top=440)
    c.broll_snd("7633", T("feature", 78) - 0.3, M(80.0) - T("feature", 78) + 0.3, 0.8, label="Style waving")
    c.comment_ask(M(80.05), M(82.9), "Material apa?", M(80.5))
    c.stamp2("Partition<br>juga!", T("partition", 84) - 0.1, 1.6, top=520, cls="y")
    c.broll_snd("7633", M(87.6), 1.95, 3.2, label="Main dengan LED")
    c.trans(M(89.56), "dip")
    c.comment_ask(M(89.6), M(94.7), "Nak tahu pasal...", T("komen", 91))
    c.cta(M(94.81), A - 0.3, t_like=T("like"), t_share=T("share", 95.5), t_follow=T("follow", 98),
          topics=[("CKAPS", T("ckaps")), ("Commercial", T("commercial")), ("Residential", T("residential"))])
    hot = {"material", "feature", "wall", "wall,", "gypsum", "board", "partition", "partition.", "costing", "premium", "low", "kelemahan",
           "workmanship", "buruk", "waiting", "penting", "style", "waving", "led", "dental", "clinic", "handover", "like", "share", "follow", "ckaps"}
    finish(c, "f", A, ws, hot, "11/12: Feature wall pakai material apa", cid)


# ---------------------------------------------------------------- h: hujan hujung tahun
def build_h():
    cid = "v1112h-hujan-hujung-tahun"
    fix = {0.06: "Hujung-hujung", 20.01: "Puncak", 27.00: "Alor Setar,"}
    c, A, ws = base("h", cid, fix)
    T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("mencabar"), 0.9), (T("extend"), 0.8), (T("bocor"), 0.9)], shakes=[T("banjir"), T("kereta")])
    c.hook21("Hujung tahun", "RENOVATION", "MENCABAR!", 0.0, 3.4, icon="drop")
    c.rain(T("banjir") - 0.6, 10.3 - T("banjir") + 0.6)
    c.stamp2("Banjir!", T("banjir") - 0.05, 1.6, top=520)
    c.trans(10.33, "whip")
    c.mtag("Makin kerap", T("makin") - 0.1, 3.0, icon="drop", top=440)
    c.pin2("Puncak Alam", "Selangor", T("puncak") - 0.2, 2.8, top=470)
    c.stamp2("Kereta tak<br>boleh lalu!", T("kereta") - 0.1, 1.9, top=520)
    c.trans(24.96, "wipe", "Cabaran", "Site<br>Alor Setar")
    c.pin2("Alor Setar", "Klinik gigi", T("alorsetar") - 0.2, 2.6, top=470)
    c.mtag("Extend belakang", T("extend") - 0.1, 2.6, icon="hammer", top=440)
    c.broll_snd("7638", 33.47, 2.0, 0.5)
    c.mtag("Lebih besar · + bilik", T("bilik") - 0.3, 2.0, icon="door", top=440)
    c.trans(41.92, "zoom")
    c.rain(42.0, T("bocor") - 42.0 + 0.2)
    c.mtag("Hujan setiap hari", T("setiap") - 0.1, 2.0, icon="drop", top=440)
    c.stamp2("0 bocor!", T("bocor") - 0.05, 1.9, top=520, cls="g")
    c.trans(49.74, "dip")
    c.nextup(49.8, 53.9, "Next video", "Cara extend", icon="hammer")
    c.cta(54.0, A - 0.2, t_like=T("like"), t_share=T("like") + 0.4, t_follow=T("follow"), topics=[])
    hot = {"hujung-hujung", "tahun", "renovation", "mencabar", "banjir", "hujan", "lebat", "puncak", "alam", "kereta", "cabaran", "site",
           "alor", "setar", "dental", "clinic", "extend", "besar", "bilik", "alhamdulillah", "bocor", "follow", "like"}
    finish(c, "h", A, ws, hot, "11/12: Renovation hujung tahun musim hujan", cid)


if __name__ == "__main__":
    {"m": build_m, "t": build_t, "k": build_k, "f": build_f, "h": build_h}[sys.argv[1]]()
