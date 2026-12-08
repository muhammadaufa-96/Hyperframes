"""7/12 edits in the founder-reference style: (a) Masjid KLIA site, (b) Klinik Perak makeover, (c) custom cabinet unit.
usage: python3 build07.py a|b|c"""
import json, re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f0712")
from kit07 import V07, esc
import gen

W = "/home/user/Hyperframes/f0712"
F = "../assets/footage/f0712/"
END = 3.2

FIX = {
    "a": {0.04: "Guys,", 4.57: "KLIA2", 4.70: None, 5.64: "alang-alang", 17.69: "KLIA", 33.94: None, 46.78: "Besar", 47.59: "kan? Besar!",
          48.08: None, 56.67: "KLIA,", 57.37: "make", 58.47: "Kawasan", 60.64: "berwuduk.", 61.95: "bahagian"},
    "b": {0.29: "Okay", 20.64: "klinik", 33.67: "CKAPS", 34.25: None, 41.63: "CKAPS", 61.73: "bilik", 62.96: "bilik", 81.20: None,
          83.52: "CKAPS,", 85.30: "renovation."},
    "c": {5.75: "tahun", 6.02: "2027", 6.29: None, 6.62: None, 9.29: "Tadaa!", 21.91: "cabinet", 27.83: "feature", 36.13: None, 62.66: "Korang"},
}
HOT = {
    "a": {"klia2", "site", "ducting", "security", "system", "masjid", "klia", "makeover", "penambahbaikan", "sebahagian", "progres",
          "struktur", "piping", "electrical", "mechanical", "lay", "besar", "ablution", "like", "share"},
    "b": {"perak", "make", "over", "klinik", "baru", "kondisi", "asal", "cabaran", "dua", "limited", "space", "ckaps", "bilik", "toilet",
          "pintu", "kedua", "tempoh", "singkat", "treatment", "consultation", "transform", "komen", "like", "share", "follow"},
    "c": {"something", "2027", "tadaa", "showroom", "alhamdulillah", "unit", "custom", "cabinet", "counter", "feature", "kayu", "supply",
          "janitor", "potong", "projek-projek", "partnership", "id", "like", "share", "follow"},
}


def words(w):
    out = []
    for x in json.load(open(f"{W}/winA/{w}/words.json")):
        k = round(x["start"], 2)
        t = FIX[w].get(k, x["text"]) if k in FIX[w] else x["text"]
        if t is None:
            continue
        out.append([t, x["start"], x["end"]])
    for i in range(len(out) - 1):
        out[i][2] = min(out[i][2], out[i + 1][1])
    return out


def at(ws, tok, after=0.0):
    for x in ws:
        if x[1] >= after and re.sub(r"[^\w'-]", "", x[0]).lower() == tok.lower():
            return x[1]
    raise KeyError(f"{tok} after {after}")


def label(c, text, start, dur, icon="star"):
    l = c.uid("bl")
    c.layers.append(f'<section id="{l}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="bl" id="{l}m">{c.ico(icon)}{esc(text)}</div></section>')
    c.js.append(f'tl.fromTo("#{l}m", {{ x: -300, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "expo.out" }}, {start:.3f});')
    c.js.append(f'tl.to("#{l}m", {{ opacity: 0, duration: 0.2 }}, {start + dur - 0.2:.3f});')
    c.sfx("pop", start, 0.3)


def base(w, cid):
    segs = json.load(open(f"{W}/edit/segs_{w}.json"))
    A = segs["duration"]
    c = V07(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + f"aroll_{w}.mp4", [(0.0, A, 0.0)])
    return c, A, words(w)


