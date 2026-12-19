"""19/12 commercial, story 6 - "Cari Kontraktor Sejati" (built from the user's script, Skrip_Cari_Kontraktor_Sejati.md).
A 90s dating game show: Dr. Nur at a heart button picks a contractor. Calon 1 answers by a 3-minute voice note (trapdoor),
Bos Lan says "Boleh!" to everything (trapdoor), Calon 3 holds the plan upside down (red X), Calon 4 brings a BQ and a CKAPS
plan - MATCH. Gold show logo, CALON name boxes, a WhatsApp-style voice-note timer, red X flashes on every buzzer, a pink
MATCH! heart, movie-style dialogue subtitles (C-CAP written CKAPS), game-show sound where the clips lack it.
usage: python3 -I build_ad6_1912.py   (needs prep_ad6.sh, then cut_ad6_1912.py: ad6_aroll.mp4, segs_ad6.json)"""
import json
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4
X_SVG = ('<svg viewBox="0 0 100 100"><path d="M18 18L82 82M82 18L18 82" stroke="#fff" stroke-width="26" stroke-linecap="round"/>'
         '<path d="M18 18L82 82M82 18L18 82" stroke="#ff2a2a" stroke-width="16" stroke-linecap="round"/></svg>')
HEART = ('<svg viewBox="0 0 100 90"><path d="M50 86C22 64 4 48 4 27 4 13 15 3 28 3c9 0 17 5 22 13C55 8 63 3 72 3c13 0 24 10 24 24 0 21-18 37-46 59z" '
         'fill="#ff3d8b" stroke="#fff" stroke-width="6"/><ellipse cx="28" cy="24" rx="9" ry="6" fill="#fff" opacity="0.55"/></svg>')
STAR = '<svg viewBox="0 0 40 40"><path d="M20 0C21.5 13 27 18.5 40 20 27 21.5 21.5 27 20 40 18.5 27 13 21.5 0 20 13 18.5 18.5 13 20 0z" fill="#fff6c8"/></svg>'
MIC = ('<svg viewBox="0 0 24 24"><rect x="8.5" y="2.5" width="7" height="12" rx="3.5" fill="#fff"/>'
       '<path d="M5.5 11.5a6.5 6.5 0 0013 0M12 18v3.5" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>')


def burst(n=16, r1=50, r2=40):
    import math
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append(f"{50 + r * math.cos(a):.2f},{50 + r * math.sin(a):.2f}")
    return (f'<svg viewBox="0 0 100 100"><polygon points="{" ".join(pts)}" fill="#e0247a" stroke="#ffd34d" stroke-width="1.6"/>'
            f'<circle cx="50" cy="50" r="33" fill="#5b1aa8" stroke="#ffd34d" stroke-width="1.2"/></svg>')


