"""23/12: five full-frame animated b-roll pieces for the X-ray door videos (drawn in SVG, no footage except d).
a layers (what is inside the door) · b beam (radiation passes / stopped) · c specs (2.0mm, both sides, 1200mm)
d slide (drawn sliding door opens onto the real clip) · r route (kilang -> Alor Setar)
usage: python3 broll_anim.py [a b c d r]   -> compositions/v2312-br-<x>.html"""
import re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
import kit1112 as k
from kit1112 import V12, gen, Y, G, R

OUT = "/home/user/Hyperframes/compositions/"
gen.CSS += r"""
.st2.g span { background: #14803f !important; }
/* ---------- 23/12 animated b-roll ---------- */
.br { position: absolute; inset: 0; background: radial-gradient(circle at 50% 38%, #3a2a20 0%, #1c1613 58%, #120f0d 100%); overflow: hidden; }
.br > svg { position: absolute; inset: 0; width: 1080px; height: 1920px; }
.br text { font-family: Montserrat; font-weight: 800; fill: #fff; }
.br-h { position: absolute; left: 60px; right: 60px; top: 230px; text-align: center; }
.br-h small { display: inline-block; background: #f5c22e; color: #15171a; font-weight: 800; font-size: 34px; border-radius: 10px; padding: 6px 20px; }
.br-h b { display: block; margin-top: 14px; font-weight: 800; font-size: 78px; line-height: 1.02; text-transform: uppercase; }
"""
DEFS = """<defs>
<linearGradient id="wd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a5138"/><stop offset=".5" stop-color="#8d6246"/><stop offset="1" stop-color="#6d4630"/></linearGradient>
<linearGradient id="ld" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe5ea"/><stop offset=".45" stop-color="#8d98a3"/><stop offset="1" stop-color="#5d6771"/></linearGradient>
<linearGradient id="co" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d8b889"/><stop offset="1" stop-color="#b9935f"/></linearGradient>
<pattern id="gr" width="58" height="900" patternUnits="userSpaceOnUse"><path d="M9 0C16 220 2 440 10 900M30 0C24 260 38 520 29 900M47 0C52 300 42 610 49 900" stroke="#3f281b" stroke-width="3" fill="none" opacity=".55"/></pattern>
</defs>"""


class B(V12):
    HOST = None   # set by embed(): the scene goes into another composition instead of its own file

    def scene(self, kicker, title, svg, T):
        h = f'<div class="br-h"><small id="bk">{kicker}</small><b id="bt">{title}</b></div>' if title else ""
        self.layers.append(f'<section id="brs" class="clip" data-start="0" data-duration="{T}" data-track-index="1"><div class="br"><svg viewBox="0 0 1080 1920">{DEFS}{svg}</svg>{h}</div></section>')
        if title:
            self.j('tl.fromTo("#bk", { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(2.5)" }, 0.05);')
            self.j('tl.fromTo("#bt", { y: 50, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease: "power4.out" }, 0.15);')

    def j(self, s):
        self.js.append(s)

    def ft(self, sel, a, b, d, t, ease="power3.out"):
        self.j(f'tl.fromTo("{sel}", {{ {a} }}, {{ {b}, duration: {d}, ease: "{ease}" }}, {t});')

    def count(self, eid, to, dec, d, t):
        self.j(f'const o{eid} = {{ v: 0 }}; const e{eid} = document.getElementById("{eid}");')
        self.j(f'tl.fromTo(o{eid}, {{ v: 0 }}, {{ v: {to}, duration: {d}, ease: "power2.out", onUpdate: () => {{ e{eid}.textContent = o{eid}.v.toFixed({dec}) + "mm"; }} }}, {t});')

    def cap(self, rows, hot):
        ws = []
        for t, d, s in rows:
            w = s.split(); ws += [[x, t + i * d / len(w), t + (i + 1) * d / len(w)] for i, x in enumerate(w)]
        self.captions_box(ws, hot)

    def done(self, x, title):
        if B.HOST:
            B.HOST(self, x); return
        self.write(f"{OUT}v2312-br-{x}.html", title)


