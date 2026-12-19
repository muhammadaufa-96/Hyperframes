"""19/12 commercial, story 5 - "Cantik Luar Je" (built from the user's script, Skrip_Cantik_Luar_Je.md).
Thai-ad comedy (Watsons formula): every failed CKAPS point breaks the gold "luxury" clinic a bit more and shrinks Bos Lan,
until he is palm-sized and hides in a paint tin. Flash-forward hook (the corridor wall cracking, "Klinik RM200k. Kena pecah
balik.") rewinds on a VHS tape effect to "3 minggu sebelum...", then klip 1-3 with hard cuts. A checklist in the top-left
collects a red cross per failure, then all green ticks on the rebuild. Movie-style dialogue subtitles (C-CAP written CKAPS).
usage: python3 -I build_ad5_1912.py   (needs prep_ad5.sh, then cut_ad5_1912.py: ad5_aroll.mp4, ad5_rewind.mp4, segs_ad5.json)"""
import json
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4
X_SVG = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="3.6" stroke-linecap="round"/></svg>'
V_SVG = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="currentColor" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# canonical media-use "VHS Playback" recipe, applied to the rewind overlay only
VHS = {"intensity": 1, "adjust": {"contrast": -0.04, "saturation": -0.08},
       "details": {"grain": 0.16, "grainSize": 0.12, "grainRoughness": 0.72},
       "effects": {"tapeDamage": 0.82, "tapeTracking": 0.85, "tapeNoise": 0.3, "tapeSpeed": 0.5, "chromaBleed": 0.5,
                   "chromaticAberration": 0.18, "chromaticAngle": 0, "scanlines": 0.35, "scanlineCount": 0.17, "scanlineSoftness": 1,
                   "digitalGlitch": 0.32, "digitalGlitchColorSplit": 0, "digitalGlitchLineTear": 0.08, "digitalGlitchPixelate": 0,
                   "digitalGlitchBlockAmount": 0, "digitalGlitchBlockDisplacement": 0, "digitalGlitchBlockOpacity": 0,
                   "digitalGlitchSpeed": 0.5}}

k.gen.CSS += r"""
/* ---------- 19/12 ad 5: Cantik Luar Je ---------- */
.hk5 { position: absolute; left: 40px; right: 40px; top: 780px; text-align: center; font-weight: 800; font-size: 92px;
       line-height: 1.08; color: #fff; white-space: nowrap;
       text-shadow: 0 0 3px #000, 6px 0 0 #000, -6px 0 0 #000, 0 6px 0 #000, 0 -6px 0 #000, 5px 5px 0 #000, -5px 5px 0 #000,
                    5px -5px 0 #000, -5px -5px 0 #000, 0 16px 40px rgba(0,0,0,0.6); }
.tw5 { position: absolute; left: 0; right: 0; bottom: 300px; text-align: center; font-family: "Share Tech Mono", monospace;
       font-size: 48px; letter-spacing: 0.04em; color: #fff; text-shadow: 0 0 6px rgba(0,0,0,0.9), 0 2px 4px #000; }
.gd5 { position: absolute; left: 40px; right: 40px; top: 210px; text-align: center; font-weight: 800; font-size: 74px;
       line-height: 1.1; background: linear-gradient(100deg, #b8860b 0%, #f9e27a 30%, #fff6c8 45%, #f5c22e 60%, #a8770a 100%);
       background-size: 250% 100%; -webkit-background-clip: text; background-clip: text; color: transparent;
       filter: drop-shadow(0 3px 0 #3a2a00) drop-shadow(0 10px 22px rgba(0,0,0,0.55)); }
.ck5 { position: absolute; left: 34px; top: 120px; background: rgba(14,16,20,0.78); border-radius: 18px; padding: 16px 22px 14px;
       min-width: 390px; }
.ck5-h { font-weight: 800; font-size: 26px; letter-spacing: 0.14em; color: #f5c22e; margin-bottom: 8px; }
.ck5-r { display: flex; align-items: center; gap: 14px; font-weight: 600; font-size: 34px; line-height: 1.5; color: #fff; height: 0; overflow: hidden; }
.ck5-r .ic { width: 38px; height: 38px; flex: none; }
.ck5-r .ic.x { color: #ff3b3b; } .ck5-r .ic.v { color: #35d07f; }
.cv { position: absolute; left: 50px; right: 50px; top: 1640px; display: flex; justify-content: center; }
.cv-p { display: inline-block; max-width: 960px; text-align: center; background: none; padding: 0; border-radius: 0; }
.cv .w { display: inline-block; font-weight: 600; font-size: 40px; line-height: 1.2; color: #fff;
         text-shadow: 0 0 3px rgba(0,0,0,0.95), 0 2px 4px rgba(0,0,0,0.9), 0 0 12px rgba(0,0,0,0.6); }
.nv { position: absolute; inset: 0; background: #0f1d36; display: flex; flex-direction: column; align-items: center;
      justify-content: center; }
.nv-l { width: 560px; height: auto; }
.nv-q { margin-top: 70px; padding: 0 70px; text-align: center; font-weight: 800; font-size: 64px; line-height: 1.15; color: #fff; }
"""

