"""19/12 commercial, story 8 - "Kerusi Paling Mahal" (Enoxin Originals; built from the user's brief).
Thai-style emotional ad: Mak Dr. Nur finds an old red plastic chair in the new clinic -> dissolve into the warung flashback
in the rain (Mak Som feeding student Nur) -> back to the clinic, Mak Som recognises the chair -> her punchline
("...lima lagi kerusi macam ni." beat "Nak semua sekali tak?") -> navy end card: the closing line, then the logo and
"WE BUILD MORE THAN SPACES."
Look: present day Natural Portrait (warm, clean) on the a-roll; the flashback is laid over it as its own video with the
canonical Film Memory treatment, faded in/out across the cut's dissolves. Movie-style subtitles, the clips' own sound.
usage: python3 -I build_ad8_1912.py   (needs prep_ad8.sh, then cut_ad8_1912.py: ad8_aroll.mp4, ad8_flash.mp4, segs_ad8.json)"""
import json
import subprocess
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 5.6
# canonical media-use recipes: Natural Portrait (a touch warmer for "premium, warm") and Film Memory (static base)
PRESENT = {"preset": "skin-soft", "intensity": 0.58,
           "adjust": {"highlights": -0.08, "shadows": 0.08, "temperature": 0.04, "vibrance": 0.02}, "details": {"vignette": 0.03}}
MEMORY = {"preset": "vintage-wash", "intensity": 0.6,
          "details": {"vignette": 0.12, "grain": 0.12, "grainSize": 0.2, "grainRoughness": 0.6}}

k.gen.CSS += r"""
/* ---------- 19/12 ad 8: Kerusi Paling Mahal ---------- */
@font-face { font-family: "Cormorant Garamond"; font-weight: 500; font-style: italic; src: url("../assets/fonts/cormorant-garamond-latin-500-italic.woff2") format("woff2"); }
.dl8 { position: absolute; left: 0; right: 0; top: 210px; text-align: center; font-family: "Cormorant Garamond", serif;
       font-style: italic; font-weight: 500; font-size: 76px; color: #fff6e6;
       text-shadow: 0 0 4px rgba(0,0,0,0.7), 0 3px 14px rgba(0,0,0,0.6); }
.cv { position: absolute; left: 50px; right: 50px; top: 1640px; display: flex; justify-content: center; }
.cv-p { display: inline-block; max-width: 960px; text-align: center; background: none; padding: 0; border-radius: 0; }
.cv .w { display: inline-block; font-weight: 600; font-size: 40px; line-height: 1.2; color: #fff;
         text-shadow: 0 0 3px rgba(0,0,0,0.95), 0 2px 4px rgba(0,0,0,0.9), 0 0 12px rgba(0,0,0,0.6); }
.nv { position: absolute; inset: 0; background: #0f1d36; }
.nv-m { position: absolute; left: 80px; right: 80px; top: 0; bottom: 0; display: flex; align-items: center; justify-content: center;
        text-align: center; font-family: "Cormorant Garamond", serif; font-style: italic; font-weight: 500; font-size: 64px;
        line-height: 1.25; color: #fff; }
.nv-b { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; }
.nv-l { width: 560px; height: auto; }
.nv-q { margin-top: 70px; text-align: center; font-weight: 800; font-size: 56px; letter-spacing: 0.06em; line-height: 1.2; color: #fff; }
"""


