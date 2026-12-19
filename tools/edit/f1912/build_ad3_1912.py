"""19/12 commercial, story 3 - "Pemeriksa Paling Garang" (built from the user's script, Skrip_Pemeriksa_Paling_Garang.md).
Thai-ad comedy: horror tension played for laughs. Dr. Nur's mother arrives (user: she is Mak Dr. Nur, not a mother-in-law) -> "Dia dah sampai." -> she inspects the new clinic,
each check more absurd (dust, knock, spirit level, under the sink) -> big smile: "Siapa buat ni? Rumah mak pun nak buat
macam ni." -> "Dah kahwin belum?" -> wedding ring -> "Alaa..." -> navy end card.
Per the script: hard cuts, no transitions; one title on top for the first 4 s; dialogue captions only; nothing over the ring;
original Higgsfield audio kept, with horror stings / heartbeat / click / sparkle added and a cheerful bed from the smile.
usage: python3 -I build_ad3_1912.py   (needs prep_ad3.sh, then cut_ad3_1912.py: ad3_aroll.mp4, segs_ad3.json)"""
import json
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4

k.gen.CSS += r"""
/* ---------- 19/12 ad 3: Pemeriksa Paling Garang ---------- */
.ttl { position: absolute; left: 50px; right: 50px; top: 190px; text-align: center; font-weight: 900; font-size: 66px;
       line-height: 1.15; color: #fff;
       text-shadow: 0 0 2px #000, 4px 0 0 #000, -4px 0 0 #000, 0 4px 0 #000, 0 -4px 0 #000, 3px 3px 0 #000, -3px 3px 0 #000,
                    3px -3px 0 #000, -3px -3px 0 #000, 0 10px 26px rgba(0,0,0,0.55); }
.cv { top: 1640px; }   /* dialogue captions: small movie-style subtitles, low, below the faces and the ring (user) */
.cv-p { background: none; padding: 0; max-width: 940px; }
.cv .w { font-weight: 600; font-size: 40px; margin: 0 5px; color: #fff;
         text-shadow: 0 0 3px rgba(0,0,0,0.95), 0 2px 4px rgba(0,0,0,0.9), 0 0 12px rgba(0,0,0,0.6); }
.cv .w.hot { color: #fff; }
.nv { position: absolute; inset: 0; background: #0f1d36; display: flex; flex-direction: column; align-items: center;
      justify-content: center; }
.nv-l { width: 560px; height: auto; }
.nv-q { margin-top: 70px; padding: 0 70px; text-align: center; font-weight: 800; font-size: 64px; line-height: 1.15; color: #fff; }
.nv-s { position: absolute; left: 0; right: 0; bottom: 250px; text-align: center; font-style: italic; font-weight: 500;
        font-size: 40px; color: rgba(255,255,255,0.85); }
"""


