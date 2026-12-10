"""10/12: Enoxin clinic RM88K ad, AI avatar (uploaded Video_ads_avatar_ai.mov), founder-reference style.
usage: python3 -I build10.py   (needs f1012/words.json, assets/footage/f1012/aroll.mp4 + cut_*.webm,
                                 b-roll from assets/footage/f0912/br_klinik*.mp4)"""
import json, re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f0712")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
from kit07 import V07, esc
from kit import LOGO
import gen

W = "/home/user/Hyperframes/f1012"
F = "../assets/footage/f1012/"
F9 = "../assets/footage/f0912/"
A = 44.9
END = 3.6
SCENES = [10.625, 19.79, 26.46]

# whisper fixes, keyed by word start time
FIX = {4.65: "CKAPS", 14.2: "CKAPS", 27.7: "CKAPS", 10.59: "Rahsianya", 15.46: "siling,", 23.99: "kos",
       25.9: "Kat", 26.21: "Enoxin.", 26.53: None, 38.7: "WhatsApp", 39.25: "Enoxin.", 39.3: None, 39.48: None,
       40.27: None, 44.14: "lot", 44.27: "doktor."}
HOT = {"rm88,000", "ckaps", "kualiti", "pesakit", "dinding", "siling", "lantai", "lampu", "custom", "bajet", "lari",
       "layout", "inspection", "kos", "submission", "enoxin", "hidden", "charge", "duit", "shoplot", "whatsapp",
       "lokasi", "saiz", "tinggi", "percaya", "klinik"}

gen.CSS += r"""
.bl { top: 1470px !important; }
.slam { position: absolute; left: 0; right: 0; top: 1440px; text-align: center; }
.slam b { display: inline-block; font-weight: 800; font-size: 150px; line-height: 1; text-transform: uppercase; color: #fff;
  text-shadow: 0 8px 0 rgba(0,0,0,0.35), 0 0 40px rgba(0,0,0,0.5); border-bottom: 14px solid #f5c22e; padding-bottom: 6px; }
.wa { position: absolute; left: 90px; right: 90px; top: 760px; background: #fff; color: #15171a; border-radius: 26px; padding: 22px 26px; box-shadow: 0 22px 60px rgba(0,0,0,0.45); }
.wa-h { display: flex; align-items: center; gap: 12px; font-weight: 800; font-size: 30px; }
.wa-h i { width: 54px; height: 54px; border-radius: 50%; background: #25d366; color: #fff; display: flex; align-items: center; justify-content: center; font-style: normal; font-weight: 800; font-size: 24px; }
.wa-m { margin-top: 14px; background: #dcf8c6; color: #15171a; border-radius: 20px 20px 6px 20px; padding: 14px 22px; font-weight: 800; font-size: 40px; display: inline-block; }
.wa-r { margin-top: 12px; display: flex; gap: 10px; flex-wrap: wrap; }
.wa-r span { background: #f1f2f4; border-radius: 12px; padding: 8px 16px; font-weight: 800; font-size: 30px; }
"""


def words():
    out = []
    for x in json.load(open(f"{W}/words.json")):
        k = round(x["start"], 2)
        t = FIX[k] if k in FIX else x["text"]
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


def slam(c, word, t, dur):
    s = c.uid("sl")
    c.layers.append(f'<section id="{s}" class="clip" data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="slam"><b id="{s}w">{esc(word)}</b></div></section>')
    c.js.append(f'tl.fromTo("#{s}w", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(2)" }}, {t:.3f});')
    c.sfx("pop", t, 0.35)


