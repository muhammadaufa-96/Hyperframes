"""19/12 commercial, story 7 - "Pinterest vs Bajet" (built from the user's script, Skrip_Pinterest_vs_Bajet.md).
Thai-ad comedy: every Pinterest photo Sofia swipes ages Aiman a few decades, the RM50,000 budget lands with thunder, the
contractor shows a 3D design within budget, Aiman turns young again - until "kolam renang atas bumbung" sends him white-haired
onto the plastic-wrapped sofa. "Rumah pertama" title, an "UMUR AIMAN" meter top right (28 -> 40 -> 55 -> 70, green back to
28, red 85 with a skull), a shaking red RM50,000, movie-style dialogue subtitles, sound only where the clips lack it.
usage: python3 -I build_ad7_1912.py   (needs prep_ad7.sh, then cut_ad7_1912.py: ad7_aroll.mp4, segs_ad7.json)"""
import json
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import kit1112 as k
from kit import LOGO

F = "../assets/footage/f1912/"
END = 3.4
HOUSE = ('<svg viewBox="0 0 24 24"><path d="M3 11.2L12 4l9 7.2" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round" '
         'stroke-linejoin="round"/><path d="M5.5 10v9.5h13V10" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linejoin="round"/>'
         '<path d="M12 17.6c-2.2-1.5-3.2-2.5-3.2-3.7 0-.9.7-1.6 1.6-1.6.7 0 1.2.4 1.6.9.4-.5.9-.9 1.6-.9.9 0 1.6.7 1.6 1.6 0 1.2-1 2.2-3.2 3.7z" fill="#ff7aa8"/></svg>')
SKULL = ('<svg viewBox="0 0 24 24"><path d="M12 2.5c-4.7 0-8 3.3-8 7.7 0 2.6 1.2 4.4 2.8 5.4V19c0 .8.6 1.4 1.4 1.4h7.6c.8 0 1.4-.6 1.4-1.4v-3.4'
         'c1.6-1 2.8-2.8 2.8-5.4 0-4.4-3.3-7.7-8-7.7z" fill="#fff"/><circle cx="8.7" cy="11" r="2.1" fill="#d61f1f"/>'
         '<circle cx="15.3" cy="11" r="2.1" fill="#d61f1f"/><path d="M12 13.6l-1.2 2.2h2.4z" fill="#d61f1f"/>'
         '<path d="M10 18v2.2M12 18v2.2M14 18v2.2" stroke="#d61f1f" stroke-width="1.1"/></svg>')

k.gen.CSS += r"""
/* ---------- 19/12 ad 7: Pinterest vs Bajet ---------- */
.rp7 { position: absolute; left: 0; right: 0; top: 96px; display: flex; justify-content: center; }
.rp7-p { display: inline-flex; align-items: center; gap: 16px; padding: 14px 34px 14px 24px; border-radius: 60px;
         background: rgba(255,255,255,0.94); color: #2b2b44; font-weight: 800; font-size: 56px;
         box-shadow: 0 10px 28px rgba(0,0,0,0.25); }
.rp7-p svg { width: 62px; height: 62px; color: #2b2b44; }
.um7 { position: absolute; right: 36px; top: 110px; width: 250px; padding: 14px 0 12px; border-radius: 22px; text-align: center;
       background: rgba(14,16,22,0.82); border: 4px solid #fff; box-shadow: 0 10px 26px rgba(0,0,0,0.4); }
.um7-l { font-weight: 800; font-size: 25px; letter-spacing: 0.12em; color: #f5c22e; }
.um7-n { display: flex; align-items: center; justify-content: center; gap: 10px; font-weight: 800; font-size: 104px; line-height: 1.02;
         color: #fff; font-variant-numeric: tabular-nums; }
.um7-n svg { width: 0; height: 74px; }
.bj7 { position: absolute; left: 0; right: 0; top: 1080px; text-align: center; }
.bj7-k { font-weight: 800; font-size: 56px; color: #fff; letter-spacing: 0.04em;
         text-shadow: 0 0 3px #000, 0 3px 8px rgba(0,0,0,0.9); }
.bj7-v { font-weight: 800; font-size: 150px; line-height: 1; color: #ff2a2a;
         text-shadow: 0 0 2px #fff, 7px 0 0 #fff, -7px 0 0 #fff, 0 7px 0 #fff, 0 -7px 0 #fff, 5px 5px 0 #fff, -5px 5px 0 #fff,
                      5px -5px 0 #fff, -5px -5px 0 #fff, 0 18px 40px rgba(0,0,0,0.55); }
.cv { position: absolute; left: 50px; right: 50px; top: 1640px; display: flex; justify-content: center; }
.cv-p { display: inline-block; max-width: 960px; text-align: center; background: none; padding: 0; border-radius: 0; }
.cv .w { display: inline-block; font-weight: 600; font-size: 40px; line-height: 1.2; color: #fff;
         text-shadow: 0 0 3px rgba(0,0,0,0.95), 0 2px 4px rgba(0,0,0,0.9), 0 0 12px rgba(0,0,0,0.6); }
.nv { position: absolute; inset: 0; background: #0f1d36; display: flex; flex-direction: column; align-items: center;
      justify-content: center; }
.nv-l { width: 560px; height: auto; }
.nv-q { margin-top: 70px; padding: 0 70px; text-align: center; font-weight: 800; font-size: 64px; line-height: 1.15; color: #fff; }
"""