k.gen.CSS += r"""
/* ---------- 19/12 ad 6: Cari Kontraktor Sejati ---------- */
.lg6 { position: absolute; left: 0; right: 0; top: 850px; height: 600px; display: flex; align-items: center; justify-content: center; }
.lg6-bs { position: absolute; width: 760px; height: 760px; left: 160px; top: -80px; opacity: 0.95; }
.lg6-t { position: relative; display: grid; text-align: center; font-weight: 800; line-height: 0.98; letter-spacing: 0.01em; }
.lg6-t > div { grid-area: 1 / 1; }
.lg6-back { color: #2a0845; -webkit-text-stroke: 16px #2a0845; filter: drop-shadow(0 12px 0 #12021f) drop-shadow(0 18px 30px rgba(0,0,0,0.6)); }
.lg6-front { position: relative; z-index: 1; background: linear-gradient(180deg, #fff6c8 0%, #ffe27a 34%, #f5c22e 52%, #c98a0a 70%, #ffe27a 100%);
             -webkit-background-clip: text; background-clip: text; color: transparent; }
.lg6 .a { font-size: 84px; } .lg6 .b { font-size: 112px; } .lg6 .c { font-size: 150px; }
.lg6-s { position: absolute; width: 70px; height: 70px; }
.vn6 { position: absolute; right: 36px; top: 110px; display: flex; align-items: center; gap: 16px; padding: 14px 26px 14px 16px;
       border-radius: 60px; background: #1fa855; box-shadow: 0 8px 26px rgba(0,0,0,0.45); }
.vn6-m { width: 64px; height: 64px; border-radius: 50%; background: #128c4a; display: flex; align-items: center; justify-content: center; }
.vn6-m svg { width: 38px; height: 38px; }
.vn6-d { width: 16px; height: 16px; border-radius: 50%; background: #ff3b30; }
.vn6-w { display: flex; align-items: center; gap: 5px; height: 50px; }
.vn6-w i { display: block; width: 6px; height: 46px; border-radius: 3px; background: #eafff1; transform-origin: 50% 50%; }
.vn6-t { font-weight: 800; font-size: 46px; color: #fff; min-width: 108px; font-variant-numeric: tabular-nums; }
.nb6 { position: absolute; left: 48px; top: 1400px; }
.nb6-p { display: inline-block; padding: 12px 30px 10px; border-radius: 14px; background: #e0247a; border: 4px solid #ffd34d;
         font-weight: 800; font-size: 54px; letter-spacing: 0.06em; color: #fff; box-shadow: 0 10px 24px rgba(0,0,0,0.45); }
.nb6-p.g { background: linear-gradient(180deg, #ffe27a, #f5c22e 55%, #c98a0a); border-color: #fff; color: #1a1030; }
.nb6-s { margin-top: 10px; margin-left: 6px; font-weight: 800; font-size: 34px; color: #fff;
         text-shadow: 0 0 3px #000, 0 2px 6px rgba(0,0,0,0.9); }
.x6f { position: absolute; inset: 0; background: radial-gradient(ellipse at center, rgba(255,0,0,0.15) 30%, rgba(255,0,0,0.6) 100%); }
.x6 { position: absolute; left: 300px; top: 860px; width: 480px; height: 480px; filter: drop-shadow(0 12px 30px rgba(0,0,0,0.6)); }
.mt6 { position: absolute; left: 0; right: 0; top: 1130px; display: flex; align-items: center; justify-content: center; gap: 20px; }
.mt6-h { width: 170px; height: 153px; filter: drop-shadow(0 8px 20px rgba(0,0,0,0.5)); }
.mt6-t { font-weight: 800; font-size: 150px; color: #ff3d8b; letter-spacing: 0.02em;
         text-shadow: 0 0 2px #fff, 7px 0 0 #fff, -7px 0 0 #fff, 0 7px 0 #fff, 0 -7px 0 #fff, 5px 5px 0 #fff, -5px 5px 0 #fff,
                      5px -5px 0 #fff, -5px -5px 0 #fff, 0 16px 34px rgba(0,0,0,0.55); }
.cv { position: absolute; left: 50px; right: 50px; top: 1640px; display: flex; justify-content: center; }
.cv-p { display: inline-block; max-width: 960px; text-align: center; background: none; padding: 0; border-radius: 0; }
.cv .w { display: inline-block; font-weight: 600; font-size: 40px; line-height: 1.2; color: #fff;
         text-shadow: 0 0 3px rgba(0,0,0,0.95), 0 2px 4px rgba(0,0,0,0.9), 0 0 12px rgba(0,0,0,0.6); }
.nv { position: absolute; inset: 0; background: #0f1d36; display: flex; flex-direction: column; align-items: center;
      justify-content: center; }
.nv-l { width: 560px; height: auto; }
.nv-q { margin-top: 70px; padding: 0 70px; text-align: center; font-weight: 800; font-size: 64px; line-height: 1.15; color: #fff; }
"""

STARS = [(150, 40, 0.0), (850, 70, 0.35), (100, 470, 0.7), (900, 430, 0.2), (480, -10, 0.55)]