def build():
    cid = "v1912-ad8-kerusi-paling-mahal-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad8.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    S0 = {g["beat"]: g["src_in"] for g in segs["segments"]}
    src = lambda beat, t: T[beat] + (t - S0[beat])   # source time inside a piece -> output time
    X1, X2 = segs["dissolves"]

    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad8_aroll.mp4", [(0.0, A, 0.0)])
    # flashback over the a-roll, own grade; in/out across the cut's dissolves (same frames, so it stays in sync)
    fb0 = T["flash"]; fbd = T["klip3"] + X2 - fb0
    c.layers.append(f'<div class="cam" id="fbw"><video id="fbv" class="clip" src="{F}ad8_flash.mp4" muted playsinline '
                    f'data-start="{fb0:.3f}" data-duration="{fbd:.3f}" data-media-start="0.000" data-track-index="1"></video></div>')
    c.js.append(f'tl.fromTo("#fbw", {{ opacity: 0 }}, {{ opacity: 1, duration: {X1}, ease: "sine.inOut" }}, {fb0:.3f});')
    c.js.append(f'tl.to("#fbw", {{ opacity: 0, duration: {X2}, ease: "sine.inOut" }}, {T["klip3"]:.3f});')
    c.shade(0, A)

    # "Dulu..." as the memory opens
    d0 = fb0 + 0.5
    c.layers.append(f'<section id="dl" class="clip" data-start="{d0:.3f}" data-duration="3.000" data-track-index="7">'
                    f'<div class="dl8" id="dlb">Dulu...</div></section>')
    c.js.append(f'tl.fromTo("#dlb", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.8, ease: "sine.out" }}, {d0:.3f});')
    c.js.append(f'tl.to("#dlb", {{ opacity: 0, duration: 0.6 }}, {d0 + 2.4:.3f});')

    # dialogue (movie-style subtitles), checked against the clips' speech
    lines = [("Nur, klinik dah cantik macam ni.", src("klip1", 5.2), src("klip1", 7.55)),
             ("Kenapa simpan kerusi buruk ni?", src("klip1", 7.75), src("klip1", 9.3)),
             ("Makan dulu, Nur.", src("flash", 8.55), src("flash", 9.6)),
             ("Belajar rajin-rajin.", src("flash", 10.15), src("flash", 11.5)),
             ("Nanti dah jadi doktor, tolong ramai orang.", src("flash", 11.95), src("flash", 14.5)),
             ("Dulu Mak Som bagi Nur tempat belajar.", src("klip3", 5.0), src("klip3", 6.95)),
             ("Hari ni, Nur dah ada klinik sendiri.", src("klip3", 7.85), src("klip3", 9.75)),
             ("Nur, kat rumah Mak Som...", src("klip4a", 1.15), src("klip4a", 2.6)),
             ("...ada lima lagi kerusi macam ni.", src("klip4a", 2.65), src("klip4a", 5.45)),
             ("Nak semua sekali tak?", src("klip4b", 5.7), src("klip4b", 6.8))]
    for i, (txt, st, en) in enumerate(lines):
        nxt = lines[i + 1][1] if i + 1 < len(lines) else A
        en = min(en + 0.35, nxt - 0.02)
        sid = c.uid("cv")
        c.layers.append(f'<section id="{sid}" class="clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="8">'
                        f'<div class="cv"><div class="cv-p"><span class="w">{k.esc(txt)}</span></div></div></section>')

    # end card: the closing line first, then the logo (it carries 'Renovate like corporate, price like DIY') + campaign line
    c.layers.append(f'<section id="nv" class="clip" data-start="{A - 0.4:.3f}" data-duration="{END + 0.4:.3f}" data-track-index="8">'
                    f'<div class="nv" id="nvm"><div class="nv-m" id="nvt">Kadang-kadang,<br>yang paling murah menyimpan<br>kenangan yang paling mahal.</div>'
                    f'<div class="nv-b" id="nvb"><img class="nv-l" id="nvl" src="{LOGO}" alt="Enoxin">'
                    f'<div class="nv-q" id="nvq">WE BUILD<br>MORE THAN SPACES.</div></div></div></section>')
    c.js.append(f'tl.fromTo("#nvm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "sine.inOut" }}, {A - 0.4:.3f});')
    c.js.append(f'tl.fromTo("#nvt", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "sine.out" }}, {A + 0.1:.3f});')
    c.js.append(f'tl.to("#nvt", {{ opacity: 0, duration: 0.4 }}, {A + 2.4:.3f});')
    c.js.append(f'tl.fromTo("#nvb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, {A + 2.8:.3f});')
    c.js.append(f'tl.fromTo("#nvl", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "power2.out" }}, {A + 2.8:.3f});')
    c.js.append(f'tl.fromTo("#nvq", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {A + 3.3:.3f});')
    c.layers.append(f'<audio id="tail" src="{F}ad8_tail.m4a" data-start="{A:.3f}" data-duration="1.714" data-track-index="10" data-volume="1"></audio>')
    c.sfx("chime", A + 2.9, 0.35)

    path = f"/home/user/Hyperframes/compositions/{cid}.html"
    c.write(path, "19/12 iklan 8: Kerusi Paling Mahal (draft)")
    return path


if __name__ == "__main__":
    path = build()
    rel = path.replace("/home/user/Hyperframes/", "")
    for sel, g in (("#acam > video", PRESENT), ("#fbv", MEMORY)):
        subprocess.run(["npx", "hyperframes", "media-treatment", "--project", "/home/user/Hyperframes", "--file", rel,
                        "--selector", sel, "--grading", json.dumps(g), "--apply", "--json"], check=True,
                       stdout=subprocess.DEVNULL, cwd="/home/user/Hyperframes")
    print(path, "- grades applied (present: Natural Portrait warm, flashback: Film Memory)")