def wa_card(c, start, end, t_msg, chips):
    d = c.uid("wa")
    ch = "".join(f'<span id="{d}c{i}">{esc(t)}</span>' for i, (t, _) in enumerate(chips))
    c.layers.append(f'<section id="{d}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="7">'
                    f'<div class="wa" id="{d}m"><div class="wa-h"><i>E</i>Enoxin · WhatsApp</div>'
                    f'<div class="wa-m" id="{d}t">Hai Enoxin, nak buka klinik</div><div class="wa-r">{ch}</div></div></section>')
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
    c = V07("v1012-rm88k-ad", A + END)
    c.setup(A, {"segments": [{"clip": "ad", "out_in": 0.0}], "duration": A})
    c.aroll(F + "aroll.mp4", [(0.0, A, 0.0)])
    quiet = [(0.0, 3.7), (38.65, 40.25)]
    c.camera07([(T("percaya"), 0.8), (T("tinggi"), 0.6), (T("lari"), 0.8), (T("duit"), 0.8)], quiet)

    # hook: price + CKAPS
    c.behind("RM88K", 0.0, 3.65, F + "cut_hook.webm", kicker="Renovate 1 klinik", outline=True)
    c.headline("Siap dengan", 'SUBMISSION <span class="g">CKAPS</span>', T("siap") - 0.05, T("doktor", 5) - T("siap") - 0.05, icon="check", top=1440)
    c.headline(None, 'DOKTOR <span class="g">PERCAYA TAK?</span>', T("doktor", 5), T("ramai") - T("doktor", 5) - 0.05, top=1440)
    c.stamp2("Ramai tak<br>percaya!", T("ramai"), T("sebab") - T("ramai"), top=1450)
    c.headline("Quotation sebelum ni", 'JAUH LEBIH <span class="r">TINGGI</span>', T("sebab"), SCENES[0] - T("sebab") - 0.05, icon="star", top=1440)

    # the secret: spend where it shows
    c.trans(SCENES[0], "wipe", "Rahsianya", "Bukan potong<br>kualiti")
    c.rcard("Bajet fokus pada", [("Apa pesakit nampak", None, T("pesakit"), False),
                                 ("Apa CKAPS check", "CKAPS", T("ckaps", 14), True)], T("bajet"), T("dinding") - 0.05, icon="check")
    # real Enoxin clinics on the four finishes
    shots = [("dinding", "Dinding", "br_klinik1.mp4", 20.0), ("siling", "Siling", "br_klinik1.mp4", 3.4),
             ("lantai", "Lantai", "br_klinik1.mp4", 13.4), ("lampu", "Lampu", "br_klinik2.mp4", 1.8)]
    for i, (tok, word, src, ms) in enumerate(shots):
        t0 = T(tok, 15) - 0.06
        t1 = T(shots[i + 1][0], 15) - 0.06 if i + 1 < len(shots) else T("perabot") - 0.05
        c.broll(F9 + src, t0, t1 - t0, media_start=ms, zoom=(1.0, 1.08), track=1)
        slam(c, word, t0, t1 - t0)
    c.broll07(F9 + "br_klinik2.mp4", T("perabot") - 0.05, SCENES[1] - T("perabot") + 0.05, 5.4)
    c.glass("Perabot", ["Standard, beli siap", "Bukan custom"], T("perabot"), SCENES[1] - T("perabot") - 0.05, top=300,
            at=[T("standard"), T("bukan", 18.5)], icons=[("✓", ""), ("✕", "w")])

    # where budgets really run away
    c.trans(SCENES[1], "glitch")
    c.headline("Bajet lari selalunya", 'BUKAN <span class="r">RENOVATION</span>', T("yang", 19), T("tapi") - T("yang", 19) - 0.05, icon="star", top=1440)
    for t in (T("lari"), T("inspection")):
        c.js.append(f'tl.to("#acam", {{ keyframes: [{{ x: -22, rotation: -0.8 }}, {{ x: 18, rotation: 0.6 }}, {{ x: -10, rotation: -0.3 }}, {{ x: 0, rotation: 0 }}], duration: 0.36, ease: "none" }}, {t:.3f});')
        c.sfx("impact-bass-2", t, 0.3, dur=0.7)
    c.glass("Punca sebenar", ["Layout ubah lepas inspection", "Kos submission tak masuk quotation"], T("tapi"),
            SCENES[2] - T("tapi") - 0.05, top=1440, at=[T("layout"), T("kos")], icons=[("✕", "w")] * 2)

    # Enoxin offer
    c.trans(SCENES[2], "wipe", "Kat Enoxin", "Klinik<br>A sampai Z")
    c.rcard("Kat Enoxin", [("Layout ikut CKAPS", "Dari awal", 27.6, False),
                           ("Submission kami urus", "Ikut skop", T("submission", 28.5), False),
                           ("All in A sampai Z", "No hidden charge", T("all"), False),
                           ("Tak lepas compliance", "Duit dipulangkan", T("tak", 31.9), True)],
            27.55, T("doktor", 33.9) - 0.05, icon="check", top=1430)

    # qualify + CTA
    c.glass("Doktor dah ada?", ["Shoplot, nak cepat buka", "Bajet", "Tengah compare harga", "Tak sempat survey"],
            T("doktor", 33.9), 38.6 - T("doktor", 33.9), top=1430,
            at=[T("shoplot"), T("bajet", 35.5), T("compare"), T("sempat")], icons=[("✓", "")] * 4)
    c.behind("WHATSAPP", 38.65, 1.6, F + "cut_wa.webm", kicker="Terus")
    wa_card(c, 40.25, A - 0.1, 40.3, [("Lokasi", T("lokasi")), ("Saiz shoplot", T("saiz"))])
    c.headline("Saya tunjuk", 'APA <span class="g">RM88K</span> BOLEH DAPAT', T("saya", 41), A - T("saya", 41) - 0.05, icon="star", top=1440)

    c.image(F + "last.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Hantar lokasi & saiz shoplot", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, HOT, hide=[(A, A + END)])
    c.write("/home/user/Hyperframes/compositions/v1012-rm88k-ad.html", "10/12: Enoxin RM88K clinic ad (avatar)")


if __name__ == "__main__":
    build()