ITEMS = ["Laluan 1200 mm", "Lebar pintu", "Toilet pesakit", "Paip outlet sinki"]


def checklist(c, start, end, marks, ok):
    """Top-left CKAPS checklist; row i (and its mark) appears at marks[i]. ok=True -> green ticks."""
    n = c.uid("ck")
    rows = "".join(f'<div class="ck5-r" id="{n}r{i}"><span class="ic {"v" if ok else "x"}" id="{n}i{i}">{V_SVG if ok else X_SVG}</span>'
                   f'<span>{k.esc(t)}</span></div>' for i, t in enumerate(ITEMS))
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                    f'<div class="ck5" id="{n}b"><div class="ck5-h">SEMAK CKAPS</div>{rows}</div></section>')
    c.js.append(f'tl.fromTo("#{n}b", {{ x: -30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power2.out" }}, {start:.3f});')
    for i, t in enumerate(marks):
        c.js.append(f'tl.fromTo("#{n}r{i}", {{ height: 0, opacity: 0 }}, {{ height: 51, opacity: 1, duration: 0.22, ease: "power2.out" }}, {t - 0.25:.3f});')
        c.js.append(f'tl.fromTo("#{n}i{i}", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)" }}, {t:.3f});')
    c.js.append(f'tl.to("#{n}b", {{ opacity: 0, duration: 0.25 }}, {end - 0.25:.3f});')


