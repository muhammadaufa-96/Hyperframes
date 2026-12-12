"""12/12: two Enoxin AI-avatar ads (uploaded Ai_c5_.mov + result-....mov), usual BangFasz style.
  c5: "3 questions before you sign a renovation quotation"
  g : "tak lepas CKAPS, we give your money back"
usage: python3 -I build12.py c5|g   (needs f1212/words_<w>.json, assets/footage/f1212/aroll_<w>.mp4, cut_*.webm, last_<w>.jpg)"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1012")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112")
import build10 as b10                     # words/at, shared CSS
import build10b as b10b                   # price count-up, shake
from build10 import V07, LOGO, gen, esc

W = "/home/user/Hyperframes/f1212"
F = "../assets/footage/f1212/"
END = 3.6

gen.CSS += r"""
.qc { position: absolute; left: 0; right: 0; top: 1440px; display: flex; flex-direction: column; align-items: center; gap: 10px; }
.qc-k { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 32px; letter-spacing: 0.1em; color: #15171a; background: #f5c22e; border-radius: 999px; padding: 6px 20px 6px 8px; }
.qc-k i { width: 38px; height: 38px; border-radius: 50%; background: #15171a; color: #f5c22e; display: flex; align-items: center; justify-content: center; font-style: normal; font-size: 26px; font-weight: 800; }
.qc-w { font-weight: 800; line-height: 1; text-transform: uppercase; color: #fff; text-align: center; text-shadow: 0 8px 0 rgba(0,0,0,0.35), 0 0 40px rgba(0,0,0,0.55); }
.qc-s { font-weight: 800; font-size: 36px; color: #15171a; background: #fff; border-radius: 12px; padding: 6px 18px; }
"""


def qcard(c, n, total, label, t, dur, sub=None, mark="?"):
    """numbered question: chip '? 01 / 03', big white question, optional white sub chip."""
    s = c.uid("qc")
    fs = min(120, int(1700 / max(len(label), 1)))
    sb = f'<div class="qc-s" id="{s}s">{esc(sub)}</div>' if sub else ""
    c.layers.append(f'<section id="{s}" class="clip" data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="qc"><div class="qc-k" id="{s}k"><i>{mark}</i>{n:02d} / {total:02d}</div>'
                    f'<div class="qc-w" id="{s}w" style="font-size:{fs}px">{esc(label)}</div>{sb}</div></section>')
    J = c.js.append
    J(f'tl.fromTo("#{s}k", {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2 }}, {t:.3f});')
    J(f'tl.fromTo("#{s}w", {{ scale: 1.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "back.out(2)" }}, {t + 0.05:.3f});')
    if sub:
        J(f'tl.fromTo("#{s}s", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }}, {t + 0.5:.3f});')
    J(f'tl.to("#{s} .qc > *", {{ opacity: 0, y: -20, duration: 0.2, stagger: 0.03 }}, {t + dur - 0.22:.3f});')
    c.sfx("whoosh-short", t - 0.03, 0.3)
    c.sfx("pop", t + 0.05, 0.35)


def wa_card(c, start, end, t_msg, msg, chips):
    d = c.uid("wa")
    ch = "".join(f'<span id="{d}c{i}">{esc(t)}</span>' for i, (t, _) in enumerate(chips))
    c.layers.append(f'<section id="{d}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="7">'
                    f'<div class="wa" id="{d}m"><div class="wa-h"><i>E</i>Enoxin · WhatsApp</div>'
                    f'<div class="wa-m" id="{d}t">{esc(msg)}</div><div class="wa-r">{ch}</div></div></section>')
    J = c.js.append
    J(f'tl.fromTo("#{d}m", {{ y: 80, opacity: 0, scale: 0.9 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, {start:.3f});')
    J(f'tl.fromTo("#{d}t", {{ scale: 0, transformOrigin: "100% 100%" }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.5)" }}, {t_msg:.3f});')
    c.sfx("whoosh-short", start, 0.3); c.sfx("ping", t_msg, 0.3)
    for i, (t, tt) in enumerate(chips):
        J(f'tl.fromTo("#{d}c{i}", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {tt:.3f});')
        c.sfx("pop", tt, 0.3)
    J(f'tl.to("#{d}m", {{ opacity: 0, y: -30, duration: 0.25 }}, {end - 0.25:.3f});')


def start(w, cid, A, fix):
    b10.W = W
    b10.FIX = fix
    import json, shutil
    shutil.copy(f"{W}/words_{w}.json", f"{W}/words.json")
    ws = b10.words()
    c = V07(cid, A + END)
    c.setup(A, {"segments": [{"clip": "ad", "out_in": 0.0}], "duration": A})
    c.aroll(F + f"aroll_{w}.mp4", [(0.0, A, 0.0)])
    return c, ws, (lambda tok, after=0.0: b10.at(ws, tok, after))


def finish(c, w, A, ws, hot, hide, sub, title, cid):
    c.image(F + f"last_{w}.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', sub, "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, hot, hide=list(hide) + [(A, A + END)])
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", title)


# ---------------------------------------------------------------- c5: 3 questions before you sign
def build_c5():
    cid, A = "v1212a-3-soalan-quotation", 36.45
    fix = {1.68: "clinic?", 6.31: "CKAPS", 17.06: "Enoxin,", 26.88: "Kalau", 27.29: "dah ada", 28.28: "nak cepat,", 28.97: "or",
           33.18: "WhatsApp", 33.29: None, 33.44: "Enoxin,"}
    c, ws, T = start("c5", cid, A, fix)
    SC = [4.788, 17.028, 27.128]
    c.camera07([(T("three"), 0.6), (T("simple"), 0.6), (T("guarantee"), 0.8), (T("site"), 0.7)])

    # hook
    c.headline("Renovate klinik?", 'COMPARE <span class="g">QUOTATION</span>', 0.1, T("ask") - 0.15, icon="star", top=1440)
    c.headline("Sebelum sign", '3 SOALAN <span class="g">WAJIB TANYA</span>', T("ask"), SC[0] - T("ask") - 0.05, icon="star", top=1440)

    # the three questions
    q = [T("1"), T("2"), T("3"), T("at")]
    qcard(c, 1, 3, "Submission CKAPS?", q[0] - 0.05, q[1] - q[0] - 0.05, sub="Termasuk atau extra?")
    qcard(c, 2, 3, "Layout kena ubah?", q[1] - 0.05, q[2] - q[1] - 0.05, sub="Siapa yang bayar?")
    qcard(c, 3, 3, "Hidden charge?", q[2] - 0.05, q[3] - q[2] - 0.15, sub="M&E · aircond · signage")
    b10b.shake(c, T("pays"))
    b10b.shake(c, T("hidden"))

    # Enoxin's answer
    c.trans(SC[1], "wipe", "Jawapan", "Enoxin")
    c.rcard("Jawapan kami", [("Submission included", None, T("submission", 19) - 0.05, False),
                             ("Money back guarantee", "Ikut skop & terma", T("money-back") - 0.05, True),
                             ("All in · no hidden charge", None, T("all") - 0.05, False)],
            T("simple"), T("from") - 0.1, icon="check", top=1430)
    b10b.price(c, "All in package · dari", T("from") - 0.05, T("88000") - 0.05, SC[2] - 0.1)

    # qualify + CTA
    c.trans(SC[2], "zoom")
    c.glass("Dah ada shoplot?", ["Nak cepat buka", "Tak sempat survey sendiri"], T("kalau"), T("we") - T("kalau") - 0.05,
            top=1430, at=[T("nakcepat"), T("no", 28)], icons=[("✓", "")] * 2)
    c.headline("Tak perlu datang", 'KAMI DATANG <span class="g">TENGOK SITE</span>', T("we"), T("whatsapp") - T("we") - 0.05, icon="check", top=1440)
    wa_card(c, T("whatsapp") - 0.05, A - 0.05, T("whatsapp") + 0.25, "Hai Enoxin, nak minta quotation",
            [("Compare harga", T("compare") - 0.3)])

    hot = {"quotations", "clinic", "three", "sign", "ckaps", "submission", "extra", "layout", "inspection", "pays", "hidden",
           "charges", "me", "aircond", "signage", "enoxin", "simple", "included", "money-back", "guarantee", "compliance",
           "all", "charge", "88000", "shoplot", "survey", "site", "whatsapp", "quotation", "compare"}
    finish(c, "c5", A, ws, hot, [], "Minta quotation untuk compare", "12/12: Enoxin ad, 3 soalan sebelum sign quotation", cid)


# ---------------------------------------------------------------- g: money back guarantee
def build_g():
    cid, A = "v1212b-money-back-ckaps", 45.95
    fix = {0.78: "tak lepas", 1.24: "CKAPS", 3.35: "Saya", 10.34: "ubah", 21.8: "CKAPS", 25.5: "klinik", 31.37: "nak",
           34.04: "Dah", 34.2: "ada", 40.34: "WhatsApp", 40.46: "Enoxin."}
    c, ws, T = start("g", cid, A, fix)
    SC = [4.667, 20.6, 26.933, 33.967, 40.067]
    c.camera07([(T("serious"), 0.6), (T("renovation"), 0.7), (T("submission"), 0.6), (T("message"), 0.6)],
               [(40.0, 41.1)])

    # hook: fail CKAPS -> money back
    c.headline("Klinik tak lepas", 'CKAPS <span class="r">COMPLIANCE?</span>', 0.1, 2.15, icon="star", top=1440)
    c.headline("Kami pulangkan duit", 'MONEY <span class="g">BACK</span>', 2.25, T("why") - 2.3, icon="check", top=1440)
    c.headline("Kenapa yakin sangat?", 'YANG PALING <span class="g">MAHAL</span>', T("why") + 0.05, T("not") - T("why") - 0.1, icon="star", top=1440)
    c.stamp2("Bukan<br>renovation", T("not") - 0.05, T("it's") - T("not") - 0.1, top=1450)

    # the real cost: rework after inspection
    c.stamp2("Ubah balik<br>lepas inspection!", T("it's"), T("door") - T("it's") - 0.1, top=1450, cls="y")
    b10b.shake(c, T("balik"))
    c.glass("Lepas inspection", ["Pintu tak cukup lebar", "Bilik consult terlalu kecil", "Salah jenis sink", "Hack, redo, tunggu lagi"],
            T("door") - 0.05, T("we", 20) - T("door") - 0.1, top=1430,
            at=[T("door") - 0.05, T("consultation") - 0.05, T("wrong") - 0.05, T("somewhere") - 0.05], icons=[("✕", "w")] * 4)
    b10b.shake(c, T("hack"))

    # Enoxin's way
    c.trans(SC[1], "wipe", "Cara Enoxin", "Ikut<br>CKAPS")
    c.rcard("Cara kami", [("Layout ikut garis panduan CKAPS", None, T("draw") - 0.05, False),
                          ("Kami urus submission", None, T("then") - 0.05, False),
                          ("Sampai ready untuk inspection", None, T("sampai") - 0.05, True)],
            SC[1] + 0.6, SC[2] - 0.1, icon="check", top=1430)

    # pricing
    c.trans(SC[2], "zoom")
    b10b.price(c, "Klinik baru · A to Z · dari", T("new") - 0.05, T("88000") - 0.05, T("existing") - 0.1)
    b10b.price(c, "Klinik sedia ada · makeover · dari", T("existing") - 0.05, T("35000") - 0.05, SC[3] - 0.1, value=35000)

    # qualify + CTA
    c.trans(SC[3], "whip")
    c.glass("Situasi korang?", ["Dah ada shop lot, nak cepat", "Masih banding harga", "Tak sempat survey"], T("dah"),
            T("start") - T("dah") - 0.05, top=1430, at=[T("dah"), T("still"), T("no", 37)], icons=[("✓", "")] * 3)
    c.headline("Mula dengan", '1 <span class="g">MESEJ</span>', T("start"), SC[4] - T("start") + 0.03, icon="chat", top=1440)
    c.behind("WHATSAPP", 40.1, 0.95, F + "cut_g_wa.webm", kicker="Terus")
    wa_card(c, 41.0, A - 0.05, 41.2, "Hai Enoxin, nak tanya pasal klinik", [("Site visit", T("site", 44) - 0.1)])
    c.headline("*Money back guarantee", 'TERTAKLUK <span class="g">SKOP &amp; TERMA</span>', T("this"), T("we", 43) - T("this") - 0.05,
               icon="check", top=1440)
    c.headline("Kami terangkan semua", 'MASA <span class="g">SITE VISIT</span>', T("we", 43), A - T("we", 43) - 0.05, icon="check", top=1440)

    hot = {"ckaps", "compliance", "money", "back", "serious", "confident", "expensive", "renovation", "ubah", "balik",
           "inspection", "door", "wide", "small", "sink", "hack", "redo", "layout", "guidelines", "submission", "ready",
           "z", "88000", "35000", "makeover", "shop", "lot", "fast", "comparing", "survey", "message", "whatsapp",
           "enoxin", "guarantee", "scope", "terms", "site", "visit"}
    finish(c, "g", A, ws, hot, [(40.1, 41.05)], "Mula dengan satu mesej",
           "12/12: Enoxin ad, money back kalau tak lepas CKAPS", cid)


# ---------------------------------------------------------------- x: tenancy signed, clinic not open (express 30 days)
def build_x():
    cid, A = "v1212c-express-30-hari", 43.75
    fix = {0.17: "Tenancy", 0.61: "dah", 6.26: "pula,", 7.31: "tak", 13.73: "CKAPS", 16.54: "Enoxin", 28.52: "Z, with",
           28.86: "CKAPS", 32.58: "Dah", 33.65: "Dah", 38.75: "WhatsApp", 38.81: None, 38.96: "Enoxin"}
    c, ws, T = start("x", cid, A, fix)
    SC = [16.321, 21.621, 27.355, 32.655, 38.255]
    c.camera07([(T("three"), 0.6), (T("same"), 0.7), (T("express"), 0.7), (T("location"), 0.6)])

    # hook: rent running, clinic still closed
    c.headline("Tenancy dah sign", 'RENT DAH <span class="r">JALAN</span>', 0.1, T("but") - 0.15, icon="clock", top=1440)
    c.stamp2("Klinik belum<br>boleh buka!", T("but"), T("every") - T("but") - 0.1, top=1450)
    b10b.shake(c, T("can't"))
    c.glass("Setiap bulan delay", ["Rent jalan terus", "Pesakit tak masuk"], T("every") - 0.05, T("usually") - T("every") - 0.1,
            top=1430, at=[T("rent", 5) - 0.05, T("patients") - 0.05], icons=[("✕", "w")] * 2)

    # why it's slow: three things
    c.headline("Biasanya lambat sebab", '3 <span class="g">PERKARA</span>', T("usually"), T("finding") - T("usually") - 0.05, icon="star", top=1440)
    q = [T("finding"), T("waiting"), T("and", 13), SC[0]]
    qcard(c, 1, 3, "Cari kontraktor", q[0] - 0.05, q[1] - q[0] - 0.05, mark="!")
    qcard(c, 2, 3, "Tunggu layout", q[1] - 0.05, q[2] - q[1] - 0.05, mark="!")
    qcard(c, 3, 3, "Submission CKAPS", q[2] - 0.05, q[3] - q[2] - 0.15, sub="Ulang-alik", mark="!")
    b10b.shake(c, T("forth"))

    # Enoxin: all three at once
    c.trans(SC[0], "wipe", "Cara Enoxin", "Semua<br>serentak")
    c.headline("Enoxin urus", 'SEMUA 3 <span class="g">SERENTAK</span>', T("enoxin") + 0.1, T("layout", 18) - T("enoxin") - 0.2, icon="check", top=1440)
    c.glass("Dirancang bersama", ["Layout", "Submission CKAPS", "Renovation"], T("layout", 18) - 0.05, T("if") - T("layout", 18) - 0.05,
            top=1430, at=[T("layout", 18) - 0.05, T("submission", 18.9) - 0.05, T("renovation") - 0.05], icons=[("✓", "")] * 3)

    # express option
    c.trans(SC[1], "zoom")
    c.headline("Kejar masa?", 'EXPRESS <span class="g">OPTION</span>', T("if") + 0.1, T("siap") - T("if") - 0.15, icon="clock", top=1440)
    c.headline("Express · ada extra charge", 'SIAP <span class="g">30 HARI</span>', T("siap") - 0.05, SC[2] - T("siap") - 0.05, icon="bolt", top=1440)

    # package price
    c.trans(SC[2], "whip")
    c.headline("All in package · A to Z", 'DENGAN <span class="g">SUBMISSION</span>', T("all-in"), T("starting") - T("all-in") - 0.1, icon="check", top=1440)
    b10b.price(c, "Bermula dari", T("starting") - 0.05, T("88000") - 0.05, SC[3] - 0.1)

    # qualify + CTA
    c.trans(SC[3], "zoom")
    c.glass("Situasi korang?", ["Dah ada lot", "Dah ada bajet", "Tak sempat survey"], T("dah", 32) - 0.05, T("just") - T("dah", 32) - 0.05,
            top=1430, at=[T("dah", 32) - 0.05, T("dah", 33.5) - 0.05, T("no", 34) - 0.05], icons=[("✓", "")] * 3)
    c.headline("Senang je", 'HANTAR <span class="g">LOKASI</span>', T("just"), SC[4] - T("just") - 0.05, icon="check", top=1440)
    wa_card(c, SC[4] + 0.05, A - 0.05, T("whatsapp"), "Hai Enoxin, ini lokasi kedai saya", [("Plan", T("plan") - 0.1), ("Harga", T("price") - 0.1)])
    c.headline("Kami datang ke site", 'PLAN + <span class="g">HARGA</span>', T("we", 39) + 0.05, A - T("we", 39) - 0.1, icon="check", top=1440)

    hot = {"tenancy", "rent", "running", "clinic", "open", "delay", "patients", "masuk", "three", "contractor", "layout", "ckaps",
           "submission", "enoxin", "same", "time", "renovation", "together", "express", "siap", "30", "days", "extra", "charge",
           "all-in", "z", "88000", "lot", "budget", "survey", "location", "whatsapp", "site", "plan", "price"}
    finish(c, "x", A, ws, hot, [], "Hantar lokasi kedai", "12/12: Enoxin ad, tenancy dah sign tapi klinik belum buka", cid)


if __name__ == "__main__":
    {"c5": build_c5, "g": build_g, "x": build_x}[sys.argv[1]]()