def pill(i, x, y, text, w, col="#f5c22e", ink="#15171a"):
    return (f'<g id="{i}"><rect x="{x - w / 2}" y="{y - 36}" width="{w}" height="72" rx="16" fill="{col}"/>'
            f'<text x="{x}" y="{y + 13}" text-anchor="middle" font-size="38" style="fill:{ink}">{text}</text></g>')


def a(T=7.0):
    c = B("v2312-br-a", T)
    X, YY, W, S, H = 392, 640, 300, 110, 500
    kinds = ["wd", "ld", "co", "ld", "wd"]
    side = {"wd": "#4a2f20", "ld": "#4a525a", "co": "#8a6b42"}
    g = ""
    for i, kd in enumerate(kinds):
        x, y, t = X + i * 15, YY + i * 6, 13
        face = f"{x + t},{y + 5} {x + W + t},{y - S + 5} {x + W + t},{y - S + H + 5} {x + t},{y + H + 5}"
        g += (f'<g id="p{i}"><polygon points="{x},{y} {x + t},{y + 5} {x + t},{y + H + 5} {x},{y + H}" fill="{side[kd]}"/>'
              f'<polygon points="{x},{y} {x + W},{y - S} {x + W + t},{y - S + 5} {x + t},{y + 5}" fill="#fff" opacity=".35"/>'
              f'<polygon points="{face}" fill="url(#{kd})"/>' + (f'<polygon points="{face}" fill="url(#gr)"/>' if kd == "wd" else "")
              + (f'<polygon id="gl{i}" points="{x + t},{y + 5} {x + 90},{y - 24} {x + 90},{y - 24 + H} {x + t},{y + H + 5}" fill="#fff" opacity="0"/>' if kd == "ld" else "") + "</g>")
    # exploded: panel i moves by (i-2)*118, (i-2)*46
    lx = [X + i * 15 + (i - 2) * 118 + 7 for i in range(5)]; ly = [YY + i * 6 + (i - 2) * 46 for i in range(5)]
    call = "".join(f'<path id="c{i}" d="M{lx[i]} {ly[i] + 60}V505" stroke="#f5c22e" stroke-width="5" fill="none" stroke-dasharray="260" stroke-dashoffset="260"/>' for i in (1, 3))
    call += pill("pl", 430, 490, "Lead plumbum", 340)
    call += f'<path id="c2" d="M{lx[2]} {ly[2] + H - 6}V1190" stroke="#fff" stroke-width="5" stroke-dasharray="160" stroke-dashoffset="160"/>'
    call += pill("pc", lx[2] - 60, 1200, "Rangka", 210, "#fff")
    c.scene("X-ray room", "Dalam pintu ni", g + call, T)
    c.ft("#brs svg", "scale: 0.9, transformOrigin: '50% 45%'", "scale: 1", 0.6, 0)
    for i in range(5):
        c.ft(f"#p{i}", "x: 0, y: 0", f"x: {(i - 2) * 118}, y: {(i - 2) * 46}", 0.8, 1.0, "back.out(1.3)")
    c.ft("#c1", "strokeDashoffset: 260", "strokeDashoffset: 0", 0.3, 2.3); c.ft("#c3", "strokeDashoffset: 260", "strokeDashoffset: 0", 0.3, 2.4)
    c.ft("#pl", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.35, 2.55, "back.out(2.4)")
    for i, t in ((1, 2.7), (3, 2.95)):
        c.ft(f"#gl{i}", "x: 0, y: 0, opacity: 0.7", "x: 220, y: -80, opacity: 0", 0.7, t, "power1.inOut")
        c.j(f'tl.set("#gl{i}", {{ opacity: 0 }}, 0);')
    c.ft("#c2", "strokeDashoffset: 160", "strokeDashoffset: 0", 0.25, 3.7); c.ft("#pc", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 3.85, "back.out(2.4)")
    for i in range(5):
        c.j(f'tl.to("#p{i}", {{ x: 0, y: 0, duration: 0.45, ease: "power4.in" }}, 5.3);')
    c.j('tl.to("#c1,#c2,#c3,#pl,#pc", { opacity: 0, duration: 0.2 }, 5.2);')
    c.j('tl.to("#brs svg", { keyframes: [{ x: -14 }, { x: 11 }, { x: -6 }, { x: 0 }], duration: 0.3 }, 5.75);')
    c.sfx("whoosh", 0.0, 0.4); c.sfx("whoosh-cinematic", 0.95, 0.4); c.sfx("pop", 2.55, 0.4); c.sfx("sparkle", 2.7, 0.35); c.sfx("pop", 3.85, 0.35)
    c.sfx("whoosh-short", 5.4, 0.35); c.sfx("impact-bass-1", 5.72, 0.5, dur=1.0)
    if not B.HOST: c.cap([(0.3, 2.0, "Ada requirement daripada radiation"), (2.5, 1.6, "mesti kena ada lead plumbum"), (4.4, 1.4, "untuk pintu")], {"radiation", "lead", "plumbum"})
    c.done("a", "23/12 b-roll: lapisan pintu X-ray")


