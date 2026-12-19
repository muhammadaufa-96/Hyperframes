"""19/12 commercial, story 1 - storytelling version ("Contractor lari"): same cut as build_ad1912.py (ad_aroll.mp4), told as one
continuous written narration (no VO), one sentence at a time on the shot it describes; dialogue subtitles and scene SFX stay.
Dr. Nur pays the contractor Bos Lan (recurring series character) in full -> he vanishes, flees through the ceiling, hides, escapes -> site abandoned, she cries ->
Bang Fasz from Enoxin finishes on time, handover, happy tears -> later something breaks, she calls "Enoxin!", he is there at once.
usage: python3 -I build_adc_1912.py   (needs prep_ad.sh, then cut_ad1912.py: ad_aroll.mp4, last_ad.jpg, segs_ad.json)"""
import re
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4

k.gen.CSS += r"""
/* ---------- 19/12 ad 1: storytelling narration (below the faces) ---------- */
.nr { position: absolute; left: 60px; right: 60px; top: 1440px; display: flex; justify-content: center; }
.nr-b { max-width: 900px; text-align: center; font-weight: 700; font-size: 56px; line-height: 1.22; color: #fff;
        background: rgba(21,23,26,0.82); padding: 18px 30px 20px; border-radius: 18px; }
.nr-b .g { color: #f5c22e; }
/* night -> morning time skip */
.tskip { position: absolute; inset: 0; background: #000; display: flex; align-items: center; justify-content: center; }
.tskip span { font-weight: 800; font-size: 72px; letter-spacing: 0.12em; text-transform: uppercase; color: #fff; }
"""


def narr(c, text, start, end):
    """One narration sentence, start..end (output seconds). *word* = gold."""
    n = c.uid("nr")
    html = re.sub(r"\*(.+?)\*", r'<span class="g">\1</span>', k.esc(text))
    dur = end - start
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="nr"><div class="nr-b" id="{n}b">{html}</div></div></section>')
    c.js.append(f'tl.fromTo("#{n}b", {{ y: 14, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power2.out" }}, {start:.3f});')
    c.js.append(f'tl.to("#{n}b", {{ opacity: 0, duration: 0.25 }}, {end - 0.25:.3f});')


def build():
    import json
    cid = "v1912-ad-contractor-cerita-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    dk, rn, vn, rd = T["desk"], T["rain"], T["vanish"], T["read"]
    d2 = lambda t: dk + (t - 1.0)   # c2 source time -> output time
    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)
    c.camera21(punches=[(vn + 0.3, 0.8), (rn + 0.05, 1.0), (dk + 3.5, 0.8), (rd + 2.0, 0.8)], shakes=[vn + 0.5, rn + 0.1])

    # the story, sentence by sentence, each on the shot it describes
    # 0 .. 3.0: the contractor's line (subtitle below)
    narr(c, "Dr. Nur bayar penuh pada *Bos Lan*. Percaya je.", 3.05, T["phone"] + 1.1)                         # grin with the envelope
    narr(c, "Seminggu lepas, *Bos Lan* senyap. WhatsApp blue tick.", T["phone"] + 1.2, vn - 0.05)  # checks the phone
    narr(c, "Rupanya *Bos Lan* dah lesap. Hilang macam halimunan.", vn + 0.15, T["ceiling"] - 0.05)  # fades into the wall
    narr(c, "Bila dicari, *Bos Lan* panjat siling. Lari ikut atas.", T["ceiling"] + 0.2, T["search"] - 0.05)   # escapes through the ceiling
    narr(c, "Dr. Nur cari merata.", T["search"] + 0.1, T["plants"] - 0.05)                       # searching
    narr(c, "*Bos Lan* menyorok belakang pokok.", T["plants"] + 0.1, T["wheelchair"] - 0.05)             # hides in the plants
    narr(c, "Last-last, *Bos Lan* lari naik kerusi roda.", T["wheelchair"] + 0.1, rn - 0.05)                # wheelchair
    narr(c, "Site terbengkalai. Bumbung bocor.", rn + 0.12, rn + 2.25)                            # kneels in the leak
    narr(c, "Duit habis. Klinik tak siap.", rn + 2.35, T["clock"] - 0.08)                         # crying
    narr(c, "Sampailah Dr. Nur jumpa *Enoxin*.", T["clock"] + 0.15, T["handover"] - 0.05)        # the clock
    narr(c, "*Bang Fasz* datang. Tepat pada masa.", T["handover"] + 0.15, T["handover"] + 2.65)   # walks in with the file
    narr(c, "Klinik siap ikut jadual. Dokumen lengkap.", T["handover"] + 2.75, rd - 0.05)         # hands it over
    narr(c, "Dr. Nur baca satu-satu...", rd + 0.15, rd + 2.25)                                   # reads
    narr(c, "Menangis lagi. Kali ni, menangis gembira.", rd + 2.35, rd + 4.85)                    # happy tears
    narr(c, "Akhirnya, klinik impian dia siap.", rd + 4.95, dk - 0.08)                            # looks up, he smiles
    narr(c, "Lepas klinik buka, ada lampu rosak.", dk + 0.12, d2(3.15))                           # stressed at the desk
    # d2 3.21 .. 4.05: "Enoxin!"   d2 5.2 .. 6.4: "Ya, Doktor."   (subtitles below)
    narr(c, "Sebut je *Enoxin*, terus muncul.", d2(6.55), d2(9.3))                                # chatting
    narr(c, "Dah siap pun, kami tetap jaga.", d2(9.4), d2(12.25))                                 # both laughing
    narr(c, "Renovate klinik? Pilih yang responsif.", d2(12.35), A)                               # he smiles to camera

    # scene sound design only (no per-text pops)
    c.sfx("notification", T["phone"] + 0.15, 0.4)
    c.sfx("whoosh-short", vn + 0.25, 0.35)
    c.sfx("whoosh", T["ceiling"] - 0.22, 0.4)
    c.sfx("impact-bass-1", rn, 0.5)
    c.sfx("whoosh-cinematic", T["clock"] - 0.3, 0.35)
    c.sfx("click", T["clock"] + 1.0, 0.4)
    c.sfx("chime", rd + 2.0, 0.45)
    c.sfx("whoosh", dk - 0.22, 0.35)
    c.sfx("riser", dk + 2.6, 0.35)
    c.sfx("pop", dk + 3.4, 0.45)

    ws = [["Dua", 0.0, 0.5], ["minggu", 0.5, 1.4], ["siap,", 1.4, 2.4], ["Doktor!", 2.4, 3.0],
          ["Enoxin!", d2(3.21), d2(4.05)], ["Ya,", d2(5.2), d2(5.45)], ["Doktor.", d2(5.45), d2(6.4)]]
    c.image(F + "last_ad.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Design & build klinik · CKAPS", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, {"minggu", "siap", "enoxin"}, hide=[(3.05, ws[4][1] - 0.05), (ws[6][2] + 0.1, A + END)])
    c.layers = [l for l in c.layers if "sfx/glitch" not in l]   # user: no glitch / "bunyi rosak" sounds at all
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "19/12 iklan 1: Contractor lari - storytelling (draft)")


if __name__ == "__main__":
    build()