def meter(c, start, end, v0, steps, color0="#fff", skull_at=None, blink=False, left=False):
    """'UMUR AIMAN' box top right. steps: (time, value, colour) - the number counts to value and turns colour, with a ting."""
    n = c.uid("um")
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                    f'<div class="um7" id="{n}b"{' style="left:36px;right:auto"' if left else ""}><div class="um7-l">UMUR AIMAN</div>'
                    f'<div class="um7-n" id="{n}nn"><span id="{n}n" style="color:{color0}">{v0}</span>'
                    f'<span id="{n}k" style="display:inline-flex">{SKULL if skull_at else ""}</span></div></div></section>')
    dx = -60 if left else 60
    c.js.append(f'tl.fromTo("#{n}b", {{ x: {dx}, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }}, {start:.3f});')
    c.js.append(f'const {n}e = document.getElementById("{n}n");')
    prev = v0
    for i, (t, v, col, dur) in enumerate(steps):
        c.js.append(f'const {n}c{i} = {{ v: {prev} }};')
        c.js.append(f'tl.fromTo({n}c{i}, {{ v: {prev} }}, {{ v: {v}, duration: {dur:.2f}, ease: "power1.inOut", '
                    f'onUpdate: () => {{ {n}e.textContent = Math.round({n}c{i}.v); }} }}, {t:.3f});')
        c.js.append(f'tl.set("#{n}n", {{ color: "{col}" }}, {t:.3f});')
        c.js.append(f'tl.fromTo("#{n}nn", {{ scale: 1.35 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {t + dur:.3f});')
        c.js.append(f'tl.set("#{n}b", {{ borderColor: "{col}" }}, {t:.3f});')
        prev = v
    if skull_at:
        c.js.append(f'tl.fromTo("#{n}k svg", {{ width: 0 }}, {{ width: 74, duration: 0.2, ease: "back.out(2)" }}, {skull_at:.3f});')
    if blink:
        t0 = steps[-1][0] + steps[-1][3]
        c.js.append(f'tl.to("#{n}b", {{ keyframes: [{{ opacity: 0.35, duration: 0.18 }}, {{ opacity: 1, duration: 0.18 }}], repeat: {int((end - t0 - 0.3) / 0.36)}, ease: "none" }}, {t0:.3f});')
    c.js.append(f'tl.to("#{n}b", {{ x: {dx}, opacity: 0, duration: 0.25 }}, {end - 0.25:.3f});')