def person(i, x, y):
    return f'<g id="{i}" fill="#cfc6b8"><circle cx="{x}" cy="{y - 92}" r="42"/><path d="M{x - 66} {y + 100}v-70a66 66 0 0 1 132 0v70z"/></g>'


def b(T=6.0):
    c = B("v2312-br-b", T)
    def row(n, y, lead):
        tube = f'<g id="tb{n}"><rect x="70" y="{y - 74}" width="170" height="148" rx="26" fill="#e9e4da"/><circle cx="155" cy="{y}" r="44" fill="#15171a"/><circle cx="155" cy="{y}" r="24" fill="#f5c22e"/><path d="M240 {y - 46}h34v92h-34z" fill="#a9a294"/></g>'
        dr = f'<g id="dr{n}"><rect x="520" y="{y - 190}" width="64" height="380" rx="6" fill="url(#wd)"/><rect x="520" y="{y - 190}" width="64" height="380" fill="url(#gr)"/>' + (f'<rect x="506" y="{y - 190}" width="16" height="380" fill="url(#ld)"/><rect x="582" y="{y - 190}" width="16" height="380" fill="url(#ld)"/>' if lead else "") + "</g>"
        end = 504 if lead else 960
        beams = f'<clipPath id="cp{n}"><rect x="280" y="{y - 200}" width="{end - 280}" height="400"/></clipPath><g clip-path="url(#cp{n})"><g id="bm{n}">' + "".join(f'<path d="M-4600 {y + o}H1000" stroke="#ffd95a" stroke-width="13" stroke-linecap="round" stroke-dasharray="58 52"/>' for o in (-84, -28, 28, 84)) + "</g></g>"
        hit = "".join(f'<circle class="hit" cx="500" cy="{y + o}" r="20" fill="#fff3c0"/>' for o in (-84, -28, 28, 84)) if lead else f'<circle id="gw" cx="880" cy="{y}" r="160" fill="#ff3b3b" opacity="0"/>'
        return tube + (hit if not lead else "") + person(f"ps{n}", 880, y) + beams + dr + (hit if lead else "")
    s = row(1, 690, False) + row(2, 1075, True)
    s += pill("l1", 552, 462, "Pintu biasa", 290, "#fff")
    s += pill("s1", 880, 852, "Tembus", 220, "#ff3b3b", "#fff") + pill("s2", 880, 1232, "Ditahan", 220, "#14803f", "#fff") + pill("l3", 270, 902, "Pintu lead", 290)
    c.scene("Kenapa kena tebal?", "Tahan radiasi", s, T)
    for n, t in ((1, 0.5), (2, 2.6)):
        c.ft(f"#tb{n}", "x: -300", "x: 0", 0.4, t - 0.2); c.ft(f"#dr{n}", "y: -60, opacity: 0", "y: 0, opacity: 1", 0.35, t, "back.out(1.6)")
        c.ft(f"#ps{n}", "opacity: 0, x: 60", "opacity: 1, x: 0", 0.3, t + 0.1)
        c.ft(f"#bm{n}", "opacity: 0", "opacity: 1", 0.15, t + 0.5)
        c.ft(f"#bm{n}", "x: 0", "x: 3960", 12, t, "none")
    c.ft("#l1", "opacity: 0", "opacity: 1", 0.25, 0.6); c.ft("#l3", "opacity: 0", "opacity: 1", 0.25, 2.7)
    c.ft("#gw", "opacity: 0", "opacity: 0.4", 0.4, 1.3); c.j('tl.to("#ps1", { fill: "#ff8a7a", duration: 0.3 }, 1.3);')
    c.ft("#s1", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 1.5, "back.out(2.6)")
    c.ft(".hit", "scale: 0.3, opacity: 0, transformOrigin: '50% 50%'", "scale: 1, opacity: 0.95", 0.12, 3.25)
    c.j('tl.to(".hit", { scale: 0.45, opacity: 0.5, duration: 0.16, yoyo: true, repeat: 40, stagger: 0.04, ease: "sine.inOut" }, 3.4);')
    c.j('tl.to("#ps2", { fill: "#7fdcae", duration: 0.3 }, 3.6);')
    c.ft("#s2", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 3.7, "back.out(2.6)")
    c.sfx("whoosh", 0.0, 0.4); c.sfx("whoosh-short", 0.95, 0.3); c.sfx("error", 1.5, 0.3)
    c.sfx("whoosh-short", 2.5, 0.35); c.sfx("impact-bass-2", 3.2, 0.45, dur=0.9); c.sfx("chime", 3.7, 0.4)
    if not B.HOST: c.cap([(0.4, 1.9, "Ketebalan dan berat dia berbeza"), (2.6, 1.0, "sebab ada lead plumbum"), (4.0, 1.7, "untuk elak kena radiasi")], {"ketebalan", "lead", "plumbum", "radiasi"})
    c.done("b", "23/12 b-roll: radiasi tembus vs ditahan")