def build():
    cid = "v1912-ad5-cantik-luar-je-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad5.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    S0 = {g["beat"]: g["src_in"] for g in segs["segments"]}
    src = lambda beat, t: T[beat] + (t - S0[beat])   # source time inside a piece -> output time

    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad5_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)
    # hook: slow push 105% -> 115% on the cracking wall (script), back to 100% at the rewind
    c.js.append('tl.fromTo("#acam", { scale: 1.05 }, { scale: 1.15, duration: 2.0, ease: "none" }, 0);')
    c.js.append(f'tl.set("#acam", {{ scale: 1 }}, {T["rewind"]:.3f});')
    # rewind: the reversed 2x shot again, on top, with the canonical VHS Playback treatment
    c.layers.append(f'<div class="cam" id="rww"><video id="rwv" class="clip" src="{F}ad5_rewind.mp4" muted playsinline '
                    f'data-start="{T["rewind"]:.3f}" data-duration="1.000" data-media-start="0.000" data-track-index="1"></video></div>')
    c.js.append(f'tl.to("#rww", {{ keyframes: [{{ x: -10 }}, {{ x: 8 }}, {{ x: -5 }}, {{ x: 6 }}, {{ x: 0 }}], duration: 1.0, ease: "none" }}, {T["rewind"]:.3f});')

    # hook text
    c.layers.append('<section id="hk" class="clip" data-start="0.150" data-duration="1.850" data-track-index="7">'
                    '<div class="hk5" id="hkb">Klinik RM200k.<br>Kena pecah balik.</div></section>')
    c.js.append('tl.fromTo("#hkb", { scale: 1.8, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.2, ease: "power4.in" }, 0.15);')
    c.js.append('tl.to("#hkb", { keyframes: [{ x: -12 }, { x: 10 }, { x: -5 }, { x: 0 }], duration: 0.25, ease: "none" }, 0.35);')
    c.layers.append(f'<section id="tw" class="clip" data-start="{T["rewind"]:.3f}" data-duration="1.000" data-track-index="7">'
                    f'<div class="tw5" id="twb">&#9664;&#9664; 3 minggu sebelum...</div></section>')
    c.js.append(f'tl.fromTo("#twb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {T["rewind"]:.3f});')
    # gold title on the luxury clinic
    lx = T["lux"]
    c.layers.append(f'<section id="gd" class="clip" data-start="{lx + 0.1:.3f}" data-duration="3.900" data-track-index="7">'
                    f'<div class="gd5" id="gdb">Klinik siap.<br>Cantik. Murah.</div></section>')
    c.js.append(f'tl.fromTo("#gdb", {{ y: -18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power2.out" }}, {lx + 0.1:.3f});')
    c.js.append(f'tl.fromTo("#gdb", {{ backgroundPosition: "100% 0%" }}, {{ backgroundPosition: "0% 0%", duration: 1.6, ease: "sine.inOut" }}, {lx + 0.4:.3f});')
    c.js.append(f'tl.to("#gdb", {{ opacity: 0, duration: 0.3 }}, {lx + 3.7:.3f});')

    # checklist: red cross per failure (klip 2), then all green on the rebuild (klip 3)
    fails = [src("corridor", 1.2), src("doorw", 6.3), src("toilet", 8.6), src("sink", 11.0)]
    checklist(c, T["corridor"], T["ruin"], fails, ok=False)
    rb = T["rebuilt"]
    checklist(c, rb + 0.2, rb + 3.4, [rb + 0.55 + 0.25 * i for i in range(4)], ok=True)

    # sound (the clips' own audio stays: dialogue, luxury music, cracks, water)
    c.sfx("impact-bass-2", 0.15, 0.7)                                           # hook boom
    c.sfx("mk/tape-rewind", T["rewind"] - 0.05, 0.6)                            # rewind
    c.sfx("sparkle", src("lux", 3.5), 0.5)                                      # gold tooth ting
    for t in fails:
        c.sfx("impact-bass-1", t - 0.05, 0.45)                                  # each failure: deep "dum"
    c.sfx("mk/whistle-fall", T["short"] + 0.05, 0.5)                            # Bos Lan shrinks
    c.sfx("mk/whistle-fall", T["tin"] + 0.05, 0.5)                              # palm-sized now
    c.sfx("pop", src("tin", 14.0), 0.55)                                        # plop into the tin
    c.sfx("click", src("peek", 13.0), 0.6)                                      # lid "tok"
    c.sfx("sparkle", src("peek", 10.6), 0.45)                                   # tiny gold tooth
    c.music("../assets/music/mixkit/mk_9.mp3", rb, A + END - rb, media_start=0.25, vol=0.2, fade=1.2)

    # dialogue (movie-style subtitles; C-CAP written CKAPS)
    lines = [("Cantik kan, doktor?", src("lux", 1.5), src("lux", 2.95)),
             ("Murah lagi!", src("lux", 3.2), src("lux", 4.2)),
             ("Saya check dulu ikut CKAPS, ya.", src("enter", 8.2), src("enter", 9.7)),
             ("Laluan tak cukup 1200.", src("corridor", 0.05), src("corridor", 1.9)),
             ("Lebar pintu tak cukup.", src("doorw", 5.5), src("doorw", 6.5)),
             ("Toilet pesakit takde grab bar. Pintu kecik.", src("doorw", 7.0), src("toilet", 9.3)),
             ("Paip outlet guna flexible. Tak ikut CKAPS.", src("toilet", 9.3), src("sink", 11.3)),
             ("Kita buat betul, dari pelan.", src("ruin", 2.6), src("ruin", 4.3))]
    for i, (txt, st, en) in enumerate(lines):
        nxt = lines[i + 1][1] if i + 1 < len(lines) else A
        en = min(en + 0.4, nxt - 0.02)
        sid = c.uid("cv")
        c.layers.append(f'<section id="{sid}" class="clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="8">'
                        f'<div class="cv"><div class="cv-p"><span class="w">{k.esc(txt)}</span></div></div></section>')

    # end card: navy, white logo (carries 'Renovate like corporate, price like DIY'), line after 0.5 s
    c.layers.append(f'<section id="nv" class="clip" data-start="{A:.3f}" data-duration="{END:.3f}" data-track-index="8">'
                    f'<div class="nv" id="nvm"><img class="nv-l" id="nvl" src="{LOGO}" alt="Enoxin">'
                    f'<div class="nv-q" id="nvq">Cantik luar je<br>tak cukup.</div></div></section>')
    c.js.append(f'tl.fromTo("#nvm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {A:.3f});')
    c.js.append(f'tl.fromTo("#nvl", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, {A + 0.1:.3f});')
    c.js.append(f'tl.fromTo("#nvq", {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {A + 0.6:.3f});')
    c.sfx("chime", A + 0.6, 0.4)

    path = f"/home/user/Hyperframes/compositions/{cid}.html"
    c.write(path, "19/12 iklan 5: Cantik Luar Je (draft)")
    return path


if __name__ == "__main__":
    import subprocess
    path = build()
    # canonical treatment on the rewind overlay (writes data-color-grading); re-applied on every rebuild
    subprocess.run(["npx", "hyperframes", "media-treatment", "--project", "/home/user/Hyperframes",
                    "--file", path.replace("/home/user/Hyperframes/", ""), "--selector", "#rwv",
                    "--grading", json.dumps(VHS), "--apply", "--json"], check=True, stdout=subprocess.DEVNULL,
                   cwd="/home/user/Hyperframes")
    print("VHS treatment applied to #rwv")
