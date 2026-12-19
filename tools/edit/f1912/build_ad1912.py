"""19/12 commercial: four Higgsfield story clips joined (c4 contractor takes the money and vanishes -> c3 runs, site leaks,
doctor cries -> c2 Team Enoxin arrives -> c1 on-time handover, happy tears) with story text, transitions, SFX and an Enoxin end card.
Native clip audio kept (loudness-matched); no music in the draft.
usage: python3 -I build_ad1912.py   (needs prep_ad.sh, then cut_ad1912.py: ad_aroll.mp4, last_ad.jpg, segs_ad.json)"""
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
    cid = "v1912-ad-contractor-lari-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad.json"))
    A = segs["duration"]
    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    dk, rn, vn, rd = T["desk"], T["rain"], T["vanish"], T["read"]
    c.camera21(punches=[(vn + 0.3, 0.8), (rn + 0.05, 1.0), (dk + 3.5, 0.8), (rd + 2.0, 0.8)], shakes=[vn + 0.5, rn + 0.1])

    # c4: the deal, then he vanishes
    story(c, "Klinik baru", [("Bayar", False), ("penuh.", True)], 3.05, T["phone"] - 3.1)
    c.sfx("notification", T["phone"] + 0.15, 0.4)
    story(c, "Seminggu lepas", [("Call", False), ("tak", False), ("angkat.", True)], T["phone"] + 0.2, 3.55, sfx=None)
    c.sfx("glitch-1", vn + 0.25, 0.45)
    c.stamp2("Contractor<br>hilang!", vn + 0.35, 2.3, top=1450)

    # c3: the run-away, the leaking site
    c.trans(T["ceiling"], "glitch")
    story(c, "Contractor", [("Lari", True), ("ikut", False), ("siling.", False)], T["ceiling"] + 0.3, 3.6)
    story(c, "WhatsApp?", [("Blue", False), ("tick", False), ("je.", True)], T["search"] + 0.1, 3.35)
    story(c, "Kena cari", [("Lari", False), ("lagi.", True)], T["wheelchair"] + 0.1, 2.4)
    c.sfx("impact-bass-1", rn, 0.5)
    story(c, "Site terbengkalai", [("Bocor.", False), ("Duit", True), ("habis.", True)], rn + 0.1, 2.3, sfx=None)
    story(c, "Klinik tak siap", [("Rugi", False), ("masa.", True), ("Rugi", False), ("duit.", True)], rn + 2.5, T["desk"] - rn - 2.55)

    # c2: one continuous take - the right people show up
    c.trans(dk, "wipe", "Pengajaran dia", "Cari yang<br>ahli")
    story(c, "Doktor masih stres", [("Cari", False), ("jalan", False), ("keluar.", True)], dk + 1.0, 2.3)
    c.sfx("riser", dk + 2.6, 0.35)
    c.mtag("Team Enoxin datang", dk + 3.5, 2.3, icon="hammer", top=1450)
    story(c, "Kami ambil alih", [("Design.", False), ("Build.", False), ("CKAPS.", True)], dk + 6.0, 2.9)
    story(c, "Satu team", [("Semua", False), ("settle.", True)], dk + 9.1, T["clock"] - dk - 9.15)

    # c1: on time, handover, happy tears
    c.trans(T["clock"], "whip")
    c.sfx("click", T["clock"] + 0.2, 0.4)
    story(c, "Tepat pada masa", [("Siap", False), ("ikut", True), ("jadual.", True)], T["clock"] + 0.1, 2.05)
    story(c, "Serah projek", [("Ikut", False), ("tarikh.", True)], T["handover"] + 0.4, 2.5)
    story(c, "Semua", [("Dokumen", False), ("lengkap.", True)], T["handover"] + 3.0, 2.45)
    c.sfx("chime", rd + 2.0, 0.45)
    story(c, "Akhirnya", [("Klinik", False), ("siap.", True)], rd + 2.0, 2.45, sfx=None)
    story(c, "Renovate klinik?", [("Pilih", False), ("ahli", True), ("dia.", True)], rd + 4.6, A - rd - 4.6)

    # contractor's line as a subtitle
    ws = [["Dua", 0.0, 0.5], ["minggu", 0.5, 1.4], ["siap,", 1.4, 2.4], ["Doktor!", 2.4, 3.0]]
    c.image(F + "last_ad.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Design & build klinik · CKAPS", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, {"minggu", "siap"}, hide=[(3.05, A + END)])
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "19/12 iklan: contractor lari -> Team Enoxin (draft)")


if __name__ == "__main__":
    build()