def logo(c, start, end):
    n = c.uid("lg")
    lines = '<div class="a">CARI</div><div class="b">KONTRAKTOR</div><div class="c">SEJATI</div>'
    stars = "".join(f'<div class="lg6-s" id="{n}s{i}" style="left:{x}px;top:{y}px">{STAR}</div>' for i, (x, y, _) in enumerate(STARS))
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                    f'<div class="lg6" id="{n}w"><div class="lg6-bs" id="{n}bs">{burst()}</div>'
                    f'<div class="lg6-t"><div class="lg6-back">{lines}</div><div class="lg6-front">{lines}</div></div>{stars}</div></section>')
    c.js.append(f'tl.fromTo("#{n}w", {{ scale: 0.2, rotation: -10, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.55, ease: "back.out(1.8)" }}, {start:.3f});')
    c.js.append(f'tl.fromTo("#{n}bs", {{ rotation: 0 }}, {{ rotation: 40, duration: {end - start:.3f}, ease: "none" }}, {start:.3f});')
    for i, (_, _, d) in enumerate(STARS):
        t0 = start + 0.4 + d
        c.js.append(f'tl.fromTo("#{n}s{i}", {{ scale: 0, rotation: 0, opacity: 0 }}, {{ keyframes: [{{ scale: 1.2, opacity: 1, rotation: 45, duration: 0.3 }}, '
                    f'{{ scale: 0.4, opacity: 0.6, rotation: 90, duration: 0.4 }}, {{ scale: 1.1, opacity: 1, rotation: 135, duration: 0.35 }}, '
                    f'{{ scale: 0, opacity: 0, rotation: 180, duration: 0.4 }}], ease: "sine.inOut" }}, {t0:.3f});')
    c.js.append(f'tl.to("#{n}w", {{ scale: 1.25, opacity: 0, duration: 0.3, ease: "power2.in" }}, {end - 0.3:.3f});')


def namebox(c, start, dur, label, sub=None, gold=False):
    n = c.uid("nb")
    s = f'<div class="nb6-s">{k.esc(sub)}</div>' if sub else ""
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                    f'<div class="nb6" id="{n}b"><div class="nb6-p{" g" if gold else ""}">{k.esc(label)}</div>{s}</div></section>')
    c.js.append(f'tl.fromTo("#{n}b", {{ x: -420 }}, {{ x: 0, duration: 0.35, ease: "back.out(1.4)" }}, {start:.3f});')
    c.js.append(f'tl.to("#{n}b", {{ x: -460, duration: 0.3, ease: "power2.in" }}, {start + dur - 0.3:.3f});')
    c.sfx("whoosh-short", start, 0.35)


def red_x(c, t):
    n = c.uid("rx")
    c.layers.append(f'<section id="{n}" class="clip" data-start="{t:.3f}" data-duration="1.100" data-track-index="7">'
                    f'<div class="x6f" id="{n}f"></div><div class="x6" id="{n}x">{X_SVG}</div></section>')
    c.js.append(f'tl.fromTo("#{n}x", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.14, ease: "power4.in" }}, {t:.3f});')
    c.js.append(f'tl.fromTo("#{n}f", {{ opacity: 0 }}, {{ keyframes: [{{ opacity: 1, duration: 0.1 }}, {{ opacity: 0.1, duration: 0.15 }}, '
                f'{{ opacity: 0.9, duration: 0.1 }}, {{ opacity: 0.1, duration: 0.15 }}, {{ opacity: 0.8, duration: 0.1 }}, {{ opacity: 0, duration: 0.3 }}], ease: "none" }}, {t:.3f});')
    c.js.append(f'tl.to("#{n}x", {{ keyframes: [{{ opacity: 0.25, duration: 0.12 }}, {{ opacity: 1, duration: 0.12 }}, {{ opacity: 0.25, duration: 0.12 }}, '
                f'{{ opacity: 1, duration: 0.12 }}], ease: "none" }}, {t + 0.25:.3f});')
    c.js.append(f'tl.to("#{n}x", {{ scale: 0.6, opacity: 0, duration: 0.2, ease: "power2.in" }}, {t + 0.9:.3f});')
    c.sfx("mk/gs-buzzer", t, 0.6)


