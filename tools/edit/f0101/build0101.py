"""1/1/2027: three BangFasz videos from the Seri Iskandar clinic (GP) makeover.
c v0101-klinik-reject (IMG_8579) · k v0101-kabinet-klinik (IMG_8580) · t v0101-tahun-baru (IMG_8568)
usage: python3 build0101.py [c k t]   (needs f0101/edit/segs_*.json, f0101/winA/*/words.json, assets/footage/f0101/*)"""
import importlib.util, sys
sys.path[:0] = ["/home/user/Hyperframes/tools/edit/f1112d", "/home/user/Hyperframes/tools/edit/f2312"]
import kit1112 as k
from kit1112 import at, norm
import broll_anim as b23
sp = importlib.util.spec_from_file_location("br0101", "/home/user/Hyperframes/tools/edit/f0101/broll_anim.py")
br = importlib.util.module_from_spec(sp); sp.loader.exec_module(br)
b23.F = br.F
embed = b23.embed

k.gen.CSS += b23.gen.CSS[len(k.gen.CSS):] if b23.gen is not k.gen else ""
k.ICON.update({"ruler": '<svg viewBox="0 0 24 24"><rect x="2" y="8" width="20" height="8" rx="1.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M6 8v3M10 8v4M14 8v3M18 8v4" stroke="currentColor" stroke-width="2"/></svg>',
               "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M12 7v5l3.5 2" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>',
               "wrench": '<svg viewBox="0 0 24 24"><path d="M21 6.5a5 5 0 0 1-6.7 4.7L7 18.5a2.1 2.1 0 0 1-3-3l7.3-7.3A5 5 0 0 1 16.5 2l-3 3 1 3 3 1z" fill="currentColor"/></svg>'})
k.W = "/home/user/Hyperframes/f0101"
k.F = F = "../assets/footage/f0101/"


def put(ws, a, b, text):
    """Replace the words that start in [a, b) by text (as BangFasz said it), spread by word length over the same time."""
    i = [n for n, x in enumerate(ws) if a - 0.005 <= x[1] < b - 0.005]
    if not i: raise KeyError((a, b, text))
    t0, t1 = ws[i[0]][1], ws[i[-1]][2]; r = [x.replace("_", " ") for x in text.split()]
    if not r: del ws[i[0]:i[-1] + 1]; return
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


LOW = {"Bentuk": "bentuk", "Sampai": "sampai", "Video": "video", "ok": "Okay,", "Ok,": "Okay,", "clinic": "klinik"}


def sent(ws):
    """Each sentence starts its own caption, with a capital."""
    for a, b in zip(ws, ws[1:]):
        b[0] = LOW.get(b[0], b[0])
        if b[0] in ("Ini", "Follow", "See", "Pintu", "Toilet", "So", "Make", "Kalau", "Itu", "Cuma", "cuma", "Okay,", "Sedangkan") and a[0][-1:] not in ".,?" and a[0] != "So": a[0] += "."
        if a[0][-1:] in ".?": b[0] = b[0][:1].upper() + b[0][1:]; a[2] = min(a[2], b[1] - 0.46)


def bro(c, name, t, d, ms):
    c.broll(F + f"broll_{name}.mp4", t, d, media_start=ms, zoom=(1.04, 1.12), track=1); c.sfx("whoosh-short", t - 0.05, 0.25)


