"""19/12 commercial, story 2 - storytelling version ("Hantu CKAPS"): same cut as build_ad2_1912.py (ad2_aroll.mp4), but the
story is told as one continuous written narration (no VO): one sentence at a time, soft fade, placed on the shot it describes.
No pop-in words, stamps or tags; dialogue subtitles and scene SFX stay. Dr. Nur's form fails CKAPS while the renovation is
already running -> a ghost at the door ("Bilik tak cukup saiz...") -> she screams, runs, faints -> Bang Fasz from Enoxin
comes through the door, redoes the plan to CKAPS, the ghost bursts -> next morning, documents complete, ghost swept away.
usage: python3 -I build_ad2c_1912.py   (needs prep_ad2.sh, then cut_ad2_1912.py: ad2_aroll.mp4, last_ad2.jpg, segs_ad2.json)"""
import re
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4

k.gen.CSS += r"""
/* ---------- 19/12 ad 2: storytelling narration (below the faces) ---------- */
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
    cid = "v1912-ad2-hantu-cerita-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad2.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    gh, sc, bm, dc, wk = T["ghost"], T["scream"], T["boom"], T["doc"], T["wake"]
    src = lambda beat, s0, t: T[beat] + (t - s0)   # source time inside a piece -> output time
    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad2_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)
    c.camera21(punches=[(gh + 1.2, 1.0), (sc + 0.1, 0.8), (T["enter"] + 0.05, 1.0), (bm + 0.2, 0.8), (dc + 1.0, 0.8)], shakes=[sc + 0.3, bm + 0.25])

    # the story, sentence by sentence, each on the shot it describes
    narr(c, "Malam tu, Dr. Nur masih kat klinik.", 0.2, 2.3)                                   # reading at the desk
    narr(c, "Keputusan *CKAPS* sampai. Permohonan tak lepas.", 2.4, T["wind"] + 0.45)           # close-up, the letter
    narr(c, "Padahal renovation dah separuh jalan...", T["wind"] + 0.55, T["wind"] + 2.5)       # plans flutter
    narr(c, "Dr. Nur dengar bunyi. Dia pergi check pintu...", T["wind"] + 2.6, gh + 1.0)        # she turns, the door
    # gh+1.1 .. gh+4.6: the ghost speaks (subtitle below)
    narr(c, "Dr. Nur terkejut. Menjerit sekuat hati.", sc + 0.12, T["chase"] - 0.25)            # scream
    narr(c, "Dia lari. Hantu tu kejar satu klinik.", T["chase"] + 0.15, T["chase"] + 2.55)      # the chase
    narr(c, "Dah la tak lepas *CKAPS*, kena kejar hantu pulak.", T["chase"] + 2.65, T["faint"] - 0.05)
    narr(c, "Terkejut punya pasal, Dr. Nur pengsan.", T["faint"] + 0.35, T["enter"] - 0.08)     # looks up, faints
    narr(c, "Tengah huru-hara, pintu depan terbuka.", T["enter"] + 0.25, T["enter"] + 2.45)     # door bursts open
    narr(c, "*Bang Fasz* dari *Enoxin* sampai.", T["enter"] + 2.55, T["plan"] - 0.08)           # walks in
    narr(c, "Dia buka plan. Semak saiz setiap bilik.", T["plan"] + 0.12, src("plan", 5.0, 7.25))  # faces the ghost, plan
    # plan 7.3 .. 9.6 (source): "Ikut garis panduan CKAPS." (subtitle below)
    narr(c, "Hantu layout tu terus hancur.", bm + 0.1, wk - 0.8)                                # it bursts into paper
    narr(c, "Dr. Nur terjaga. Dokumen dah lengkap.", wk + 0.95, dc + 1.05)                      # wakes, the document
    narr(c, "Semua ikut *CKAPS*. Lega.", dc + 1.15, T["coffee"] - 0.05)                         # reads it, happy
    narr(c, "*Bang Fasz*? Rilek minum kopi.", T["coffee"] + 0.1, T["sweep"] - 0.05)             # coffee
    narr(c, "Sisa hantu semalam? Sapu masuk penyodok je.", T["sweep"] + 0.15, T["laugh"] - 0.05)  # sweeps the doll
    narr(c, "Rupanya hantu paling seram...", T["laugh"] + 0.1, T["both"] + 0.4)                 # she laughs
    narr(c, "...layout yang tak ikut *CKAPS*.", T["both"] + 0.5, A)                             # both laugh

    # scene sound design only (no per-text pops)
    c.sfx("whoosh", T["wind"] + 0.1, 0.35)
    c.sfx("impact-bass-2", gh + 1.2, 0.5)
    c.sfx("whoosh", sc - 0.22, 0.4)
    c.sfx("impact-bass-1", sc + 0.3, 0.45)
    c.sfx("impact-bass-1", src("faint", 10.033, 12.45), 0.5)
    c.sfx("riser", T["enter"] - 1.1, 0.35)
    c.sfx("impact-bass-2", T["enter"] + 0.02, 0.6)
    c.sfx("whoosh-cinematic", T["enter"] + 0.05, 0.4)
    c.sfx("sparkle", src("plan", 5.0, 7.5), 0.4)
    c.sfx("impact-bass-2", bm + 0.15, 0.55)
    c.sfx("chime", dc + 1.0, 0.45)
    c.sfx("pop", T["sweep"] + 1.6, 0.3)

    # next morning: slow fade through black with a time card
    c.layers.append(f'<section id="tsk" class="clip" data-start="{wk - 0.75:.3f}" data-duration="1.75" data-track-index="8">'
                    f'<div class="tskip" id="tskb"><span id="tskt">Esok pagi...</span></div></section>')
    c.js.append(f'tl.fromTo("#tskb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5, ease: "power1.in" }}, {wk - 0.75:.3f});')
    c.js.append(f'tl.fromTo("#tskt", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {wk - 0.3:.3f});')
    c.js.append(f'tl.to("#tskt", {{ opacity: 0, duration: 0.2 }}, {wk + 0.35:.3f});')
    c.js.append(f'tl.to("#tskb", {{ opacity: 0, duration: 0.45, ease: "power1.out" }}, {wk + 0.5:.3f});')
    c.sfx("whoosh-short", wk - 0.75, 0.2)
    c.sfx("sparkle", wk + 0.45, 0.3)

    # the two spoken lines as subtitles
    ws = [["Bilik", src("ghost", 10.3, 11.4), src("ghost", 10.3, 12.0)], ["tak", src("ghost", 10.3, 12.0), src("ghost", 10.3, 12.7)],
          ["cukup", src("ghost", 10.3, 12.7), src("ghost", 10.3, 13.9)], ["saiz...", src("ghost", 10.3, 13.9), src("ghost", 10.3, 14.9)],
          ["Ikut", src("plan", 5.0, 7.3), src("plan", 5.0, 7.48)], ["garis", src("plan", 5.0, 7.48), src("plan", 5.0, 7.99)],
          ["panduan", src("plan", 5.0, 7.99), src("plan", 5.0, 8.82)], ["CKAPS.", src("plan", 5.0, 8.82), src("plan", 5.0, 9.6)]]
    c.image(F + "last_ad2.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("Enoxin · Klinik A to Z", 'WhatsApp<em>Enoxin</em>', "Layout & design build klinik · CKAPS", "WhatsApp sekarang", A, END, logo=LOGO)
    c.captions_box(ws, {"cukup", "saiz", "ckaps"}, hide=[(0.0, ws[0][1] - 0.05), (ws[3][2] + 0.1, ws[4][1] - 0.05), (ws[7][2] + 0.1, A + END)])
    c.layers = [l for l in c.layers if "sfx/glitch" not in l]   # user: no glitch / "bunyi rosak" sounds at all
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "19/12 iklan 2: Hantu CKAPS - storytelling (draft)")


if __name__ == "__main__":
    build()
