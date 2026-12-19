"""19/12 commercial, story 2 (hantu layout): d1 the form did not pass CKAPS, renovation already running, a ghost says the rooms are too small ->
d2 paper ghost with red X marks chases the doctor, she faints -> d4 Enoxin bursts in through the door as the saviour, redoes the plan to CKAPS, the ghost explodes ->
d3 next morning: documents complete, he sweeps the tiny ghost away, both laugh. Story text, SFX, transitions, Enoxin end card.
Native clip audio kept (loudness-matched); no music in the draft.
usage: python3 -I build_ad2_1912.py   (needs prep_ad2.sh, then cut_ad2_1912.py: ad2_aroll.mp4, last_ad2.jpg, segs_ad2.json)"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4

k.gen.CSS += r"""
/* ---------- 19/12 ad story lines (below the faces) ---------- */
.sy { position: absolute; left: 50px; right: 50px; top: 1430px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.sy-k { font-weight: 800; font-size: 38px; letter-spacing: 0.14em; text-transform: uppercase; color: #fff; background: rgba(21,23,26,0.86); padding: 8px 22px; border-radius: 12px; }
.sy-t { margin-top: 16px; font-weight: 800; font-size: 92px; line-height: 1.02; text-transform: uppercase; color: #fff; text-shadow: 0 6px 26px rgba(0,0,0,0.75); }
.sy-t .g { color: #f5c22e; }
.sy-t span { display: inline-block; }
/* night -> morning time skip */
.tskip { position: absolute; inset: 0; background: #000; display: flex; align-items: center; justify-content: center; }
.tskip span { font-weight: 800; font-size: 72px; letter-spacing: 0.12em; text-transform: uppercase; color: #fff; }
"""


def story(c, kicker, words, start, dur, sfx="whoosh-short"):
    """words: list of (text, gold) shown one by one."""
    s = c.uid("sy")
    line = " ".join(f'<span id="{s}w{i}" class="{"g" if g else ""}">{k.esc(t)}</span>' for i, (t, g) in enumerate(words))
    c.layers.append(f'<section id="{s}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="sy"><div class="sy-k" id="{s}k">{k.esc(kicker)}</div><div class="sy-t">{line}</div></div></section>')
    J = c.js.append
    J(f'tl.fromTo("#{s}k", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {start:.3f});')
    for i in range(len(words)):
        J(f'tl.fromTo("#{s}w{i}", {{ y: 60, scale: 0.6, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.2)" }}, {start + 0.2 + i * 0.16:.3f});')
    J(f'tl.to("#{s} .sy", {{ opacity: 0, y: -24, duration: 0.25 }}, {start + dur - 0.25:.3f});')
    if sfx:
        c.sfx(sfx, start - 0.03, 0.3)
    c.sfx("pop", start + 0.2, 0.25)


def build():
    import json
    cid = "v1912-ad2-hantu-layout-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad2.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    gh, sc, bm, dc = T["ghost"], T["scream"], T["boom"], T["doc"]
    src = lambda beat, s0, t: T[beat] + (t - s0)   # source time inside a piece -> output time
    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad2_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)
    c.camera21(punches=[(gh + 1.2, 1.0), (sc + 0.1, 0.8), (T["enter"] + 0.05, 1.0), (bm + 0.2, 0.8), (dc + 1.0, 0.8)], shakes=[sc + 0.3, bm + 0.25])

    # d1: the night before, the ghost at the door
    story(c, "Borang dah hantar", [("Tak", False), ("lepas", False), ("CKAPS.", True)], 0.25, T["close"] + 1.2)
    c.sfx("whoosh", T["wind"] + 0.1, 0.35)
    story(c, "Renovation dah jalan", [("Tiba-tiba...", True)], T["wind"] + 0.3, 3.9, sfx=None)
    c.sfx("impact-bass-2", gh + 1.2, 0.5)

    # d2: layout rejected, chased, faints
    c.trans(sc, "whip")
    c.stamp2("Hantu<br>datang kacau!", sc + 0.3, 2.8, top=1450)
    c.sfx("impact-bass-1", sc + 0.3, 0.45)
    story(c, "Dah la borang kena reject", [("Hantu", False), ("pulak", False), ("kacau.", True)], T["chase"] + 0.2, 2.5)
    story(c, "Nasib badan", [("Lari,", False), ("Doktor!", True)], T["chase"] + 2.9, 2.1)
    c.sfx("impact-bass-1", src("faint", 10.033, 12.45), 0.5)
    story(c, "Terkejut punya pasal", [("Pengsan", False), ("terus.", True)], T["faint"] + 0.2, T["enter"] - T["faint"] - 0.25, sfx=None)

    # d4: Team Enoxin redoes the plan
    # hero entrance through the door - no title card, the footage carries it
    c.sfx("riser", T["enter"] - 1.1, 0.35)
    c.sfx("impact-bass-2", T["enter"] + 0.02, 0.6)
    c.sfx("whoosh-cinematic", T["enter"] + 0.05, 0.4)
    story(c, "Tiba-tiba", [("Bang", False), ("Fasz", True), ("datang.", False)], T["enter"] + 0.6, 2.4, sfx=None)
    story(c, "Team Enoxin", [("Datang", False), ("selamatkan.", True)], T["enter"] + 3.1, 1.85)
    story(c, "Semak semula", [("Ikut", False), ("saiz", False), ("bilik.", True)], T["plan"] + 0.1, 2.15)
    c.sfx("sparkle", src("plan", 5.0, 7.5), 0.4)
    c.sfx("impact-bass-2", bm + 0.15, 0.55)
    story(c, "Masalah layout", [("Settle.", True)], bm + 0.35, T["wake"] - bm - 1.15, sfx=None)

    # d3: next morning - slow fade through black with a time card, no whip
    wk = T["wake"]
    c.layers.append(f'<section id="tsk" class="clip" data-start="{wk - 0.75:.3f}" data-duration="1.75" data-track-index="8">'
                    f'<div class="tskip" id="tskb"><span id="tskt">Esok pagi...</span></div></section>')
    c.js.append(f'tl.fromTo("#tskb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, ease: "power1.in" }}, {wk - 0.75:.3f});')
    c.js.append(f'tl.fromTo("#tskt", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {wk - 0.3:.3f});')
    c.js.append(f'tl.to("#tskt", {{ opacity: 0, duration: 0.2 }}, {wk + 0.35:.3f});')
    c.js.append(f'tl.to("#tskb", {{ opacity: 0, duration: 0.45, ease: "power1.out" }}, {wk + 0.5:.3f});')
    c.sfx("whoosh-short", wk - 0.75, 0.2)
    c.sfx("sparkle", wk + 0.45, 0.3)
    c.sfx("chime", dc + 1.0, 0.45)
    story(c, "Bangun-bangun", [("Dokumen", False), ("lengkap.", True)], dc + 0.2, 2.5)
    story(c, "Team Enoxin", [("Rilek", False), ("je.", True)], T["coffee"] + 0.1, 1.8)
    story(c, "Hantu layout?", [("Sapu", False), ("je.", True)], T["sweep"] + 0.2, 2.45)
    story(c, "Klinik baru", [("Layout", False), ("ikut", False), ("CKAPS.", True)], T["laugh"] + 0.1, 1.4)
    story(c, "Plan klinik?", [("Buat", False), ("betul", True), ("dari", False), ("awal.", True)], T["both"] + 0.15, A - T["both"] - 0.15)

    # the two spoken lines as subtitles
    ws = [["Bilik", src("ghost", 10.3, 11.4), src("ghost", 10.3, 12.0)], ["tak", src("ghost", 10.3, 12.0), src("ghost", 10.3, 12.7)],
          ["cukup", src("ghost", 10.3, 12.7), src("ghost", 10.3, 13.9)], ["saiz...", src("ghost", 10.3, 13.9), src("ghost", 10.3, 14.9)],
          ["Ikut", src("plan", 5.0, 7.3), src("plan", 5.0, 7.48)], ["garis", src("plan", 5.0, 7.48), src("plan", 5.0, 7.99)],
          ["panduan", src("plan", 5.0, 7.99), src("plan", 5.0, 8.82)], ["CKAPS.", src("plan", 5.0, 8.82), src("plan", 5.0, 9.6)]]
    c.image(F + "last_ad2.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Layout & design build klinik · CKAPS", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, {"cukup", "saiz", "ckaps"}, hide=[(0.0, ws[0][1] - 0.05), (ws[3][2] + 0.1, ws[4][1] - 0.05), (ws[7][2] + 0.1, A + END)])
    c.layers = [l for l in c.layers if "sfx/glitch" not in l]   # user: no glitch / "bunyi rosak" sounds at all
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "19/12 iklan 2: hantu layout -> Team Enoxin (draft)")


if __name__ == "__main__":
    build()