def fix_c(ws):
    put(ws, 0, 2.6, 'Klinik dah siap, lawa, cantik.')
    put(ws, 2.7, 7.7, 'Tetap doktor tak boleh nak guna juga, sebab CKAPS masih reject lagi aplikasi.')
    put(ws, 7.8, 10.2, 'Tukang dah ikut dah pun')
    put(ws, 10.2, 11.4, 'CKAPS punya requirement.')
    put(ws, 11.4, 13.2, 'Contoh, pembukaan pintu nak 1,200')
    put(ws, 14.05, 14.7, '1,200.')
    put(ws, 17.0, 17.3, 'lagi?')
    put(ws, 19.0, 20.6, 'Perak ni,')
    put(ws, 20.6, 21.3, 'kita')
    put(ws, 21.3, 22.1, 'makeover balik')
    put(ws, 29.9, 33.7, 'Pintu pun pintu baru, kita buat pendawaian yang baru.')
    put(ws, 33.7, 34.5, 'Ada bilik')
    put(ws, 34.5, 35.5, 'ubat baru ni,')
    put(ws, 42.3, 43.3, 'Toilet pun')
    put(ws, 43.3, 45.6, 'kita refurbish balik, bagi lagi cantik.')
    put(ws, 45.7, 47.6, 'Tapi persoalannya macam tadi,')
    put(ws, 47.7, 49.6, 'kenapa tetap CKAPS reject juga?')
    put(ws, 50.85, 51.2, 'dah minta,')
    put(ws, 51.2, 52.8, 'tukang follow requirement CKAPS.')
    put(ws, 52.85, 55.2, 'Pembukaan toilet nak minimum 900.')
    put(ws, 55.2, 56.6, 'Tukang dah ukur dah pun, dapat 900.')
    put(ws, 56.6, 57.8, 'Tapi tetap kena reject.')
    put(ws, 57.85, 60.0, 'Rupa-rupanya, nak tahu tak sebab apa? Sebab')
    put(ws, 60.0, 61.3, 'tukang dia ukur,')
    put(ws, 61.4, 63.2, 'dia ukur 900 tu')
    put(ws, 63.3, 66.1, 'opening size sahaja, tak termasuk dengan dah siap')
    put(ws, 68.1, 70.1, 'Itu isu yang biasa berlaku.')
    put(ws, 70.1, 72.6, 'Dan yang jadi isu tambahan tu adalah')
    put(ws, 72.7, 76.5, 'bila mana salah ukur, nak betulkan balik, dah jadi satu kos.')
    put(ws, 76.6, 81.8, 'Doktor pula minta tukang betulkan, tapi tukang tak boleh nak betulkan.')
    put(ws, 81.9, 83.4, 'sebab dah deal macam tu.')
    put(ws, 83.5, 86.7, 'So bila tukang tak nak betulkan,')
    put(ws, 88.4, 90.9, 'Itu yang jadi isu, kata kena scam dan')
    put(ws, 91.6, 93.95, 'Kalau nak buat sendiri,')
    put(ws, 96.2, 98.7, 'pastikan deal elok-elok')
    put(ws, 99.9, 102.8, 'Make sure ukur tu bukan daripada opening size.')
    put(ws, 102.8, 106.5, 'Cakap dekat dia, nak bersih. Pembukaan bersih.')
    put(ws, 106.5, 109.0, 'Cuma ada setengah tukang, dia tak faham pembukaan bersih tu apa.')
    put(ws, 109.0, 110.95, 'So korang lah kena tunjuk, kena guide.')
    put(ws, 111.0, 113.44, 'So, itu sahaja perkongsian aku pada kali ni.')
    put(ws, 113.44, 114.46, 'Jangan lupa like and share video ni.')
    put(ws, 114.46, 116.45, 'Kalau rasa bermanfaat, jangan lupa tekan button follow juga.')
    put(ws, 118.2, 118.9, 'Assalamualaikum.')


