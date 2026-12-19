"""19/12 commercial, story 4 - "Janji Pukul 9" (built from the user's script, Skrip_Janji_Pukul_9.md).
K-drama romance parody told like a Thai ad: rainy night, Dr. Nur waits; flashback of a batik man "Esok saya datang. Janji."
-> no answer -> morning knock, backlit hero at the door, the watch at 9:00 "Saya kata pukul 9, kan?" -> twist: the batik man
was Bos Lan running off with the deposit -> work starts with Enoxin; she pulls the blind down on Bos Lan -> navy end card.
Per the script: hard cuts, drama title in thin serif for 4 s, red "Kontraktor lama." slam on the twist, movie-style dialogue
subtitles (none over the watch), original audio kept with a record scratch / ting / tick / blind added, comedy bed after the twist.
usage: python3 -I build_ad4_1912.py   (needs prep_ad4.sh, then cut_ad4_1912.py: ad4_aroll.mp4, segs_ad4.json)"""
import json
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4

k.gen.CSS += r"""
/* ---------- 19/12 ad 4: Janji Pukul 9 ---------- */
@font-face { font-family: "Cormorant Garamond"; font-weight: 500; font-style: italic; src: url("../assets/fonts/cormorant-garamond-latin-500-italic.woff2") format("woff2"); }
.dr { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; font-family: "Cormorant Garamond", serif;
      font-style: italic; font-weight: 500; font-size: 84px; letter-spacing: 0.01em; color: #fff;
      text-shadow: 0 2px 10px rgba(0,0,0,0.7), 0 0 30px rgba(0,0,0,0.45); }
.kl { position: absolute; left: 0; right: 0; top: 1060px; text-align: center; font-weight: 800; font-size: 96px; line-height: 1;
      color: #ff3030; text-transform: none;
      text-shadow: 0 0 2px #000, 5px 0 0 #fff, -5px 0 0 #fff, 0 5px 0 #fff, 0 -5px 0 #fff, 4px 4px 0 #fff, -4px 4px 0 #fff,
                   4px -4px 0 #fff, -4px -4px 0 #fff, 0 14px 34px rgba(0,0,0,0.6); }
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
    cid = "v1912-ad4-janji-pukul-9-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad4.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    S0 = {g["beat"]: g["src_in"] for g in segs["segments"]}
    src = lambda beat, t: T[beat] + (t - S0[beat])   # source time inside a piece -> output time

    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad4_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)

    # drama title, top centre, first 4 s (thin serif)
    c.layers.append('<section id="ttl" class="clip" data-start="0.300" data-duration="3.700" data-track-index="7">'
                    '<div class="dr" id="ttlb">Dia janji nak datang...</div></section>')
    c.js.append('tl.fromTo("#ttlb", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.9, ease: "power1.out" }, 0.3);')
    c.js.append('tl.to("#ttlb", { opacity: 0, duration: 0.5 }, 3.5);')

    # twist: red "Kontraktor lama." slams in as Bos Lan turns round (centre, over his shirt, below his face)
    tw = src("twist", 1.0)
    c.layers.append(f'<section id="kl" class="clip" data-start="{tw:.3f}" data-duration="3.000" data-track-index="7">'
                    f'<div class="kl" id="klb">Kontraktor lama.</div></section>')
    c.js.append(f'tl.fromTo("#klb", {{ scale: 1.9, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "power4.in" }}, {tw:.3f});')
    c.js.append(f'tl.to("#klb", {{ keyframes: [{{ x: -14 }}, {{ x: 12 }}, {{ x: -6 }}, {{ x: 0 }}], duration: 0.25, ease: "none" }}, {tw + 0.22:.3f});')
    c.js.append(f'tl.to("#klb", {{ opacity: 0, duration: 0.25 }}, {tw + 2.75:.3f});')

    # sound (original clip audio stays underneath: rain, piano, ringing, knock, romance)
    c.sfx("click", src("watch", 9.85), 0.5)                                      # watch tick
    c.sfx("mk/record-scratch", T["twist"] + 0.0, 0.7)                           # romance cut off
    c.sfx("impact-bass-1", tw + 0.2, 0.5)                                       # the red slam
    c.sfx("sparkle", src("twist", 1.25), 0.55)                                  # the gold tooth "ting"
    c.sfx("whoosh-short", src("blind", 12.75), 0.6)                             # blind pulled down
    mus_at = T["twist"] + 0.5
    c.music("../assets/music/mixkit/mk_9.mp3", mus_at, A + END - mus_at, media_start=0.25, vol=0.2, fade=1.2)

    # dialogue (movie-style subtitles; nothing over the watch close-up)
    ws = [["Esok saya datang.", src("flash", 5.2), src("flash", 6.2)],
          ["Janji.", src("flash", 7.15), src("flash", 7.7)],
          ["Awak... betul-betul datang.", src("door", 6.7), src("door", 9.05)],
          ["Saya kata pukul 9, kan?", src("watch", 10.45), src("watch", 11.8)]]
    # movie-style subtitles: one whole sentence per line, appears at once, ends where the next line starts
    runs = ((0, 1), (1, 2), (2, 3), (3, 4))
    for i, (r0, r1) in enumerate(runs):
        st = ws[r0][1]
        nxt = ws[runs[i + 1][0]][1] if i + 1 < len(runs) else A
        en = min(nxt - 0.02, ws[r1 - 1][2] + 0.6, src("door", 9.6) if r0 == 2 else 1e9)   # gone before the watch
        sid = c.uid("cv")
        c.layers.append(f'<section id="{sid}" class="clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="8">'
                        f'<div class="cv"><div class="cv-p"><span class="w">{k.esc(" ".join(w[0] for w in ws[r0:r1]))}</span></div></div></section>')

    # end card: navy, white logo (its own tagline is the script's 'Renovate like corporate, price like DIY'), line after 0.5 s
    c.layers.append(f'<section id="nv" class="clip" data-start="{A:.3f}" data-duration="{END:.3f}" data-track-index="8">'
                    f'<div class="nv" id="nvm"><img class="nv-l" id="nvl" src="{LOGO}" alt="Enoxin">'
                    f'<div class="nv-q" id="nvq">Kontraktor yang datang<br>bila janji.</div></div></section>')
    c.js.append(f'tl.fromTo("#nvm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {A:.3f});')
    c.js.append(f'tl.fromTo("#nvl", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, {A + 0.1:.3f});')
    c.js.append(f'tl.fromTo("#nvq", {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {A + 0.6:.3f});')
    c.sfx("chime", A + 0.6, 0.4)

    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", "19/12 iklan 4: Janji Pukul 9 (draft)")


if __name__ == "__main__":
    build()