def cc(T=10.0):
    c = B("v2312-br-c", T)
    prog = "".join(f'<rect x="{300 + i * 165}" y="468" width="150" height="14" rx="7" fill="#fff" opacity=".2"/><rect id="g{i}" x="{300 + i * 165}" y="468" width="150" height="14" rx="7" fill="#f5c22e"/>' for i in range(3))
    # 1: caliper on the sheet
    s1 = ('<g id="s1"><rect x="497" y="800" width="86" height="400" fill="url(#ld)"/>'
          '<g id="jl"><path d="M497 700v240l-46-40V700z" fill="#e9e4da"/><rect x="190" y="640" width="307" height="84" rx="8" fill="#e9e4da"/></g>'
          '<g id="jr"><path d="M583 700v240l46-40V700z" fill="#cfc8ba"/><rect x="583" y="640" width="307" height="84" rx="8" fill="#cfc8ba"/></g>'
          + "".join(f'<path d="M{215 + i * 22} 724v-{34 if i % 5 == 0 else 20}" stroke="#15171a" stroke-width="4"/>' for i in range(12))
          + '<text x="540" y="605" text-anchor="middle" font-size="120" style="fill:#f5c22e" id="n1">2.0mm</text><text x="700" y="1080" font-size="44">Tebal lead</text></g>')
    # 2: plan section, both sides
    s2 = ('<g id="s2g"><g id="dcore"><rect x="450" y="590" width="180" height="560" fill="url(#co)"/><rect x="450" y="590" width="180" height="560" fill="url(#gr)" opacity=".5"/></g>'
          '<g id="ll"><rect x="404" y="590" width="42" height="560" fill="url(#ld)"/></g><g id="lr"><rect x="634" y="590" width="42" height="560" fill="url(#ld)"/></g>'
          + pill("tl1", 235, 860, "Lead", 170) + pill("tr1", 845, 860, "Lead", 170)
          + '<path id="al" d="M325 860h66" stroke="#f5c22e" stroke-width="6"/><path id="ar" d="M755 860h-66" stroke="#f5c22e" stroke-width="6"/></g>')
    # 3: elevation + dimension
    s3 = ('<g id="s3g"><g id="dl"><rect x="250" y="560" width="580" height="24" rx="6" fill="#2b2b2b"/><rect x="270" y="584" width="540" height="520" fill="url(#wd)"/><rect x="270" y="584" width="540" height="520" fill="url(#gr)"/><rect x="752" y="790" width="22" height="130" rx="11" fill="#d9d4c8"/></g>'
          '<path d="M270 1125v70M810 1125v70" stroke="#f5c22e" stroke-width="6" id="tk"/><path id="dm" d="M270 1160H810" stroke="#f5c22e" stroke-width="8"/>'
          '<g id="nb"><rect x="365" y="1105" width="350" height="108" rx="18" fill="#15171a"/><text x="540" y="1186" text-anchor="middle" font-size="76" style="fill:#f5c22e" id="n3">1200mm</text></g></g>')
    c.scene("Pintu X-ray", "3 syarat", prog + s1 + s2 + s3, T)
    for i, t in enumerate((0.3, 3.4, 6.6)):
        c.ft(f"#g{i}", "scaleX: 0, transformOrigin: '0% 50%'", "scaleX: 1", 0.4, t)
    c.ft("#jl", "x: -150", "x: 0", 0.6, 0.6, "power3.inOut"); c.ft("#jr", "x: 150", "x: 0", 0.6, 0.6, "power3.inOut"); c.count("n1", 2.0, 1, 0.9, 1.0); c.ft("#n1", "opacity: 0", "opacity: 1", 0.15, 0.95)
    c.j('tl.to("#s1", { x: -1100, duration: 0.35, ease: "power3.in" }, 3.05);')
    c.ft("#s2g", "x: 1100", "x: 0", 0.4, 3.35); c.ft("#ll", "x: -260, opacity: 0", "x: 0, opacity: 1", 0.4, 4.1, "power4.in"); c.ft("#lr", "x: 260, opacity: 0", "x: 0, opacity: 1", 0.4, 4.6, "power4.in")
    for ids, t in (("#tl1,#al", 4.5), ("#tr1,#ar", 5.0)):
        c.ft(ids, "opacity: 0", "opacity: 1", 0.2, t)
    c.j('tl.to("#s2g", { x: -1100, duration: 0.35, ease: "power3.in" }, 6.25);')
    c.ft("#s3g", "x: 1100", "x: 0", 0.4, 6.55); c.ft("#dm", "scaleX: 0, transformOrigin: '0% 50%'", "scaleX: 1", 0.9, 7.2, "power2.out")
    c.ft("#nb", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 7.2, "back.out(2)"); c.count("n3", 1200, 0, 1.0, 7.2)
    c.sfx("whoosh", 0.0, 0.4); c.sfx("click", 1.2, 0.5); c.sfx("mk/gs-ding", 1.9, 0.35)
    c.sfx("whoosh-short", 3.1, 0.4); c.sfx("impact-bass-2", 4.45, 0.35, dur=0.6); c.sfx("impact-bass-2", 4.95, 0.35, dur=0.6); c.sfx("mk/gs-ding", 5.1, 0.35)
    c.sfx("whoosh-short", 6.3, 0.4); c.sfx("riser", 7.2, 0.2, dur=1.0); c.sfx("mk/gs-ding", 8.2, 0.35)
    if not B.HOST: c.cap([(0.6, 2.2, "Ketebalan lebih daripada 2.0mm"), (3.6, 1.8, "Yang kedua, dekat both sides"), (6.7, 2.4, "Yang ketiga, sizing melebihi 1200mm")], {"20mm", "both", "sides", "1200mm"})
    c.done("c", "23/12 b-roll: 3 syarat pintu X-ray")