def fix_k(ws):
    put(ws, 0, 3.3, 'Selalu dia akan jadi rosak, cacat, pecah-pecah.')
    put(ws, 3.3, 4.45, 'Benda tu yang kita tak nak.')
    put(ws, 9.8, 12.7, 'Kalau korang ingat sebelum ni, video aku ada share kat kilang kita buat.')
    put(ws, 12.7, 16.05, 'So ini aku tunjuk process installation kita yang di')
    put(ws, 16.1, 17.4, 'Seri Iskandar, Perak.')
    put(ws, 17.45, 20.4, 'Okay, so ini adalah kabinet yang pertama kita, utility sink.')
    put(ws, 20.4, 24.1, 'Utility sink ni kalau untuk klinik GP wajib, salah satu yang kena ada.')
    put(ws, 24.15, 26.5, 'Requirement CKAPS, dan mesti kena double sink.')
    put(ws, 26.5, 29.2, 'Ini kabinet kita, dah siap installation,')
    put(ws, 29.2, 31.95, 'dengan buat sikit lagi lah touch up.')
    put(ws, 32.1, 35.1, 'Jadi aku kena make sure that')
    put(ws, 39.1, 42.3, 'Dan kilang kita pun insyaAllah tengah dalam proses juga,')
    put(ws, 42.3, 44.1, 'penambahbaikan, kan.')
    put(ws, 44.1, 45.85, 'So far so good.')
    put(ws, 51.1, 54.0, 'Ini adalah kita custom juga.')
    put(ws, 54.2, 56.3, 'Dan klien memang request.')
    put(ws, 56.45, 59.9, 'Sebenarnya kaunter ni kita dah pernah buat dekat Terengganu.')
    put(ws, 60.1, 62.2, 'So klien kat Seri Iskandar ni, dia request nak')
    put(ws, 63.2, 63.7, 'colour yang sama,')
    put(ws, 70.7, 70.9, '1,200.')
    put(ws, 71.9, 73.9, 'Dan akan ada lampu dekat sini.')
    put(ws, 74.5, 76.6, 'Jadi aku pun nak check macam ni.')
    put(ws, 76.6, 79.3, 'Yang paling issue biasanya kat hujung-hujung ni.')
    put(ws, 79.3, 81.3, 'Jadi kita main dengan Formica.')
    put(ws, 86.1, 86.25, '')
    put(ws, 92.7, 94.5, 'cara-cara kita nak touch up.')
    put(ws, 94.5, 97.9, 'Katakan ada Formica pecah ke, kan.')
    put(ws, 98.1, 99.3, 'Tapi so far okay lah.')
    put(ws, 99.3, 102.0, 'Ni pun soft close dia.')
    put(ws, 102.0, 103.1, 'Kita try.')
    put(ws, 103.1, 104.9, 'So itu sahaja perkongsian aku pada kali ni.')
    put(ws, 108.0, 109.1, 'jangan lupa tekan button follow.')
    put(ws, 109.2, 110.9, 'Okay, see you in the next video.')


def fix_t(ws):
    put(ws, 0, 1.7, 'Pemulaan tahun baru macam mana?')
    put(ws, 1.7, 3.6, 'Untuk aku, inilah dia.')
    put(ws, 3.6, 4.9, 'Pemulaan tahun baru aku.')
    put(ws, 5.1, 7.4, 'Welcome 2027.')
    put(ws, 10.5, 10.6, 'ni.')
    put(ws, 10.6, 13.95, 'Macam mana korang, okay ke untuk tahun baru ni?')
    put(ws, 14.0, 17.2, 'Sekarang aku berada dekat Seri Iskandar, Perak.')
    put(ws, 17.2, 21.05, 'Kita dah nak fasa-fasa handover project.')
    put(ws, 21.05, 22.4, 'So, inilah dia')
    put(ws, 22.4, 24.6, 'yang kita makeover')
    put(ws, 24.6, 26.8, 'daripada macam ni,')
    put(ws, 26.8, 27.6, 'yang korang tengok ni.')
    put(ws, 29.0, 31.35, 'So yang sekarang ni lah yang kita tengah buat.')
    put(ws, 31.35, 33.3, 'So, inilah dia.')
    put(ws, 33.4, 37.3, 'Ni ada contoh daripada kilang hari tu.')
    put(ws, 37.4, 40.8, 'Mat, sihat Mat? Alhamdulillah, sihat.')
    put(ws, 43.0, 43.45, 'terdekat')
    put(ws, 44.5, 45.5, 'project kat sini.')
    put(ws, 45.5, 46.9, 'GP clinic.')
    put(ws, 46.9, 49.3, 'Kita bantu doktor')
    put(ws, 52.0, 53.2, 'Follow CKAPS compliance.')
    put(ws, 53.3, 55.6, 'Dan insyaAllah, kalau korang')
    put(ws, 57.6, 58.0, 'juga.')
    put(ws, 58.2, 60.3, 'Ataupun selain daripada klinik pun boleh juga.')
    put(ws, 60.4, 62.5, 'Spa boleh, butik boleh.')
    put(ws, 62.5, 63.7, 'Just contact je')
    put(ws, 65.8, 67.8, 'Sampai jadi.')
    put(ws, 69.3, 71.1, 'Kita orang akan update pada')
    put(ws, 71.1, 71.9, 'post-post')


