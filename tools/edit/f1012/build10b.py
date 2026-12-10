"""10/12 (b): Enoxin CKAPS-inspection ad, AI avatar 2 (uploaded Ai_avatar_2.mov), usual BangFasz style.
usage: python3 -I build10b.py   (needs f1012b/words.json, assets/footage/f1012b/aroll.mp4 + cut_*.webm,
                                  b-roll from assets/footage/f0912/)"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1012")
import build10 as b10                     # shared helpers + CSS (slam, wa_card, words/at)
from build10 import V07, LOGO, gen, esc

W = "/home/user/Hyperframes/f1012b"
F = "../assets/footage/f1012b/"
F9 = "../assets/footage/f0912/"
A = 39.9
END = 3.6
SCENES = [4.979, 8.646, 15.855, 22.855]

b10.W = W
b10.FIX = {1.5: "CKAPS", 18.84: "CKAPS", 28.67: "CKAPS.", 15.43: "Kat", 16.0: "Enoxin,", 22.98: "Pakej",
           34.34: "Tengah", 36.83: "Enoxin"}
HOT = {"ckaps", "inspection", "sekejap", "check", "pertama", "pecah", "dinding", "pintu", "semula", "sewa", "tak",
       "enoxin", "layout", "checklist", "renovate", "submission", "z", "rm88000", "duit", "shoplot", "lot",
       "whatsapp", "lokasi", "tengok", "pakej"}

gen.CSS += r"""
.pr { position: absolute; left: 0; right: 0; top: 1430px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.pr-k { font-weight: 800; font-size: 32px; letter-spacing: 0.12em; text-transform: uppercase; color: #fff; background: rgba(12,13,16,0.78); border-radius: 10px; padding: 6px 16px; }
.pr-n { font-weight: 800; font-size: 150px; line-height: 1; color: #f5c22e; text-shadow: 0 8px 0 rgba(0,0,0,0.35), 0 0 40px rgba(0,0,0,0.5); }
.pr-n small { font-size: 0.5em; color: #fff; margin-right: 10px; }
"""


def price(c, kicker, start, t_num, end, value=88000):
    p = c.uid("pr")
    c.layers.append(f'<section id="{p}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="7">'
                    f'<div class="pr"><div class="pr-k" id="{p}k">{esc(kicker)}</div>'
                    f'<div class="pr-n" id="{p}n"><small>RM</small><span id="{p}v">0</span></div></div></section>')
    J = c.js.append
    J(f'const {p}o = {{ v: 0 }}; const {p}e = document.getElementById("{p}v");')
    J(f'tl.fromTo("#{p}k", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {start:.3f});')
    J(f'tl.fromTo("#{p}n", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {start + 0.1:.3f});')
    J(f'tl.fromTo({p}o, {{ v: 0 }}, {{ v: {value}, duration: 0.9, ease: "power2.out", onUpdate: () => {{ {p}e.textContent = Math.round({p}o.v).toLocaleString("en-US"); }} }}, {t_num:.3f});')
    J(f'tl.to("#{p} .pr", {{ opacity: 0, y: -20, duration: 0.2 }}, {end - 0.2:.3f});')
    c.sfx("riser", t_num - 0.1, 0.25, dur=0.9)
    c.sfx("impact-bass-2", t_num + 0.9, 0.45)


def shake(c, t):
    c.js.append(f'tl.to("#acam", {{ keyframes: [{{ x: -22, rotation: -0.8 }}, {{ x: 18, rotation: 0.6 }}, {{ x: -10, rotation: -0.3 }}, {{ x: 0, rotation: 0 }}], duration: 0.36, ease: "none" }}, {t:.3f});')
    c.sfx("impact-bass-2", t, 0.3, dur=0.7)


def build():
    ws = b10.words()
    T = lambda tok, after=0.0: b10.at(ws, tok, after)
    c = V07("v1012b-ckaps-ad", A + END)
    c.setup(A, {"segments": [{"clip": "ad", "out_in": 0.0}], "duration": A})
    c.aroll(F + "aroll.mp4", [(0.0, A, 0.0)])
    quiet = [(0.0, 3.3), (36.7, 38.4)]
    c.camera07([(T("sekejap"), 0.5), (T("pertama"), 0.6), (T("checklist"), 0.9), (T("duit"), 0.8)], quiet)

    # hook: why the CKAPS officer was done so fast
    c.behind("CKAPS", 0.0, 3.2, F + "cut_hook.webm", kicker="Inspection pegawai", outline=True)
    c.headline("Datang inspection", 'SEKEJAP <span class="g">JE?</span>', T("klinik") - 0.1, SCENES[0] - T("klinik") + 0.05, icon="clock", top=1440)

    c.trans(SCENES[0], "whip")
    c.glass("Semua yang pegawai check", ["Dah sedia dari hari pertama"], T("sebab"), SCENES[1] - T("sebab") - 0.05, top=1430,
            at=[T("kami")], icons=[("✓", "")])

    # the pain
    c.trans(SCENES[1], "glitch")
    c.glass("Ramai owner klinik kena", ["Pecah dinding", "Ubah pintu", "Tunggu inspection semula", "Sewa jalan"],
            T("ramai"), T("klinik", 14) - T("ramai") - 0.05, top=1430,
            at=[T("pecah"), T("ubah"), T("tunggu"), T("sewa")], icons=[("✕", "w")] * 4)
    shake(c, T("pecah"))
    shake(c, T("sewa"))
    c.stamp2("Klinik<br>tak buka!", T("klinik", 14), SCENES[2] - 0.45 - T("klinik", 14), top=1450)

    # Enoxin way
    c.trans(SCENES[2], "wipe", "Kat Enoxin", "CKAPS<br>dulu")
    c.journey(["Checklist", "Layout", "Renovate", "Submission"],
              [T("layout", 16) + 0.15, T("lukis"), T("renovate"), T("submission", 21)], SCENES[3] - 0.05, top=1440)
    c.broll07(F9 + "br_9204.mp4", T("baru", 19) - 0.05, T("submission", 21) - T("baru", 19) - 0.05, 0.5)

    # the package
    c.trans(SCENES[3], "zoom")
    c.broll07(F9 + "br_klinik1.mp4", T("pakej") - 0.05, T("bermula") - T("pakej") - 0.05, 0.3)
    c.headline("Pakej klinik baru · all in", 'A SAMPAI <span class="g">Z</span>', T("pakej"), T("bermula") - T("pakej") - 0.05, icon="box3", top=1440)
    price(c, "Bermula", T("bermula"), T("rm88000") - 0.05, T("siap") - 0.05)
    c.rcard("Termasuk", [("Submission CKAPS", "Siap", T("siap"), False),
                         ("Tak lepas compliance", "Duit dipulangkan", T("tak", 29), True)],
            T("siap") - 0.05, T("dah", 31) - 0.05, icon="check", top=1430)

    # qualify + CTA
    c.glass("Dah ada?", ["Shoplot, nak cepat buka", "Shortlist lot", "Tengah compare harga", "Tak sempat survey"],
            T("dah", 31), 36.7 - T("dah", 31), top=1430,
            at=[T("shoplot"), T("shortlist"), T("compare"), T("sempat")], icons=[("✓", "")] * 4)
    c.behind("WHATSAPP", 36.75, 1.6, F + "cut_wa.webm", kicker="Sekarang")
    b10.wa_card(c, 37.6, A - 0.1, 37.65, [("Lokasi shoplot", T("lokasi"))])
    c.headline(None, 'KAMI <span class="g">DATANG TENGOK</span>', T("kami", 38.5), A - T("kami", 38.5) - 0.05, top=1440)

    c.image(F + "last.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Hantar lokasi shoplot, kami datang tengok", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, HOT, hide=[(A, A + END)])
    c.write("/home/user/Hyperframes/compositions/v1012b-ckaps-ad.html", "10/12 (b): Enoxin CKAPS inspection ad (avatar 2)")


if __name__ == "__main__":
    build()