def voice_note(c, start, end):
    """WhatsApp-style voice-note pill, top right, timer racing 0:01 -> 3:00."""
    n = c.uid("vn")
    bars = "".join(f'<i id="{n}b{i}"></i>' for i in range(9))
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                    f'<div class="vn6" id="{n}p"><div class="vn6-m">{MIC}</div><div class="vn6-d" id="{n}d"></div>'
                    f'<div class="vn6-w">{bars}</div><div class="vn6-t" id="{n}t">0:01</div></div></section>')
    c.js.append(f'tl.fromTo("#{n}p", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {start:.3f});')
    c.js.append(f'tl.to("#{n}d", {{ keyframes: [{{ opacity: 0.15, duration: 0.4 }}, {{ opacity: 1, duration: 0.4 }}], repeat: {int((end - start) / 0.8)}, ease: "none" }}, {start:.3f});')
    for i in range(9):
        hs = [0.25 + ((i * 37 + j * 53) % 70) / 100 for j in range(4)]
        kf = ", ".join(f"{{ scaleY: {h:.2f}, duration: 0.18 }}" for h in hs)
        c.js.append(f'tl.fromTo("#{n}b{i}", {{ scaleY: 0.3 }}, {{ keyframes: [{kf}], repeat: {int((end - start) / 0.72)}, ease: "sine.inOut" }}, {start + 0.02 * i:.3f});')
    c.js.append(f'const {n}c = {{ v: 1 }}; const {n}e = document.getElementById("{n}t");')
    c.js.append(f'tl.fromTo({n}c, {{ v: 1 }}, {{ v: 180, duration: {end - start - 0.4:.3f}, ease: "power2.in", onUpdate: () => {{ '
                f'const s = Math.round({n}c.v); {n}e.textContent = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); }} }}, {start + 0.2:.3f});')
    c.js.append(f'tl.to("#{n}p", {{ scale: 0.5, opacity: 0, duration: 0.2 }}, {end - 0.2:.3f});')