def finish(c, w, A, ws, title, cid):
    c.image(F + f"last_{w}.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("bangfasz", 'Follow<em>for more</em>', "Renovation · Business · Life", "+ Follow bangfasz", A, END, logo=None)
    c.captions_ref(ws, HOT[w], hide=[(A, A + END)])
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", title)


def build_a():
    cid = "v0712a-masjid-klia"
    c, A, ws = base("a", cid)
    T = lambda tok, after=0.0: at(ws, tok, after)
    quiet = [(0.0, 2.6)]
    c.camera07([(T("klia", 14), 0.9), (T("makeover"), 0.9), (T("progres"), 0.9), (T("ablution"), 1.0)], quiet)
    c.header("01", "Site visit · Masjid KLIA", 2.65, 64.1)
    c.behind("SITE", 0.0, 2.6, F + "cut_a_hook.webm", kicker="Singgah", outline=True)
    c.headline("Jam 12 tengah hari", 'ON THE WAY <span class="g">KLIA2</span>', 2.65, T("dekat") - 2.65 - 0.05, icon="clock")
    c.broll07(F + "broll_7348.mp4", T("dekat") - 0.1, 2.9, 62.0)
    c.rcard("Skop kita di site", [("Ducting", "Kerja kita", T("ducting"), False), ("Security system", "Kerja kita", T("security"), False)],
            T("dekat") + 0.2, T("masjid") - 0.2, icon="wrench", top=420)
    c.broll07(F + "broll_7349.mp4", T("untuk", 12) - 0.3, 2.0, 0.5, "Wiring di site")
    c.headline("Projek", 'MASJID <span class="g">KLIA</span>', T("masjid"), T("jom") - T("masjid") - 0.1, icon="mosque")
    c.trans(18.18, "whip")
    c.broll07(F + "broll_7348.mp4", 19.3, 2.2, 74.0)
    c.rcard("Makeover masjid", [("Makeover & penambahbaikan", "Pihak masjid", T("makeover"), False),
                                ("Sebahagian kerja", "Kita", T("sebahagian"), True)], T("makeover") - 0.35, 27.25, icon="mosque")
    c.broll07(F + "broll_7348.mp4", 21.6, 2.0, 58.0)
    c.trans(27.32, "zoom")
    c.headline("Progres kerja", 'TEAM <span class="g">KITA</span>', 27.45, 4.3)
    c.broll07(F + "broll_7348.mp4", 31.5, 2.1, 68.0, "Bilik satu lagi", icon="door")
    c.section("02", "Tengah buat", "Struktur", 33.95, 2.9)
    c.broll07(F + "broll_7348.mp4", 36.1, 1.9, 64.0)
    c.rcard("Bila nak lay M&E?", [("Piping", None, T("piping"), False), ("Elektrikal", None, T("electrical"), False),
                                  ("Mekanikal", None, T("mechanical"), False), ("Waktu struktur berjalan", "Jawapan", T("tengah", 44.5), True)],
            37.3, 46.55, icon="wrench")
    c.broll07(F + "broll_7348.mp4", 44.3, 2.2, 77.0)
    c.broll07(F + "broll_7348.mp4", 46.45, 1.6, 79.0)
    c.stamp2("Besar!", 46.75, 1.15, top=560, cls="y", shake=False)
    label(c, "Dah lay: sebahagian", T("lay", 49.9), 2.6, icon="wrench")
    c.trans(53.93, "glitch")
    c.headline("Skop makeover", 'MASJID <span class="g">KLIA</span>', 54.0, 3.6, icon="mosque")
    c.rcard("Bahagian yang dinaik taraf", [("Kawasan ablution", None, T("ablution"), False), ("Bilik-bilik", None, T("bilik-bilik"), False)],
            57.8, 64.0, icon="star")
    c.trans(64.14, "dip")
    c.cta(64.2, A - 0.1, t_like=T("like"), t_share=T("share"), t_follow=T("share") + 0.6, topics=[])
    finish(c, "a", A, ws, "7/12: Site visit Masjid KLIA", cid)


def build_b():
    cid = "v0712b-klinik-perak"
    c, A, ws = base("b", cid)
    T = lambda tok, after=0.0: at(ws, tok, after)
    quiet = [(0.0, 2.8), (68.6, 71.2)]
    c.camera07([(T("klinik"), 0.9), (T("singkat"), 0.9), (T("comply"), 0.8)], quiet)
    c.header("02", "Projek · Klinik Perak", 2.85, T("kalau", 73) - 0.05)
    c.behind("PERAK", 0.0, 2.8, F + "cut_b_hook.webm", kicker="Makeover klinik di", outline=True)
    BR = json.load(open("/home/user/Hyperframes/tools/edit/f0712/broll_b.json"))
    labels = {0: ("On the way · Perak", "star"), 1: ("Kondisi asal", "door"), 3: ("Toilet · ikut CKAPS", "door"),
              5: ("Bilik treatment", "door")}
    for i, (clip, st, d, ms, _) in enumerate(BR):
        if i == 6:
            d = 68.55 - st                      # stop before the TRANSFORM cutout
        lab = labels.get(i)
        if i == 3:
            lab = None                          # the challenge card already names the toilet
        c.broll07(F + f"broll_{clip}.mp4", st, d, ms, lab[0] if lab else None, icon=lab[1] if lab else "star")
    c.headline("Projek baru", 'MAKEOVER <span class="g">KLINIK</span>', 5.75, 4.6, icon="wrench")
    c.headline("Klinik sedia ada", 'JADI <span class="g">MACAM BARU</span>', T("inilah", 12.5), T("inilah", 17) - T("inilah", 12.5) - 0.9, icon="star")
    label(c, "Before", 18.5, 2.3, icon="door")
    c.headline("Cabaran utama", 'ADA <span class="g">2 BENDA</span>', T("cabaran") - 0.1, T("pertama") - T("cabaran") + 0.3, icon="star")
    c.rcard("Cabaran 01 · Ruang terhad", [("Comply CKAPS", "Wajib", T("comply"), False), ("Tambah bilik", None, T("penambahan"), False),
                                          ("Toilet ikut CKAPS", "Bukaan pintu", T("toilet"), False)],
            T("pertama") + 0.1, T("dan", 44.5) - 0.1, icon="door")
    c.section("02", "Cabaran", "Tempoh singkat", T("dan", 44.5) + 1.2, 3.8, sub="Amanah klien")
    c.rcard("Cabaran 02 · Masa", [("Amanah klien", None, T("amanah"), False), ("Siap dalam tempoh singkat", "Deadline", T("singkat"), True)],
            T("diberikan") - 0.3, 58.0, icon="clock")
    label(c, "Jadi bilik treatment", T("treatment"), 1.5, icon="door")
    label(c, "Bilik consultation", T("consultation") - 0.2, 2.2, icon="door")
    c.behind("TRANSFORM", 68.6, 2.6, F + "cut_b_transform.webm", kicker="Fully")
    c.headline("Daripada sekarang", 'KE <span class="g">WAJAH BARU</span>', 71.25, T("kalau", 73) - 71.25 - 0.05, icon="star")
    c.comment_ask(T("kalau", 73), T("jangan", 78) - 0.1, "Nak tengok hasil!", T("komen", 75))
    c.cta(T("jangan", 78), A - 0.1, t_like=T("like"), t_share=T("share", 79.9), t_follow=T("follow", 80.5),
          topics=[("CKAPS", T("ckaps", 83)), ("Commercial", T("commercial")), ("Residential", T("residential"))])
    finish(c, "b", A, ws, "7/12: Makeover klinik di Perak", cid)


def build_c():
    cid = "v0712c-custom-cabinet"
    c, A, ws = base("c", cid)
    T = lambda tok, after=0.0: at(ws, tok, after)
    quiet = [(8.9, 11.4), (23.5, 26.0)]
    c.camera07([(T("unit"), 0.9), (T("supply"), 0.8), (T("partnership"), 1.0)], quiet)
    c.header("03", "Update · Target 2027", 0.2, 62.6)
    c.headline("Hari tu aku janji", 'NAK SHARE <span class="g">SOMETHING</span>', 0.0, 3.55, icon="star")
    c.teaser(3.6, 7.15, t_j=3.75, t_target=T("target"), t_year=T("2027"))
    c.trans(7.2, "zoom")
    c.headline(None, 'NAK TAHU <span class="g">APA?</span>', 7.25, 1.6)
    c.behind("TADAA!", 8.9, 2.5, F + "cut_c_tadaa.webm")
    c.sfx("sparkle", 9.3, 0.45)
    c.headline("Showroom kita", 'TENGAH <span class="g">SIAP</span>', 11.45, T("dan", 13.9) - 11.45, icon="wrench")
    c.headline("Alhamdulillah", '+1 <span class="g">UNIT BARU</span>', T("satu", 16.5) - 0.2, T("custom") - T("satu", 16.5) + 0.1, icon="star")
    c.broll07(F + "broll_7500.mp4", 22.1, 1.35, 29.0)
    c.behind("CUSTOM", 23.5, 2.5, F + "cut_c_custom.webm", kicker="Semua kita")
    c.rcard("Kita custom sendiri", [("Counter", None, T("counter"), False), ("Feature wall", None, T("feature"), False),
                                    ("Semua kerja kayu", None, T("kayu"), False), ("Supply terus ke site", "Next", T("supply"), True)],
            26.05, 36.0, icon="wrench")
    c.broll07(F + "broll_7500.mp4", 35.6, 2.0, 30.5, "Bengkel custom", icon="wrench")
    label(c, "Counter", T("counter", 38), 2.2, icon="wrench")
    label(c, "Janitor rack", T("janitor"), 1.9, icon="wrench")
    label(c, "Tengah potong", T("potong"), 1.2, icon="wrench")
    c.trans(48.09, "whip")
    c.headline("Seterusnya", 'PROJEK <span class="g">AKAN DATANG</span>', 48.15, 4.7, icon="star")
    c.broll07(F + "broll_7500.mp4", 52.9, 2.0, 32.5)
    c.headline("InsyaAllah", 'PARTNERSHIP <span class="g">DENGAN ID</span>', T("mula") - 0.2, 62.55 - T("mula") + 0.2, icon="hand")
    c.trans(62.66, "dip")
    c.cta(62.7, A - 0.2, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    finish(c, "c", A, ws, "7/12: Unit baru custom cabinet", cid)


if __name__ == "__main__":
    {"a": build_a, "b": build_b, "c": build_c}[sys.argv[1]]()