def d(T=4.0):
    c = B("v2312-br-d", T)
    c.layers.append(f'<section id="ph" class="clip" data-start="0" data-duration="{T}" data-track-index="0"><img id="phi" src="../assets/footage/f2312/still_sliding.jpg" alt="" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></section>')
    def leaf(i, x, hx):
        return (f'<g id="{i}"><rect x="{x}" y="0" width="542" height="1920" fill="url(#wd)"/><rect x="{x}" y="0" width="542" height="1920" fill="url(#gr)"/>'
                f'<rect x="{x + 6}" y="6" width="530" height="1908" fill="none" stroke="#2a1a11" stroke-width="12"/><rect x="{hx}" y="820" width="34" height="260" rx="17" fill="#d9d4c8"/><rect x="{hx + 11}" y="850" width="12" height="200" rx="6" fill="#8d877a"/></g>')
    line = '<g id="bp"><rect width="1080" height="1920" fill="#1c1613"/><g fill="none" stroke="#f5c22e" stroke-width="7" stroke-dasharray="5200" id="bl"><path d="M60 180H1020M80 210H540V1740H80zM540 210H1000V1740H540zM470 860v200M610 860v200"/></g></g>'
    c.layers.append(f'<section id="brd" class="clip" data-start="0" data-duration="{T}" data-track-index="2"><svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">{DEFS}{leaf("la", 0, 460)}{leaf("lb", 538, 586)}{line}</svg></section>')
    c.ft("#bl", "strokeDashoffset: 5200", "strokeDashoffset: 0", 1.0, 0.1, "power1.inOut")
    c.j('tl.to("#bp", { opacity: 0, duration: 0.25 }, 1.15);')
    c.j('tl.to("#la", { x: -560, duration: 0.7, ease: "power3.inOut" }, 1.6);'); c.j('tl.to("#lb", { x: 560, duration: 0.7, ease: "power3.inOut" }, 1.6);')
    c.ft("#phi", "scale: 1.18", "scale: 1", 2.2, 1.7)
    c.stamp2("Siap!", 2.45, 1.5, top=420, cls="g")
    c.sfx("typing", 0.1, 0.25, dur=0.9); c.sfx("click", 1.15, 0.5); c.sfx("whoosh-cinematic", 1.5, 0.5)
    if not B.HOST: c.cap([(0.3, 1.8, "Pintu sliding pun dah siap"), (2.4, 1.3, "memang cun-cun punya")], {"sliding", "siap", "cun-cun"})
    c.done("d", "23/12 b-roll: pintu lukisan buka jadi pintu sebenar")


