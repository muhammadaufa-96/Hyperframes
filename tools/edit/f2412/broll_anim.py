"""24/12: animated b-roll for the two Brek-Laju makeover videos.
k four weeks closed, ringgit notes fly off, loss is 'puluhan ribu' · c panels ship China -> Seri Permaisuri · v 3D design wipes to the real wall
m red panels drop in one by one, then the real wall.   usage: python3 broll_anim.py [k c v m]"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import broll_anim as b
from broll_anim import B, pill, DEFS, gen
A = "../assets/footage/f2412/"
gen.CSS += """.br2 { background: radial-gradient(circle at 50% 38%, #6e1713 0%, #35100e 60%, #1c0a09 100%); }
.ph { position: absolute; overflow: hidden; } .ph img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }"""


def fin(c, x, t):
    c.layers = [l.replace('class="br"', 'class="br br2"') for l in c.layers]
    if B.HOST:
        B.HOST(c, x); return
    c.write(f"{b.OUT}v2412-br-{x}.html", t)


def k(T=6.0):
    c = B("v2412-br-k", T); g = ""
    for w in range(4):
        y = 540 + w * 122
        g += f'<g id="w{w}"><text x="120" y="{y + 66}" font-size="34">Minggu {w + 1}</text>' + "".join(f'<rect x="{318 + d * 94}" y="{y}" width="82" height="100" rx="12" fill="#f6f2e6"/><rect x="{318 + d * 94}" y="{y}" width="82" height="24" rx="8" fill="#c9372c"/>' for d in range(7)) + "</g>"
        g += "".join(f'<path class="x x{w}" d="M{340 + d * 94} {y + 40}l38 42m0-42l-38 42" stroke="#c9372c" stroke-width="10" stroke-linecap="round"/>' for d in range(7))
    g += '<text id="r0" x="540" y="1110" text-anchor="middle" font-size="42">Boleh rugi</text><text id="rm" x="540" y="1215" text-anchor="middle" font-size="104" style="fill:#f5c22e">PULUHAN RIBU</text>'
    g += "".join(f'<g class="nt n{i // 2}"><g transform="translate({170 + i * 106} 1120) rotate({(-9, 7, -4, 10)[i % 4]})"><rect x="-62" y="-36" width="124" height="72" rx="8" fill="#2f8f5b"/><rect x="-52" y="-26" width="104" height="52" rx="5" fill="none" stroke="#cfeedd" stroke-width="4"/><text y="13" text-anchor="middle" font-size="34">RM</text></g></g>' for i in range(8))
    c.scene("Kalau kena tutup", "4 minggu", g, T)
    for w in range(4):
        c.ft(f"#w{w}", "x: 80, opacity: 0", "x: 0, opacity: 1", 0.3, 0.3 + w * 0.1)
        c.ft(f".x{w}", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.16, 1.1 + w * 0.55, "back.out(2)")
        c.sfx("click", 1.1 + w * 0.55, 0.5)
    c.ft(".nt", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.25, 0.6, "back.out(2)")
    for w in range(4):
        c.j(f'tl.to(".n{w}", {{ y: -1500, rotation: {(-40, 35, -30, 45)[w]}, duration: 0.55, stagger: 0.08, ease: "power2.in" }}, {1.2 + w * 0.55:.2f});'); c.sfx("whoosh-short", 1.35 + w * 0.55, 0.25)
    c.ft("#r0", "opacity: 0", "opacity: 1", 0.15, 3.4)
    c.ft("#rm", "scale: 1.7, opacity: 0, transformOrigin: '50% 50%'", "scale: 1, opacity: 1", 0.28, 3.4, "back.out(2)")
    c.sfx("whoosh", 0, 0.4); c.sfx("riser", 1.1, 0.2, dur=2.4); c.sfx("impact-bass-1", 3.5, 0.45, dur=1.2)
    if not B.HOST: c.cap([(0.4, 1.0, "Kalau kena tutup"), (1.9, 0.9, "4 minggu"), (3.1, 0.7, "boleh rugi"), (3.9, 1.3, "berpuluh ribu ringgit")], {"tutup", "4", "minggu", "rugi", "berpuluh", "ribu", "ringgit"})
    fin(c, "k", "24/12 b-roll: tutup 4 minggu, rugi puluhan ribu")


def c_(T=5.0):
    c = B("v2412-br-c", T); P = "M190 620C190 900 400 700 540 880S880 860 880 1080"
    ship = '<g id="sh"><g transform="translate(-120,-130)"><path d="M0 84H240L212 136H34z" fill="#f6f2e6"/><path d="M12 100H232" stroke="#c9372c" stroke-width="10"/>' + "".join(f'<rect x="{30 + i * 34}" y="{26 if i % 2 else 40}" width="30" height="{58 if i % 2 else 44}" fill="{"#d93a2d" if i % 2 else "#aab2b8"}"/>' for i in range(4)) + '<path d="M176 84V22h38v62z" fill="#f5c22e"/><path d="M182 34h26v14h-26z" fill="#1c1613"/></g></g>'
    s = (f'<path d="{P}" stroke="#fff" stroke-opacity=".25" stroke-width="16" stroke-linecap="round" stroke-dasharray="2 34" fill="none"/><path id="rt" d="{P}" stroke="#f5c22e" stroke-width="16" stroke-linecap="round" fill="none"/>'
         '<circle cx="190" cy="620" r="30" fill="#fff"/><g id="dst"><circle cx="880" cy="1080" r="64" fill="#f5c22e" opacity=".3"/><circle cx="880" cy="1080" r="32" fill="#f5c22e"/></g>'
         + pill("k1", 400, 610, "China", 220, "#fff") + pill("k2", 600, 1190, "Seri Permaisuri", 390) + ship)
    c.scene("Tempah custom", "Terus dari China", s, T)
    c.j('const rt = document.getElementById("rt"), RL = rt.getTotalLength(), ro = { v: 0 }; rt.style.strokeDasharray = RL; const lo = document.getElementById("sh");')
    c.j('const mv = () => { const p = rt.getPointAtLength(RL * ro.v); rt.style.strokeDashoffset = RL * (1 - ro.v); lo.setAttribute("transform", `translate(${p.x} ${p.y + Math.sin(ro.v * 40) * 7}) rotate(${Math.sin(ro.v * 28) * 4})`); }; mv();')
    c.j('tl.fromTo(ro, { v: 0 }, { v: 1, duration: 2.5, ease: "power2.inOut", onUpdate: mv }, 0.6);')
    c.ft("#k1", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 0.3, "back.out(2.4)"); c.ft("#k2", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.35, 3.05, "back.out(2.4)")
    c.ft("#dst", "scale: 0.6, transformOrigin: '50% 50%'", "scale: 1.15", 0.4, 3.0, "back.out(3)")
    c.sfx("whoosh", 0, 0.4); c.sfx("pop", 0.3, 0.35); c.sfx("whoosh-cinematic", 0.8, 0.35); c.sfx("pop", 3.05, 0.45); c.sfx("chime", 3.15, 0.35)
    if not B.HOST: c.cap([(0.4, 1.8, "Ini kita tempah custom"), (2.6, 1.6, "khas daripada China")], {"custom", "khas", "china"})
    fin(c, "c", "24/12 b-roll: panel custom dari China")


def v(T=5.0):
    c = B("v2412-br-v", T)
    c.scene("Kedai klien", "Dari design ke site", "", T)
    box = "left:60px;top:470px;width:960px;height:760px;border-radius:28px"
    c.layers.append(f'<section id="vv" class="clip" data-start="0" data-duration="{T}" data-track-index="2"><div class="ph" id="vb" style="{box}"><img id="i1" src="{A}r_logo_b.jpg" alt=""><div id="w2" style="position:absolute;inset:0;clip-path:inset(0 100% 0 0)"><img id="i2" src="{A}st_logo_b.jpg" alt="" style="object-position:50% 48%"></div>'
                    '<div id="ln" style="position:absolute;top:0;bottom:0;left:-5px;width:10px;background:#f5c22e"></div></div>'
                    f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">{pill("t1", 230, 535, "Design 3D", 270, "#fff")}{pill("t2", 830, 535, "Kat site", 230)}</svg></section>')
    c.ft("#vb", "y: 120, opacity: 0", "y: 0, opacity: 1", 0.45, 0.1, "power4.out"); c.ft("#i1", "scale: 1.12", "scale: 1", 2.4, 0.1, "none"); c.ft("#i2", "scale: 1.14", "scale: 1.02", 3, 2, "none")
    c.ft("#t1", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 0.5, "back.out(2.4)")
    c.ft("#w2", "clipPath: 'inset(0 100% 0 0)'", "clipPath: 'inset(0 0% 0 0)'", 0.9, 2.1, "power2.inOut"); c.ft("#ln", "x: 0", "x: 970", 0.9, 2.1, "power2.inOut")
    c.ft("#t2", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 2.9, "back.out(2.4)"); c.j('tl.to("#t1", { opacity: 0, duration: 0.2 }, 2.2);')
    c.sfx("whoosh", 0, 0.4); c.sfx("pop", 0.5, 0.35); c.sfx("whoosh-cinematic", 2.0, 0.45); c.sfx("sparkle", 2.95, 0.35)
    if not B.HOST: c.cap([(0.4, 2.0, "kita enhancekan rupa dia"), (2.8, 1.7, "supaya nampak lebih cantik")], {"enhancekan", "cantik"})
    fin(c, "v", "24/12 b-roll: design 3D jadi dinding sebenar")


def m(T=4.5):
    c = B("v2412-br-m", T); n = 9; w = 120
    c.layers.append(f'<section id="ph" class="clip" data-start="0" data-duration="{T}" data-track-index="0"><img id="phi" src="{A}st_red.jpg" alt="" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></section>')
    sl = "".join(f'<g id="q{i}"><rect x="{i * w}" y="0" width="{w}" height="1920" fill="#c92a22"/><rect x="{i * w}" y="0" width="16" height="1920" fill="#7d120e"/><rect x="{i * w + 60}" y="0" width="22" height="1920" fill="#f0695e" opacity=".55"/><rect x="{i * w + 104}" y="0" width="16" height="1920" fill="#96190f"/></g>' for i in range(n))
    c.layers.append(f'<section id="mm" class="clip" data-start="0" data-duration="{T}" data-track-index="2"><svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px"><g id="wall"><rect width="1080" height="1920" fill="#ddd8cd"/><path d="M0 480H1080M0 960H1080M0 1440H1080" stroke="#b9b2a3" stroke-width="10"/></g>{sl}</svg></section>')
    for i in range(n):
        c.ft(f"#q{i}", "y: -1960", "y: 0", 0.32, 0.25 + i * 0.2, "power3.in"); c.sfx("click", 0.52 + i * 0.2, 0.45)
    c.j('tl.to("#mm svg", { keyframes: [{ x: -12 }, { x: 9 }, { x: -5 }, { x: 0 }], duration: 0.26 }, 2.17);')
    c.j('tl.set("#wall", { opacity: 0 }, 2.5);')
    for i in range(n):
        c.j(f'tl.to("#q{i}", {{ scaleX: 0, transformOrigin: "50% 50%", duration: 0.35, ease: "power2.in" }}, {2.55 + abs(i - 4) * 0.05:.2f});')
    c.ft("#phi", "scale: 1.18", "scale: 1", 2.0, 2.5); c.sfx("impact-bass-1", 2.15, 0.45, dur=1.0); c.sfx("whoosh-cinematic", 2.45, 0.45)
    if not B.HOST: c.cap([(0.3, 1.8, "Kita custom khas"), (2.4, 1.8, "untuk kedai klien kita ni")], {"custom", "khas", "klien"})
    fin(c, "m", "24/12 b-roll: panel dinding naik satu-satu")


F = {"k": k, "c": c_, "v": v, "m": m}
if __name__ == "__main__":
    for x in sys.argv[1:] or F: F[x]()
