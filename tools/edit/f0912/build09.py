"""9/12: Enoxin ad with the AI avatar (uploaded Ai_edit_avatar_ads.mov), founder-reference style.
usage: python3 build09.py   (needs f0912/words.json, assets/footage/f0912/aroll.mp4 + cut_*.webm)"""
import json, re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f0712")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
from kit07 import V07, esc, ICON
from kit import LOGO
import gen

W = "/home/user/Hyperframes/f0912"
F = "../assets/footage/f0912/"
A = 54.633
END = 3.6
SCENES = [5.07, 15.1, 24.13, 32.57, 43.6]

FIX = {3.94: "project", 4.20: "manager", 35.51: "CKAPS", 31.71: "team.", 2.52: "last-last", 2.92: None}
HOT = {"bisnes", "project", "manager", "designer", "kontraktor", "kabinet", "pening", "rancang", "layout", "bajet", "kos", "naik",
       "lari", "enoxin", "design", "renovation", "satu", "team", "klinik", "ckaps", "skop", "garis", "panduan", "ubah", "dm",
       "projek", "lokasi", "premis", "reply"}

gen.CSS += r"""
.bl { top: 1440px !important; }
.dm { position: absolute; left: 90px; right: 90px; top: 760px; background: #fff; color: #15171a; border-radius: 26px; padding: 22px 26px; box-shadow: 0 22px 60px rgba(0,0,0,0.45); }
.dm-h { display: flex; align-items: center; gap: 12px; font-weight: 800; font-size: 30px; }
.dm-h i { width: 54px; height: 54px; border-radius: 50%; background: #f5c22e; display: flex; align-items: center; justify-content: center; font-style: normal; font-weight: 800; font-size: 24px; }
.dm-m { margin-top: 14px; background: #2f8cff; color: #fff; border-radius: 20px 20px 6px 20px; padding: 14px 22px; font-weight: 800; font-size: 44px; display: inline-block; }
.dm-r { margin-top: 12px; display: flex; gap: 10px; flex-wrap: wrap; }
.dm-r span { background: #f1f2f4; border-radius: 12px; padding: 8px 16px; font-weight: 800; font-size: 30px; }
"""


def words():
    out = []
    for x in json.load(open(f"{W}/words.json")):
        k = round(x["start"], 2)
        t = FIX.get(k, x["text"]) if k in FIX else x["text"]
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


def dm_card(c, start, end, t_msg, chips):
    d = c.uid("dm")
    ch = "".join(f'<span id="{d}c{i}">{esc(t)}</span>' for i, (t, _) in enumerate(chips))
    c.layers.append(f'<section id="{d}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="7">'
                    f'<div class="dm" id="{d}m"><div class="dm-h"><i>E</i>Enoxin · DM</div>'
                    f'<div class="dm-m" id="{d}t">PROJEK</div><div class="dm-r">{ch}</div></div></section>')
    J = c.js.append
    J(f'tl.fromTo("#{d}m", {{ y: 80, opacity: 0, scale: 0.9 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, {start:.3f});')
    J(f'tl.fromTo("#{d}t", {{ scale: 0, transformOrigin: "100% 100%" }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.5)" }}, {t_msg:.3f});')
    for i, (t, tt) in enumerate(chips):
        J(f'tl.fromTo("#{d}c{i}", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {tt:.3f});')
        c.sfx("pop", tt, 0.3)
    J(f'tl.to("#{d}m", {{ opacity: 0, y: -30, duration: 0.25 }}, {end - 0.25:.3f});')
    c.sfx("notification", t_msg, 0.4)