def r(T=4.5):
    c = B("v2312-br-r", T)
    P = "M190 1090C190 860 480 1010 560 830S880 740 880 580"
    s = (f'<path d="{P}" stroke="#fff" stroke-opacity=".22" stroke-width="16" stroke-linecap="round" stroke-dasharray="2 34" fill="none"/><path id="rt" d="{P}" stroke="#f5c22e" stroke-width="16" stroke-linecap="round" fill="none"/>'
         '<circle cx="190" cy="1090" r="30" fill="#fff"/><g id="dst"><circle cx="880" cy="580" r="64" fill="#f5c22e" opacity=".3"/><circle cx="880" cy="580" r="32" fill="#f5c22e"/></g>'
         + pill("k1", 250, 1190, "Kilang", 220, "#fff") + pill("k2", 600, 560, "Alor Setar", 290)
         + '<g id="lr0"><g transform="translate(-105,-120)"><rect x="0" y="0" width="142" height="92" rx="8" fill="#f6f2e6"/><rect x="14" y="16" width="114" height="60" fill="url(#wd)"/><rect x="14" y="16" width="114" height="60" fill="url(#gr)"/><path d="M146 26h40l30 34v32h-70z" fill="#f5c22e"/><path d="M158 36h24l18 22h-42z" fill="#1c1613"/><circle cx="42" cy="98" r="20" fill="#0e0c0b" stroke="#cfc8ba" stroke-width="7"/><circle cx="176" cy="98" r="20" fill="#0e0c0b" stroke="#cfc8ba" stroke-width="7"/></g></g>')
    c.scene("Next stop", "Pasang di site", s, T)
    c.j('const rt = document.getElementById("rt"), RL = rt.getTotalLength(), ro = { v: 0 }; rt.style.strokeDasharray = RL; const lo = document.getElementById("lr0");')
    c.j('const mv = () => { const p = rt.getPointAtLength(RL * ro.v); rt.style.strokeDashoffset = RL * (1 - ro.v); lo.setAttribute("transform", `translate(${p.x} ${p.y + Math.sin(ro.v * 60) * 4})`); }; mv();')
    c.j('tl.fromTo(ro, { v: 0 }, { v: 1, duration: 2.3, ease: "power2.inOut", onUpdate: mv }, 0.6);')
    c.ft("#k1", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.3, 0.3, "back.out(2.4)")
    c.ft("#k2", "scale: 0, transformOrigin: '50% 50%'", "scale: 1", 0.35, 2.85, "back.out(2.4)")
    c.ft("#dst", "scale: 0.6, transformOrigin: '50% 50%'", "scale: 1.15", 0.4, 2.8, "back.out(3)")
    c.sfx("whoosh", 0.0, 0.4); c.sfx("pop", 0.3, 0.35); c.sfx("whoosh-cinematic", 0.8, 0.35); c.sfx("pop", 2.85, 0.45); c.sfx("chime", 2.95, 0.35)
    if not B.HOST: c.cap([(0.4, 1.7, "Nanti kita akan install"), (2.5, 1.5, "untuk site di Alor Setar")], {"install", "alor", "setar"})
    c.done("r", "23/12 b-roll: kilang ke Alor Setar")