def build():
    cid = "v1912-ad6-cari-kontraktor-sejati-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad6.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    S0 = {g["beat"]: g["src_in"] for g in segs["segments"]}
    src = lambda beat, t: T[beat] + (t - S0[beat])   # source time inside a clip -> output time

    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad6_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)

    # show logo over the studio open
    logo(c, 0.2, 4.4)
    c.sfx("mk/gs-reveal", 0.2, 0.5)
    c.sfx("sparkle", 0.6, 0.45)

    # contestants
    namebox(c, src("m1", 4.6), 3.2, "CALON 1")
    namebox(c, src("m2", 0.2), 3.2, "CALON 2", sub="Bos Lan")
    namebox(c, src("m2", 8.25), 3.0, "CALON 3")
    namebox(c, src("m3", 0.6), 3.3, "CALON 4", sub="Enoxin.Fitout", gold=True)

    # Calon 1 answers by voice note - timer keeps going while Dr. Nur waits in the dark
    voice_note(c, src("m1", 6.1), src("m1", 12.2))
    c.sfx("notification", src("m1", 6.1), 0.35)
    c.music("../assets/sfx/mk/gs-wait.mp3", src("m1", 9.5), 2.75, media_start=2.0, vol=0.4, fade=0.3)   # waiting / ticking

    # buzzers
    red_x(c, src("m1", 12.23))
    c.sfx("whoosh-short", src("m1", 12.75), 0.5)                     # trapdoor drop
    for t in (2.6, 4.27, 6.3):
        c.sfx("mk/gs-ding", src("m2", t), 0.4)                       # every "Boleh!"
    red_x(c, src("m2", 6.98))
    c.sfx("whoosh-short", src("m2", 7.35), 0.5)
    red_x(c, src("m2", 13.1))                                        # upside-down plan

    # MATCH
    mt = src("m3", 8.1)
    c.layers.append(f'<section id="mt" class="clip" data-start="{mt:.3f}" data-duration="3.000" data-track-index="7">'
                    f'<div class="mt6" id="mtb"><div class="mt6-h" id="mth">{HEART}</div><div class="mt6-t">MATCH!</div></div></section>')
    c.js.append(f'tl.fromTo("#mtb", {{ scale: 0.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.2)" }}, {mt:.3f});')
    c.js.append(f'tl.to("#mth", {{ keyframes: [{{ scale: 1.25, duration: 0.16 }}, {{ scale: 1, duration: 0.24 }}], repeat: 5, ease: "sine.inOut" }}, {mt + 0.4:.3f});')
    c.js.append(f'tl.to("#mtb", {{ scale: 1.2, opacity: 0, duration: 0.3, ease: "power2.in" }}, {mt + 2.7:.3f});')
    c.sfx("mk/gs-win", mt, 0.6)
    c.sfx("mk/cheer", mt + 0.3, 0.45)
    c.music("../assets/sfx/mk/gs-happy.mp3", src("m3", 11.25), A + END - src("m3", 11.25), media_start=0.0, vol=0.22, fade=1.0)

    # dialogue (movie-style subtitles; C-CAP written CKAPS)
    lines = [("Selamat datang ke... Cari Kontraktor Sejati!", src("m1", 1.0), src("m1", 4.1)),
             ("Berapa lama boleh siap?", src("m1", 5.0), src("m1", 5.95)),
             ("Okey doktor, macam ni. Sebenarnya kan...", src("m1", 6.0), src("m1", 7.95)),
             ("Kalau ikut pengalaman saya...", src("m1", 8.0), src("m1", 9.3)),
             ("Boleh siap seminggu?", src("m2", 1.1), src("m2", 2.35)),
             ("Boleh!", src("m2", 2.55), src("m2", 3.1)),
             ("Ikut CKAPS?", src("m2", 3.35), src("m2", 4.1)),
             ("Boleh!", src("m2", 4.22), src("m2", 4.7)),
             ("Buat kolam renang dalam bilik rawatan?", src("m2", 4.78), src("m2", 6.2)),
             ("Boleh je, bos!", src("m2", 6.26), src("m2", 6.95)),
             ("Ni pintu ke tingkap ni, doktor?", src("m2", 9.85), src("m2", 11.85)),
             ("Berapa lama siap?", src("m3", 4.1), src("m3", 5.9)),
             ("Ikut jadual dalam ni.", src("m3", 6.0), src("m3", 6.9)),
             ("Pelan pun dah ikut CKAPS.", src("m3", 6.95), src("m3", 8.0)),
             ("Boleh je bos...", src("m3", 11.4), src("m3", 13.0))]
    for i, (txt, st, en) in enumerate(lines):
        nxt = lines[i + 1][1] if i + 1 < len(lines) else A
        en = min(en + 0.35, nxt - 0.02)
        sid = c.uid("cv")
        c.layers.append(f'<section id="{sid}" class="clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="8">'
                        f'<div class="cv"><div class="cv-p"><span class="w">{k.esc(txt)}</span></div></div></section>')

    # end card: navy, white logo (carries 'Renovate like corporate, price like DIY'), line after 0.5 s
    c.layers.append(f'<section id="nv" class="clip" data-start="{A:.3f}" data-duration="{END:.3f}" data-track-index="8">'
                    f'<div class="nv" id="nvm"><img class="nv-l" id="nvl" src="{LOGO}" alt="Enoxin">'
                    f'<div class="nv-q" id="nvq">Pilih kontraktor<br>macam pilih jodoh.</div></div></section>')
    c.js.append(f'tl.fromTo("#nvm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {A:.3f});')
    c.js.append(f'tl.fromTo("#nvl", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, {A + 0.1:.3f});')
    c.js.append(f'tl.fromTo("#nvq", {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {A + 0.6:.3f});')
    c.sfx("chime", A + 0.6, 0.4)

    path = f"/home/user/Hyperframes/compositions/{cid}.html"
    c.write(path, "19/12 iklan 6: Cari Kontraktor Sejati (draft)")
    return path


if __name__ == "__main__":
    print(build())