def build():
    ws = words()
    T = lambda tok, after=0.0: at(ws, tok, after)
    c = V07("v0912-avatar-ad", A + END)
    c.setup(A, {"segments": [{"clip": "ad", "out_in": 0.0}], "duration": A})
    c.aroll(F + "aroll.mp4", [(0.0, A, 0.0)])
    quiet = [(0.0, 2.2), (15.15, 17.55), (46.45, 48.95)]
    c.camera07([(T("pening"), 0.9), (T("naik"), 0.7), (T("satu"), 0.9), (T("balik"), 0.8)], quiet)


    # hook + pain
    c.behind("BISNES", 0.0, 2.2, F + "cut_bisnes.webm", kicker="Nak buka", outline=True)
    c.headline("Tapi last-last", 'JADI <span class="r">PROJECT MANAGER?</span>', T("tapi"), SCENES[0] - T("tapi") - 0.05, icon="star", top=1400)
    c.trans(SCENES[0], "whip")
    c.glass("Realiti owner bisnes", ["Kejap call designer", "Kejap kejar kontraktor", "Tukang kabinet tak datang"], SCENES[0] + 0.1,
            T("kedai") - SCENES[0] - 0.15, top=300, at=[T("call"), T("kejar"), T("tukang")], icons=[("✕", "w")] * 3)
    c.broll07(F + "br_9204.mp4", T("kejar") - 0.1, 2.1, 0.5)  # Drive: unfinished site
    c.stamp2("Kepala dah<br>pening!", T("kepala") - 0.1, SCENES[1] - T("kepala") + 0.05, top=560)
    c.sfx("error", T("kepala"), 0.2, dur=0.5)

    # solution: plan first
    c.trans(SCENES[1], "zoom")
    c.behind("RANCANG", 15.15, 2.4, F + "cut_rancang.webm", kicker="Sebenarnya kena")
    c.rcard("Rancang dulu", [("Layout siap", None, T("layout"), False), ("Bajet jelas", None, T("bajet"), False),
                             ("Baru mula kerja", "Betul", T("baru"), True)], 17.55, T("kalau") - 0.05, icon="check")
    c.glass("Kalau tak", ["Kos naik", "Masa pun lari"], T("kalau"), SCENES[2] - T("kalau") - 0.05, top=300,
            at=[T("kos"), T("masa")], icons=[("↑", "w"), ("!", "w")])
    c.broll07(F + "br_9202.mp4", T("kos") - 0.05, SCENES[2] - T("kos") - 0.05, 3.0)  # Drive: half-built partitions

    # Enoxin: one team, layout to handover
    c.trans(SCENES[2], "whip")
    c.headline("Kat Enoxin", 'KAMI <span class="g">URUSKAN</span>', SCENES[2] + 0.05, T("layout", 26) - SCENES[2] - 0.2, icon="wrench")
    c.journey(["Layout", "Design", "Renovation", "Siap"], [T("layout", 26), T("design"), T("renovation"), T("siap", 29)], T("awak"))
    c.broll07(F + "br_1003.mp4", T("renovation") - 0.1, T("siap", 29) - T("renovation") + 0.05, 0.8)  # Drive: ceiling work
    c.broll07(F + "br_klinik1.mp4", T("siap", 29) - 0.05, 2.0, 0.3, "Projek siap", icon="check")
    c.headline(None, 'SATU <span class="g">TEAM</span> SAHAJA', T("awak"), SCENES[3] - T("awak") - 0.05)

    # clinics: CKAPS
    c.trans(SCENES[3], "glitch")
    c.rcard("Projek klinik", [("Bantu urusan CKAPS", "Ikut skop", T("bantu"), False),
                              ("Layout ikut garis panduan", "Dari awal", T("garis"), False),
                              ("Tak payah ubah balik", "Jimat", T("tak", 41.5), True)], SCENES[3] + 0.1, SCENES[4] - 0.05, icon="door")
    c.broll07(F + "br_klinik2.mp4", T("bantu") - 0.15, 2.6, 1.6, "Klinik gigi · siap", icon="check")
    c.broll07(F + "br_klinik1.mp4", T("garis") - 0.2, 2.3, 9.8, "Klinik estetik · siap", icon="check")
    c.broll07(F + "br_klinik2.mp4", T("garis") + 2.1, SCENES[4] - T("garis") - 2.15, 9.3)

    # CTA
    c.trans(SCENES[4], "zoom")
    c.headline("Nak buka", 'KEDAI · OFIS · <span class="g">KLINIK?</span>', SCENES[4] + 0.1, 46.4 - SCENES[4] - 0.1, icon="star", top=1400)
    c.broll07(F + "br_klinik1.mp4", SCENES[4] + 0.05, 46.4 - SCENES[4] - 0.05, 22.5)
    c.behind("PROJEK", 46.45, 2.5, F + "cut_projek.webm", kicker="DM saya")
    dm_card(c, 49.0, A - 0.1, 49.05, [("Lokasi", T("lokasi")), ("Jenis premis", T("jenis")), ("Bajet", T("bajet", 51))])
    c.headline(None, 'SAYA SENDIRI <span class="g">REPLY</span>', T("saya", 52), A - T("saya", 52) - 0.05, top=1400)

    c.image(F + "last.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Design & Build", 'DM<em>"PROJEK"</em>', "Kedai · Ofis · Klinik", "DM sekarang", A, END, logo=LOGO)
    c.captions_ref(ws, HOT, hide=[(A, A + END)])
    c.write("/home/user/Hyperframes/compositions/v0912-avatar-ad.html", "9/12: Enoxin avatar ad")


if __name__ == "__main__":
    build()