def build():
    cid = "v1912-ad7-pinterest-vs-bajet-enoxin"
    segs = json.load(open("/home/user/Hyperframes/f1912/edit/segs_ad7.json"))
    A = segs["duration"]
    T = {g["beat"]: g["out_in"] for g in segs["segments"]}
    S0 = {g["beat"]: g["src_in"] for g in segs["segments"]}
    src = lambda beat, t: T[beat] + (t - S0[beat])   # source time inside a clip -> output time

    c = k.V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + "ad7_aroll.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)

    # "Rumah pertama" (house icon in place of the script's emoji)
    c.layers.append('<section id="rp" class="clip" data-start="0.200" data-duration="2.800" data-track-index="7">'
                    f'<div class="rp7"><div class="rp7-p" id="rpb">{HOUSE}<span>Rumah pertama</span></div></div></section>')
    c.js.append('tl.fromTo("#rpb", { y: -40, scale: 0.6, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2)" }, 0.2);')
    c.js.append('tl.to("#rpb", { y: -30, opacity: 0, duration: 0.25 }, 2.75);')
    c.sfx("pop", 0.25, 0.4)

    # Aiman ages with every swipe: phone shots at 3 / 6 / 9, his reaction at 4 / 7 / 10 (hair whiter each time)
    ting = [src("p1", 4.5), src("p1", 7.3), src("p1", 10.1)]
    meter(c, src("p1", 3.9), T["p2"], 28,
          [(ting[0], 40, "#ffd34d", 0.35), (ting[1], 55, "#ff9a3d", 0.35), (ting[2], 70, "#ff3b3b", 0.35)])
    for t in (3.0, 6.0, 9.0):
        c.sfx("whoosh-short", src("p1", t), 0.3)                     # phone swipe
    for t in ting:
        c.sfx("ping", t, 0.55)                                        # "ting" - another streak of white

    # the budget (thunder; the clip's window already flashes)
    bj = src("p2", 2.0)
    c.layers.append(f'<section id="bj" class="clip" data-start="{bj:.3f}" data-duration="{src("p2", 4.9) - bj:.3f}" data-track-index="7">'
                    f'<div class="bj7" id="bjb"><div class="bj7-k">BAJET</div><div class="bj7-v">RM50,000</div></div></section>')
    c.js.append(f'tl.fromTo("#bjb", {{ scale: 1.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: "power4.in" }}, {bj:.3f});')
    c.js.append(f'tl.to("#bjb", {{ keyframes: [{{ x: -12, rotation: -1.5 }}, {{ x: 10, rotation: 1.2 }}, {{ x: -7, rotation: -0.8 }}, {{ x: 5, rotation: 0.5 }}, '
                f'{{ x: 0, rotation: 0 }}], duration: 0.4, ease: "none", repeat: 4, repeatDelay: 0.12 }}, {bj + 0.2:.3f});')
    c.sfx("impact-bass-2", bj, 0.5)
    c.sfx("mk/thunder", src("p2", 3.3), 0.5, dur=3.0)
    c.sfx("mk/doorbell", src("p2", 5.05), 0.5, dur=2.2)
    # warm, hopeful music from the contractor's design until Sofia asks for the rooftop pool - then it stops dead
    mu0 = src("p2", 8.17); stop = src("p3", 9.45)
    c.music("../assets/music/mixkit/mk_9.mp3", mu0, stop - mu0, media_start=0.25, vol=0.18, fade=0.1)

    # young again (green back to 28), then the relapse (red 85 + skull, blinking)
    yg = src("p3", 2.0)
    meter(c, src("p3", 0.2), src("p3", 5.4), 70, [(yg, 28, "#35d07f", 1.3)], color0="#ff3b3b")
    c.sfx("mk/magic-whoosh", yg - 0.1, 0.55)
    c.sfx("sparkle", yg + 0.6, 0.4)
    wt = src("p3", 9.5)
    meter(c, wt - 0.3, A, 28, [(wt, 85, "#ff3b3b", 0.45)], color0="#35d07f", skull_at=wt + 0.45, blink=True,
          left=True)   # top left here: his hair turning white is the gag, top right
    c.sfx("mk/gs-ding", wt, 0.75)                                     # loud "ting"
    c.sfx("mk/whistle-fall", src("p3", 11.2), 0.45)                   # topples onto the sofa (clip has the plastic crash)

    # dialogue (movie-style subtitles)
    lines = [("Abang, saya dah save sikit idea!", src("p1", 0.6), src("p1", 2.95)),
             ("Dapur macam ni...", src("p1", 3.1), src("p1", 4.7)),
             ("Bilik air macam resort Bali...", src("p1", 6.2), src("p1", 8.4)),
             ("Siling ada candelier macam Paris!", src("p1", 9.0), src("p1", 11.2)),
             ("Bajet kita berapa, bang?", src("p2", 0.4), src("p2", 1.75)),
             ("Lima puluh... ribu...", src("p2", 2.0), src("p2", 4.4)),
             ("Ni design ikut bajet lima puluh ribu.", src("p2", 8.4), src("p2", 10.6)),
             ("Abang... kolam renang atas bumbung, boleh?", src("p3", 6.2), src("p3", 9.8))]
    for i, (txt, st, en) in enumerate(lines):
        nxt = lines[i + 1][1] if i + 1 < len(lines) else A
        en = min(en + 0.35, nxt - 0.02)
        sid = c.uid("cv")
        c.layers.append(f'<section id="{sid}" class="clip" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="8">'
                        f'<div class="cv"><div class="cv-p"><span class="w">{k.esc(txt)}</span></div></div></section>')

    # end card: navy, white logo (carries 'Renovate like corporate, price like DIY'), line after 0.5 s
    c.layers.append(f'<section id="nv" class="clip" data-start="{A:.3f}" data-duration="{END:.3f}" data-track-index="8">'
                    f'<div class="nv" id="nvm"><img class="nv-l" id="nvl" src="{LOGO}" alt="Enoxin">'
                    f'<div class="nv-q" id="nvq">Design macam Pinterest.<br>Harga ikut bajet.</div></div></section>')
    c.js.append(f'tl.fromTo("#nvm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {A:.3f});')
    c.js.append(f'tl.fromTo("#nvl", {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power2.out" }}, {A + 0.1:.3f});')
    c.js.append(f'tl.fromTo("#nvq", {{ y: 24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {A + 0.6:.3f});')
    c.sfx("chime", A + 0.6, 0.4)

    path = f"/home/user/Hyperframes/compositions/{cid}.html"
    c.write(path, "19/12 iklan 7: Pinterest vs Bajet (draft)")
    return path


if __name__ == "__main__":
    print(build())