def embed(host, name, start, dur, anchors, mute=False):
    """Put scene <name> into host at start..start+dur. anchors: (scene time, host time) pairs; every tween and sound start
    is moved by the straight line between them, tween lengths stay as drawn."""
    pts = sorted([(0.0, 0.0)] + [(a, t - start) for a, t in anchors])
    def wp(t):
        for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
            if t <= a1:
                return b0 + (t - a0) * (b1 - b0) / (a1 - a0)
        return pts[-1][1] + t - pts[-1][0]
    pre = host.uid("ba") + "_"

    def take(c, x):
        c.layers = [l for l in c.layers if 'class="cv' not in l and 'id="ph"' not in l]   # d opens onto the host's own footage
        c.js = [l for l in c.js if "#phi" not in l]
        html = "\n".join(l for l in c.layers if not l.startswith("<audio"))
        ids = set(re.findall(r'\bid="([^"]+)"', html))
        html = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{pre}{m[1]}"', html)
        html = re.sub(r'url\(#([\w-]+)\)', lambda m: f'url(#{pre}{m[1]})', html)
        html = re.sub(r'data-start="([\d.]+)" data-duration="([\d.]+)"', lambda m: (
            f'data-start="{start:.3f}" data-duration="{dur:.3f}"' if float(m[1]) == 0 else
            f'data-start="{start + wp(float(m[1])):.3f}" data-duration="{min(float(m[2]), dur - wp(float(m[1]))):.3f}"'), html)
        host.layers.append(html)
        js = []
        for l in c.js:
            l = re.sub(r'#([\w-]+)', lambda m: f"#{pre}{m[1]}" if m[1] in ids else m[0], l)
            l = re.sub(r'getElementById\("([^"]+)"\)', lambda m: f'getElementById("{pre}{m[1]}")', l)
            l = re.sub(r', ([\d.]+)\);$', lambda m: f", {wp(float(m[1])):.3f});", l) if l.startswith("tl.") else l
            js.append(l)
        host.js.append("tl.add((() => { const tl = gsap.timeline(); " + " ".join(js) + f" return tl; }})(), {start:.3f});")
        for l in c.layers:
            m = re.match(r'<audio id="[^"]+" src="\.\./assets/sfx/(.+?)\.mp3" data-start="([\d.]+)"(?: data-duration="([\d.]+)")? .*data-volume="([\d.]+)"', l)
            if m and wp(float(m[2])) < dur - 0.05:
                host.sfx(m[1], max(0, start + wp(float(m[2]))), float(m[4]) * 0.9, dur=float(m[3]) if m[3] else None)
    B.HOST = staticmethod(take)
    try:
        F[name](dur)
    finally:
        B.HOST = None


F = {"a": a, "b": b, "c": cc, "d": d, "r": r}

if __name__ == "__main__":
    for x in sys.argv[1:] or F:
        F[x]()