def c():
    cid = "v0101-klinik-reject"
    c, A, ws = k.base("c", cid, {}); fix_c(ws)
    cut = segs("c"); T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("reject"), 0.8), (T("cantik", 26), 0.8), (T("rupa-rupanya"), 0.8), (T("salah"), 0.8)], shakes=[])
    e0 = cut("tukang dah ikut"); r0 = cut("kenapa reject"); p0 = cut("perak")
    c.hook21("Klinik dah siap, lawa", "CKAPS", "REJECT!", 0.0, T("sebab") - 0.05, icon="x", sub="Doktor tak boleh guna")
    c.stamp2("CKAPS REJECT", T("reject") - 0.1, e0 - T("reject") + 0.05, top=330, cls="")
    c.trans(e0, "zoom")
    c.mtag("Ikut CKAPS", e0 + 0.35, 2.9, icon="check", top=330, small="Tukang dah")
    c.mtag("Pintu 1,200 dah ukur", T("pembukaan", e0) - 0.05, r0 - T("pembukaan", e0) - 0.05, icon="ruler", top=330, small="Contoh")
    embed(c, "j", r0, p0 - r0, [(0.35, r0 + 0.3), (1.35, T("reject", r0) - 0.1), (2.6, p0)])
    c.trans(p0, "whip")
    l0, u0, d0 = cut("klinik lama"), cut("rupa lebih"), cut("pintu baru")
    c.pin2("Seri Iskandar, Perak", "Klinik klien", p0 + 0.25, l0 - p0 - 0.3, top=330)
    h0 = T("klinik", l0) - 0.05; bro(c, "hall", h0, 1.75, 0.80)
    c.mtag("Lebih 20 tahun", h0 + 0.1, T("tapi", h0) - h0 - 0.15, icon="clock", top=330, small="Dah beroperasi")
    c.stamp2("MAKEOVER!", T("makeover", h0 + 2), u0 - T("makeover", h0 + 2) + 0.95, top=330, cls="y")
    c.mtag("Sedia untuk 2027", T("menarik") - 0.1, d0 - T("menarik"), icon="star", top=330, small="Rupa baru")
    b0, f0 = cut("bilik ubat"), cut("close up")
    c.mtag("Pintu baru", d0 + 0.15, T("bilik", d0) - d0 - 0.25, icon="door", top=330)
    c.mtag("Bilik ubat baru", T("bilik", d0), T("kaunter") - T("bilik", d0) - 0.1, icon="star", top=330)
    c.mtag("Kaunter baru", T("kaunter"), f0 - T("kaunter") - 0.05, icon="cabinet", top=330)
    w0, q0 = cut("toilet pun"), cut("persoalannya")
    c.mtag("Tinggal finishing", f0 + 0.15, w0 - f0 - 0.3, icon="hammer", top=330, small="Kaunter")
    m0 = T("refurbish") - 0.1
    bro(c, "wc", w0, m0 - w0, 1.3); c.mtag("Sebelum", w0 + 0.05, m0 - w0 - 0.05, icon="x", top=330, small="Toilet")
    c.trans(m0, "wipe"); c.mtag("Selepas", m0 + 0.2, q0 - m0 - 0.25, icon="check", top=330, small="Toilet")
    c.trans(q0, "glitch")
    x0, x1 = cut("toilet 900"), cut("rupa-rupanya")
    c.stamp2("Kenapa tetap reject?", T("kenapa", q0) - 0.05, cut("dah minta") - T("kenapa", q0) - 0.05, top=330, cls="")
    c.mtag("Tukang dah follow", cut("dah minta") + 0.1, x0 - cut("dah minta") - 0.15, icon="check", top=330)
    c.mtag("Toilet min. 900", x0 + 0.15, cut("kena reject") - x0 - 0.2, icon="ruler", top=330, small="Dah ukur")
    c.stamp2("REJECT", cut("kena reject") + 0.25, x1 - cut("kena reject") - 0.2, top=330, cls="")
    o0, o1 = cut("dia ukur"), cut("isu biasa")
    c.stamp2("Sebab apa?", x1 + 0.1, o0 - x1 - 0.1, top=330, cls="y")
    embed(c, "o", o0, o1 - o0, [(0.4, o0 + 0.3), (1.6, cut("900 tu") + 0.55), (3.0, cut("opening size") + 0.1), (4.6, T("termasuk") - 0.1), (6.0, cut("pintu pasang") - 0.05), (6.8, o1 - 1.15), (8.0, o1)])
    c.trans(o1, "whip")
    y0, y1, g0, g1 = cut("dan yang"), cut("salah ukur"), cut("betulkan"), cut("tukang tak nak")
    c.mtag("Isu yang biasa berlaku", o1 + 0.25, y0 - o1 - 0.3, icon="chat", top=330)
    c.mtag("Isu tambahan", y0 + 0.1, y1 - y0 - 0.15, icon="bolt", top=330)
    c.mtag("Kena kos lagi", y1 + 0.5, g0 - y1 - 0.55, icon="wrench", top=330, small="Salah ukur")
    c.mtag("Minta tukang betulkan", g0 + 0.1, T("tapi", g0) - g0 - 0.15, icon="hammer", top=330, small="Doktor")
    c.mtag("Dah deal macam tu", T("tapi", g0), g1 - T("tapi", g0) - 0.1, icon="x", top=330)
    s0 = cut("especially")
    embed(c, "l", g1, s0 - g1, [(0.3, g1 + 0.2), (2.6, cut("klien tak bayar") - 0.1), (5.0, T("scam") - 0.1), (8.0, s0)])
    c.trans(s0, "zoom")
    n0, v0 = cut("deal elok"), cut("make sure")
    c.mtag("Nak buka klinik sendiri?", s0 + 0.3, n0 - s0 - 0.35, icon="door", top=330)
    c.mtag("Deal elok-elok", n0 + 0.05, v0 - n0 - 0.1, icon="check", top=330, small="Dengan tukang")
    z0 = cut("tak faham"); i0 = cut("itu sahaja")
    embed(c, "b", v0, z0 - v0, [(0.3, cut("ukur bukan") + 0.2), (1.5, T("bersih", v0) - 0.15), (4.0, z0)])
    c.mtag("Ada tukang tak faham", z0 + 0.1, cut("kena guide") - z0 - 0.15, icon="x", top=330)
    c.stamp2("Kena guide!", T("tunjuk") - 0.1, i0 - T("tunjuk") + 0.05, top=330, cls="g")
    c.trans(i0, "dip")
    c.cta(cut("jangan lupa") - 0.3, A - 0.15, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    hot = {"reject", "ckaps", "siap", "lawa", "cantik", "1200", "900", "20", "tahun", "2027", "makeover", "perak", "pintu", "baru", "kaunter", "bilik", "ubat", "toilet", "refurbish", "kenapa", "opening", "size", "salah", "ukur", "kos", "betulkan", "bayar", "scam", "deal", "elok-elok", "bersih", "pembukaan", "tunjuk", "guide", "requirement", "like", "share", "follow"}
    sent(ws); k.finish(c, "c", A, ws, hot, "1/1: Klinik dah siap tapi CKAPS reject", cid)


def kab():
    cid = "v0101-kabinet-klinik"
    c, A, ws = k.base("k", cid, {}); fix_k(ws)
    cut = segs("k"); d = cut("jangan lupa") - 103.3667      # the drawer shot was made longer after the word timings
    for x in ws:
        if x[1] > 103.0: x[1] += d; x[2] += d
    T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("double"), 0.8), (T("sop"), 0.8), (T("sama"), 0.8), (T("better"), 0.8)], shakes=[])
    e0, e1, e2, e3 = cut("progress"), cut("dari kilang"), cut("installation"), cut("seri")
    c.hook21("Hujung kabinet", "ROSAK,", "CACAT, PECAH", 0.0, e0 - 0.05, icon="x", sub="Benda yang kita tak nak")
    bro(c, "edge", 0.0, e0, 0.0)
    c.trans(e0, "zoom")
    c.mtag("Progress kabinet", e0 + 0.35, e1 - e0 - 0.4, icon="cabinet", top=330, small="Siap pasang")
    c.mtag("Buat dekat kilang sendiri", e1 + 0.05, e2 - e1 - 0.1, icon="hammer", top=330)
    c.mtag("Process installation", e2 + 0.05, e3 - e2 - 0.1, icon="wrench", top=330)
    s0, s1, s2, s3 = cut("kabinet pertama"), cut("requirement"), cut("kabinet kita"), cut("touch up sikit")
    c.pin2("Seri Iskandar, Perak", "Klinik GP", e3 + 0.05, s0 - e3 - 0.1, top=330)
    c.trans(s0, "whip")
    c.mtag("Utility sink", s0 + 0.3, T("wajib") - s0 - 0.4, icon="drop", top=330, small="Kabinet 1")
    c.stamp2("Klinik GP WAJIB ada", T("wajib") - 0.1, s1 - T("wajib") + 0.05, top=330, cls="y")
    c.mtag("Mesti double sink", s1 + 0.05, s2 - s1 - 0.1, icon="check", top=330, small="CKAPS")
    c.mtag("Dah install", s2 + 0.1, s3 - s2 - 0.15, icon="check", top=330)
    a0, a1, a2, a3, b0 = cut("aku kena"), cut("quality"), cut("kilang kita"), cut("so far"), cut("yang kedua")
    c.mtag("Touch up sikit lagi", s3 + 0.1, a0 - s3 - 0.15, icon="star", top=330)
    c.mtag("Quality ikut SOP", a1 + 0.05, a2 - a1 - 0.1, icon="shield", top=330, small="Standard kita")
    c.mtag("Tengah upgrade", a2 + 0.1, a3 - a2 - 0.15, icon="wrench", top=330, small="Kilang kita pun")
    c.stamp2("So far so good!", a3 + 0.2, T("cuma", a3) - a3 - 0.1, top=330, cls="g")
    c.mtag("Ada yang kena touch up", T("cuma", a3) + 0.1, b0 - T("cuma", a3) - 0.15, icon="wrench", top=330)
    c.trans(b0, "zoom")
    b1, t0, t1 = cut("klien request"), cut("terengganu"), cut("laluan")
    c.mtag("Kaunter custom", b0 + 0.3, b1 - b0 - 0.35, icon="cabinet", top=330, small="Kabinet 2")
    c.mtag("Klien yang request", b1 + 0.05, t0 - b1 - 0.1, icon="chat", top=330)
    embed(c, "m", t0, t1 - t0, [(0.4, t0 + 0.3), (2.6, cut("bentuk sama")), (4.4, T("bentuk") - 0.05), (5.2, T("colour") - 0.05), (6.4, T("sizing") - 0.1), (8.0, t1)])
    l0, n0, h0 = cut("lampu"), cut("nak check"), cut("hujung")
    embed(c, "w", t1, l0 - t1, [(0.3, t1 + 0.2), (2.2, T("1200") - 0.2), (4.4, l0)])
    c.mtag("Ada lampu dekat sini", l0 + 0.1, n0 - l0 - 0.15, icon="bolt", top=330)
    c.stamp2("Jom check!", n0 + 0.2, h0 - n0 - 0.2, top=330, cls="y")
    m0, d0, u0, f0 = cut("makin better"), cut("depan"), cut("touch up lagi"), cut("nanti aku")
    c.mtag("Paling issue: hujung ni", h0 + 0.1, T("jadi", h0) - h0 - 0.15, icon="x", top=330)
    c.mtag("Kita main Formica", T("jadi", h0), m0 - T("jadi", h0) - 0.1, icon="layers", top=330, small="Tutup hujung")
    c.stamp2("Makin better!", T("better") - 0.5, d0 - T("better") + 0.5, top=330, cls="g")
    c.mtag("Depan kena improve", d0 + 0.05, u0 - d0 - 0.1, icon="wrench", top=330)
    c.mtag("Touch up lagi", u0 + 0.05, f0 - u0 - 0.1, icon="star", top=330)
    c.trans(f0, "whip")
    p0, g0, j0 = cut("formica pecah"), cut("closet"), cut("jangan lupa")
    c.nextup(f0 + 0.3, p0 - 0.1, "Next video", "Cara touch up", icon="wrench")
    c.mtag("Kalau Formica pecah?", p0 + 0.1, g0 - p0 - 0.15, icon="x", top=330)
    c.mtag("Laci soft close", T("soft", g0) - 0.1, j0 - T("soft", g0) - 0.05, icon="cabinet", top=330, small="Tengok ni")
    c.sfx("click-soft", j0 - 0.33, 0.5)
    c.trans(j0, "dip")
    c.cta(j0 + 0.2, A - 0.15, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    hot = {"rosak", "cacat", "pecah-pecah", "pecah", "kabinet", "kilang", "installation", "seri", "iskandar", "perak", "utility", "sink", "wajib", "ckaps", "double", "quality", "sop", "custom", "request", "kaunter", "terengganu", "bentuk", "colour", "sama", "sizing", "1200", "lampu", "hujung-hujung", "formica", "better", "improve", "touch", "up", "soft", "close", "like", "share", "follow"}
    sent(ws); k.finish(c, "k", A, ws, hot, "1/1: Kabinet dan kaunter klinik Seri Iskandar", cid)


def t():
    cid = "v0101-tahun-baru"
    c, A, ws = k.base("t", cid, {}); fix_t(ws)
    cut = segs("t"); T = lambda tok, after=0.0: at(ws, tok, after)
    c.camera21(punches=[(T("handover"), 0.8), (T("makeover"), 0.8), (T("boss"), 0.8), (T("sampai", 50), 0.8)], shakes=[])
    e0, p0, h0, i0 = cut("welcome"), cut("sekarang aku"), cut("dah nak"), cut("so inilah")
    c.hook21("Pemulaan tahun baru", "1 JAN 2027", "DAH DI SITE", 0.0, e0 - 0.05, icon="hammer", sub="Korang macam mana?")
    c.trans(e0, "zoom")
    c.stamp2("Selamat tahun baru!", T("selamat", e0) - 0.05, T("macam", e0) - T("selamat", e0) - 0.1, top=330, cls="y")
    c.mtag("Korang okay ke?", T("macam", e0), p0 - T("macam", e0) - 0.1, icon="chat", top=330)
    c.pin2("Seri Iskandar, Perak", "Klinik GP", p0 + 0.3, h0 - p0 - 0.35, top=330)
    c.mtag("Dah dekat handover", h0 + 0.1, i0 - h0 - 0.15, icon="star", top=330)
    c.trans(i0, "whip")
    m0, v0, n0, q0 = cut("yang kita makeover"), cut("video lama"), cut("yang sekarang"), cut("contoh kilang")
    c.stamp2("Inilah dia", i0 + 0.3, m0 - i0 - 0.3, top=330, cls="g")
    b0 = T("daripada", m0) - 0.05; z = T("yang", v0 + 0.1) if 0 else v0 + 0.95
    bro(c, "hall", b0, 1.8, 0.75); bro(c, "wc", b0 + 1.8, n0 - b0 - 1.8, 1.0)
    c.mtag("Sebelum", b0 + 0.1, n0 - b0 - 0.15, icon="x", top=330, small="Video lama")
    c.trans(n0, "wipe")
    c.mtag("Sekarang", n0 + 0.25, q0 - n0 - 0.3, icon="check", top=330, small="Makeover")
    g0, g1, g2 = cut("big boss"), cut("masa terdekat"), cut("bantu doktor")
    c.mtag("Kaunter dari kilang", q0 + 0.1, g0 - q0 - 0.15, icon="cabinet", top=330, small="Siap pasang")
    c.stamp2("Big boss kita", T("big") - 0.1, g1 - T("big") + 0.0, top=330, cls="y")
    c.mtag("Nak handover dah", g1 + 0.1, g2 - g1 - 0.15, icon="star", top=330, small="Klinik GP")
    f0, k0, a0, i1 = cut("follow ckaps"), cut("kalau korang"), cut("contact"), cut("itu sahaja")
    c.mtag("Bantu doktor renovate", g2 + 0.1, f0 - g2 - 0.15, icon="wrench", top=330)
    c.stamp2("Ikut CKAPS", f0 + 0.05, k0 - f0 - 0.1, top=330, cls="g")
    embed(c, "p", k0, a0 - k0, [(0.4, k0 + 0.35), (4.0, cut("selain")), (6.0, T("spa") - 0.1), (7.4, T("butik") - 0.1), (10.0, a0)])
    c.trans(a0, "whip")
    c.mtag("Contact je kita", a0 + 0.25, T("sampai", a0) - a0 - 0.35, icon="chat", top=330)
    c.stamp2("Bantu sampai jadi!", T("sampai", a0) - 0.05, i1 - T("sampai", a0) + 0.0, top=330, cls="y")
    c.trans(i1, "dip")
    c.cta(i1 + 0.4, A - 0.15, t_like=i1 + 1.2, t_share=i1 + 1.9, t_follow=i1 + 2.6, topics=[])
    hot = {"2027", "selamat", "tahun", "baru", "seri", "iskandar", "perak", "handover", "project", "makeover", "lama", "sekarang", "kilang", "big", "boss", "gp", "clinic", "klinik", "doktor", "renovation", "renovate", "ckaps", "spa", "butik", "contact", "bantu", "jadi"}
    sent(ws); k.finish(c, "t", A, ws, hot, "1/1: Pemulaan tahun baru 2027 di site klinik", cid)


if __name__ == "__main__":
    for x in sys.argv[1:] or ["c", "k", "t"]:
        {"c": c, "k": kab, "t": t}[x]()
