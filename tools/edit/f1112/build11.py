"""11/12: Enoxin end-year clinic package ad, AI avatar 3 (uploaded Ai_avatar_3_ads.mov), usual BangFasz style.
usage: python3 -I build11.py   (needs f1112/words.json, assets/footage/f1112/aroll.mp4 + cut_*.webm)"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1012")
import build10 as b10                     # words/at, wa_card, shared CSS
import build10b as b10b                   # price count-up, shake
from build10 import V07, LOGO, gen, esc

W = "/home/user/Hyperframes/f1112"
F = "../assets/footage/f1112/"
A = 42.05
END = 3.6
SCENES = [9.02, 18.02, 26.062]

b10.W = W
b10.FIX = {10.58: "CKAPS.", 20.58: "CKAPS", 30.53: "CKAPS", 26.95: "skop,", 39.62: "Enoxin.", 36.67: "masa",
           21.97: "charge"}
HOT = {"klinik", "tahun", "depan", "rm88000", "z", "termasuk", "murah", "ckaps", "tak", "masuk", "me", "lain",
       "bajet", "lari", "jauh", "skop", "hidden", "charge", "money", "back", "guarantee", "lot", "terhad", "whatsapp",
       "enoxin", "lokasi", "saiz", "shoplot", "end", "year"}

ITEMS = [("site", "Site assessment"), ("layout", "Layout ikut CKAPS"), ("submission", "Submission"),
         ("partition", "Partition"), ("siling", "Siling"), ("lantai", "Lantai"), ("lampu", "Lampu & aircon"),
         ("signage", "Signage"), ("sampai", "Sampai handover")]

F7 = "../assets/footage/f0712/"
F9 = "../assets/footage/f0912/"
# real Enoxin site / handover footage (Drive) for each included item
SITE = [(F7 + "broll_7490.mp4", 0.3),     # site assessment: existing premises
        (F7 + "broll_7349.mp4", 0.5),     # layout: marking out on the floor
        (F9 + "br_9202.mp4", 3.0),        # submission: compliant partitions, fire extinguisher
        (F9 + "br_9205.mp4", 0.3),        # partition boards going up
        (F9 + "br_9209.mp4", 5.8),        # ceiling framing
        (F9 + "br_klinik1.mp4", 13.4),    # finished floor
        (F9 + "br_klinik1.mp4", 3.4),     # cove light + aircon
        (F9 + "br_klinik2.mp4", 1.8),     # reception signage
        (F9 + "br_klinik1.mp4", 20.0)]    # handover: finished waiting area

gen.CSS += r"""
.it { position: absolute; left: 0; right: 0; top: 1400px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
.it-k { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 32px; letter-spacing: 0.1em; color: #15171a; background: #f5c22e; border-radius: 999px; padding: 6px 20px 6px 8px; }
.it-k i { width: 38px; height: 38px; border-radius: 50%; background: #15171a; color: #f5c22e; display: flex; align-items: center; justify-content: center; font-style: normal; font-size: 24px; }
.it-w { font-weight: 800; line-height: 1; text-transform: uppercase; color: #fff; text-align: center; text-shadow: 0 8px 0 rgba(0,0,0,0.35), 0 0 40px rgba(0,0,0,0.55); }
"""


def item(c, n, total, label, t, dur):
    s = c.uid("it")
    fs = min(140, int(1800 / max(len(label), 1)))
    c.layers.append(f'<section id="{s}" class="clip" data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="it"><div class="it-k" id="{s}k"><i>✓</i>{n:02d} / {total:02d}</div>'
                    f'<div class="it-w" id="{s}w" style="font-size:{fs}px">{esc(label)}</div></div></section>')
    c.js.append(f'tl.fromTo("#{s}w", {{ scale: 1.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(2)" }}, {t:.3f});')
    c.js.append(f'tl.fromTo("#{s}k", {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, {t:.3f});')
    c.sfx("pop", t, 0.35)


def build():
    ws = b10.words()
    T = lambda tok, after=0.0: b10.at(ws, tok, after)
    c = V07("v1112-endyear-ad", A + END)
    c.setup(A, {"segments": [{"clip": "ad", "out_in": 0.0}], "duration": A})
    c.aroll(F + "aroll.mp4", [(0.0, A, 0.0)])
    quiet = [(0.0, 1.7), (39.3, 41.0)]
    c.camera07([(T("termasuk"), 0.6), (T("murah"), 0.7), (T("guarantee"), 0.8), (T("terhad"), 0.8)], quiet)

    # hook: next year's clinic, end-year price
    c.behind("2027", 0.0, 1.6, F + "cut_hook.webm", kicker="Nak buka klinik", outline=True)
    b10b.price(c, "Harga end year · serendah", T("harga") - 0.05, T("rm88000") - 0.05, T("all") - 0.05)
    c.headline("All in", 'A SAMPAI <span class="g">Z</span>', T("all"), T("saya") - T("all") - 0.05, icon="check", top=1440)
    c.headline("Saya senaraikan", 'APA YANG <span class="g">TERMASUK?</span>', T("saya"), T("site") - T("saya") - 0.05, icon="star", top=1440)

    # what's included: one card per item, on the word
    c.trans(SCENES[0], "zoom")
    starts = [T(tok, 8.5) - 0.05 for tok, _ in ITEMS]
    for i, (tok, label) in enumerate(ITEMS):
        end = starts[i + 1] if i + 1 < len(ITEMS) else T("banyak") - 0.05
        item(c, i + 1, len(ITEMS), label, starts[i], end - starts[i])
        src, ms = SITE[i]
        c.broll(src, starts[i], end - starts[i], media_start=ms, zoom=(1.0, 1.08), track=1)

    # the cheap-quote trap
    c.headline("Banyak quotation", 'NAMPAK <span class="g">MURAH</span>', T("banyak"), T("tapi") - T("banyak") - 0.05, icon="star", top=1440)
    c.trans(SCENES[1], "glitch")
    c.glass("Tapi", ["Submission CKAPS tak masuk", "M&E charge lain"], T("tapi"), T("bila") - T("tapi") - 0.05, top=1430,
            at=[T("submission", 19), T("me")], icons=[("✕", "w")] * 2)
    c.broll07(F9 + "br_9207.mp4", T("bila") - 0.05, SCENES[2] - T("bila") - 0.4, 0.8)  # rework on site
    c.stamp2("Bajet lari<br>jauh!", T("bila"), SCENES[2] - 0.45 - T("bila"), top=1450)
    b10b.shake(c, T("lari"))

    # Enoxin pricing
    c.trans(SCENES[2], "wipe", "Harga Enoxin", "Ikut<br>skop")
    c.rcard("Harga kami", [("Ikut skop projek", None, SCENES[2] + 0.7, False),
                           ("No hidden charge", None, T("no"), False),
                           ("Money back guarantee", "CKAPS compliance", T("money"), True)],
            SCENES[2] + 0.65, T("dah", 31) - 0.05, icon="check", top=1430)

    # qualify + urgency + CTA
    c.glass("Dah ada?", ["Lot, nak cepat buka", "Bajet", "Tengah banding harga"], T("dah", 31), T("sekarang") - T("dah", 31) - 0.05,
            top=1430, at=[T("lot"), T("bajet", 33), T("banding")], icons=[("✓", "")] * 3)
    c.headline("Sekarang masa yang sesuai", 'SLOT END YEAR <span class="r">TERHAD</span>', T("sekarang"), 39.3 - T("sekarang"), icon="clock", top=1440)
    c.behind("WHATSAPP", 39.35, 1.6, F + "cut_wa.webm", kicker="Terus")
    b10.wa_card(c, 40.1, A - 0.05, 40.15, [("Lokasi", T("lokasi")), ("Saiz shoplot", T("saiz"))])

    c.image(F + "last.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Hantar lokasi & saiz shoplot", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, HOT, hide=[(T("site") - 0.1, T("banyak") - 0.05), (A, A + END)])
    c.write("/home/user/Hyperframes/compositions/v1112-endyear-ad.html", "11/12: Enoxin end-year clinic package ad (avatar 3)")


if __name__ == "__main__":
    build()