def build():
    cid = "v1912-ad3-pemeriksa-garang-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad3.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    S0 = {g["beat"]: g["src_in"] for g in segs["segments"]}
    src = lambda beat, t: T[beat] + (t - S0[beat])   # source time inside a piece -> output time

    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad3_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)

    # title, top centre, first 4 s only (script: no emoji, white with black outline)
    c.layers.append('<section id="ttl" class="clip" data-start="0.200" data-duration="3.800" data-track-index="7">'
                    '<div class="ttl" id="ttlb">Mak Dr. Nur datang<br>check klinik baru</div></section>')
    c.js.append('tl.fromTo("#ttlb", { y: -20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power2.out" }, 0.2);')
    c.js.append('tl.to("#ttlb", { opacity: 0, duration: 0.3 }, 3.7);')

    # sound: horror tension for laughs (original clip audio stays underneath)
    c.sfx("mk/heartbeat", T["wait"], 0.45, dur=T["dust"] - T["wait"] - 0.6)       # waiting -> she walks in
    c.sfx("mk/horror-impact", T["enter"] + 0.1, 0.5)                              # she pushes the glass door
    c.sfx("mk/horror-impact", T["dust"] + 0.15, 0.32)                             # each check louder than the last
    c.sfx("mk/horror-impact", T["knock"] + 0.1, 0.45)
    c.sfx("mk/horror-impact", T["level"] + 0.1, 0.58)
    c.sfx("click", src("level", 8.6), 0.55)                                       # spirit level touches the counter
    c.sfx("mk/horror-drum", T["sink"] + 0.05, 0.75)                               # flat on the floor
    # verdict: the clip opens in dead silence; cheerful bed comes in with the smile
    mus_at = src("verdict", 3.0)
    c.music("../assets/music/mixkit/mk_9.mp3", mus_at, A + END - mus_at, media_start=0.25, vol=0.2, fade=1.2)
    c.sfx("sparkle", src("ring", 10.1), 0.55)                                     # the wedding ring

    # dialogue captions (every spoken line)
    ws = [["Dia", src("wait", 1.40), src("wait", 1.65)], ["dah", src("wait", 1.65), src("wait", 1.90)],
          ["sampai.", src("wait", 1.90), src("wait", 3.0)],
          ["Siapa", src("verdict", 3.03), src("verdict", 3.22)], ["buat", src("verdict", 3.39), src("verdict", 3.47)],
          ["ni?", src("verdict", 3.52), src("verdict", 3.90)], ["Rumah", src("verdict", 3.90), src("verdict", 4.18)],
          ["mak", src("verdict", 4.18), src("verdict", 4.35)], ["pun", src("verdict", 4.35), src("verdict", 4.50)],
          ["nak", src("verdict", 4.56), src("verdict", 4.69)], ["buat", src("verdict", 4.69), src("verdict", 4.92)],
          ["macam", src("verdict", 4.92), src("verdict", 5.20)], ["ni.", src("verdict", 5.20), src("verdict", 5.39)],
          ["Dah", src("kahwin", 5.75), src("kahwin", 6.05)], ["kahwin", src("kahwin", 6.05), src("kahwin", 6.50)],
          ["belum?", src("kahwin", 6.50), src("kahwin", 7.00)],
          ["Alaa...", src("ring", 11.67), src("ring", 13.2)]]
    # movie-style subtitles: one whole sentence per line, appears at once, ends where the next line starts
    runs = ((0, 3), (3, 6), (6, 13), (13, 16), (16, 17))
    for i, (r0, r1) in enumerate(runs):
        st = ws[r0][1]
        nxt = ws[runs[i + 1][0]][1] if i + 1 < len(runs) else A
        en = min(nxt - 0.02, ws[r1 - 1][2] + 0.6)
        sid = c.uid("cv")
        c.layers.append(f'<section id="{sid}" class="clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="8">'
                        f'<div class="cv"><div class="cv-p"><span class="w">{k.esc(" ".join(w[0] for w in ws[r0:r1]))}</span></div></div></section>')

    # end card: navy, white logo (its own tagline is the script's 'Renovate like corporate, price like DIY'), line after 0.5 s
    c.layers.append(f'<section id="nv" class="clip" data-start="{A:.3f}" data-duration="{END:.3f}" data-track-index="8">'
                    f'<div class="nv" id="nvm"><img class="nv-l" id="nvl" src="{LOGO}" alt="Enoxin">'
                    f'<div class="nv-q" id="nvq">Lulus pemeriksaan<br>paling garang.</div></div></section>')
    c.js.append(f'tl.fromTo("#nvm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {A:.3f});')
    c.js.append(f'tl.fromTo("#nvl", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, {A + 0.1:.3f});')
    c.js.append(f'tl.fromTo("#nvq", {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {A + 0.6:.3f});')
    c.sfx("chime", A + 0.6, 0.4)

    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "19/12 iklan 3: Pemeriksa Paling Garang (draft)")


if __name__ == "__main__":
    build()
