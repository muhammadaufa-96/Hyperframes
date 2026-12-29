"""30/12: animated b-roll for the two clinic renovation videos.
c clock 11 malam -> 7 pagi · d siang klinik buka / malam reno · q orang beratur pukul 7 pagi · t kerja ikut ahlinya · r tutup 3 hari, rugi puluhan ribu
usage: python3 broll_anim.py [c d q t r]"""
import math, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import broll_anim as b
from broll_anim import B, pill, person, gen
gen.CSS += """.br3 { background: radial-gradient(circle at 50% 38%, #1f4560 0%, #132838 60%, #0b1720 100%); }"""
CEN = "transformOrigin: '50% 50%'"


def fin(c, x, t):
    c.layers = [l.replace('class="br"', 'class="br br3"') for l in c.layers]
    if B.HOST:
        B.HOST(c, x); return
    c.write(f"{b.OUT}v3012-br-{x}.html", t)


def clock(T=4.0):
    c = B("v3012-br-c", T); X, YY, R = 540, 830, 290
    pt = lambda deg, r: (X + r * math.sin(math.radians(deg)), YY - r * math.cos(math.radians(deg)))
    a, z = pt(330, R - 34), pt(210, R - 34)
    s = f'<circle cx="{X}" cy="{YY}" r="{R}" fill="#f6f2e6"/><circle cx="{X}" cy="{YY}" r="{R}" fill="none" stroke="#f5c22e" stroke-width="18"/>'
    s += f'<path id="ar" d="M{a[0]:.1f} {a[1]:.1f}A{R - 34} {R - 34} 0 1 1 {z[0]:.1f} {z[1]:.1f}" fill="none" stroke="#14803f" stroke-width="44"/>'
    s += "".join(f'<text x="{pt(h * 30, R - 96)[0]:.0f}" y="{pt(h * 30, R - 96)[1] + 17:.0f}" text-anchor="middle" font-size="48" style="fill:#15171a">{h}</text>' for h in range(1, 13))
    s += f'<g id="mh"><rect x="{X - 7}" y="{YY - 180}" width="14" height="200" rx="7" fill="#8b949b"/></g><g id="hh"><rect x="{X - 11}" y="{YY - 140}" width="22" height="160" rx="11" fill="#15171a"/></g><circle cx="{X}" cy="{YY}" r="22" fill="#c9372c"/>'
    s += pill("k1", 215, 600, "11 malam", 270, "#fff") + pill("k2", 215, 1080, "7 pagi", 210)
    s += '<path id="mo" d="M880 560a74 74 0 1 0 62 108a60 60 0 1 1 -62 -108z" fill="#ffe9a8"/><g id="su"><circle cx="890" cy="1070" r="52" fill="#f5c22e"/>' + "".join(f'<path d="M890 1070m{70 * math.cos(i * .785):.0f} {70 * math.sin(i * .785):.0f}l{24 * math.cos(i * .785):.0f} {24 * math.sin(i * .785):.0f}" stroke="#f5c22e" stroke-width="12" stroke-linecap="round"/>' for i in range(8)) + "</g>"
    c.scene("Masa nak buat kerja", "8 jam sahaja", s, T)
    o = f"svgOrigin: '{X} {YY}'"
    c.ft("#ar", "strokeDasharray: 1100, strokeDashoffset: 1100", "strokeDashoffset: 0", 1.5, 1.2, "power2.inOut")
    c.ft("#hh", f"rotation: 330, {o}", "rotation: 570", 1.5, 1.2, "power2.inOut"); c.ft("#mh", f"rotation: 0, {o}", "rotation: 2880", 1.5, 1.2, "power2.inOut")
    c.ft("#k1", f"scale: 0, {CEN}", "scale: 1", 0.3, 0.6, "back.out(2.4)"); c.ft("#mo", f"scale: 0, {CEN}", "scale: 1", 0.35, 0.7, "back.out(2)")
    c.ft("#k2", f"scale: 0, {CEN}", "scale: 1", 0.3, 2.65, "back.out(2.4)"); c.ft("#su", f"scale: 0, rotation: -90, {CEN}", "scale: 1, rotation: 0", 0.4, 2.7, "back.out(2)")
    c.sfx("whoosh", 0, 0.4); c.sfx("pop", 0.6, 0.35); c.sfx("typing", 1.2, 0.25, dur=1.4); c.sfx("pop", 2.65, 0.4); c.sfx("chime", 2.75, 0.35)
    fin(c, "c", "30/12 b-roll: 11 malam sampai 7 pagi")


def clinic(i=""):
    return (f'<g id="bd{i}"><rect x="250" y="640" width="580" height="450" rx="10" fill="#f6f2e6"/><rect x="220" y="600" width="640" height="70" rx="10" fill="#d98a63"/><rect x="430" y="520" width="220" height="100" rx="14" fill="#14803f"/><text x="540" y="588" text-anchor="middle" font-size="52">KLINIK</text>'
            '<rect x="460" y="820" width="160" height="270" fill="#7a4a2c"/><circle cx="596" cy="960" r="9" fill="#f5c22e"/></g>')


def day(T=5.0):
    c = B("v3012-br-d", T)
    win = "".join(f'<rect class="wi" x="{x}" y="740" width="120" height="120" rx="8" fill="#a9d4ea"/>' for x in (295, 665))
    pat = "".join(f'<g class="pt" transform="translate({x} 1010) scale(.72)">{person(f"p{i}", 0, 0)}</g>' for i, x in enumerate((90, 200, 330)))
    hat = lambda x: f'<path d="M{x - 48} -98a48 46 0 0 1 96 0z" fill="#f5c22e"/><rect x="{x - 60}" y="-102" width="120" height="14" rx="7" fill="#f5c22e"/>'
    crew = "".join(f'<g transform="translate({x} 1010) scale(.72)">{person(f"w{i}", 0, 0)}{hat(0)}</g>' for i, x in enumerate((760, 880, 990)))
    lad = '<path d="M150 1088L215 760M250 1088L215 760M172 990H234M188 910H226" stroke="#aab2b8" stroke-width="14" stroke-linecap="round" fill="none"/>'
    s = ('<rect x="40" y="470" width="1000" height="730" rx="30" id="sk" fill="#6db7e0"/><rect x="40" y="1086" width="1000" height="114" fill="#4b5a63"/><circle id="su" cx="170" cy="590" r="52" fill="#f5c22e"/>'
         '<path id="mo" d="M880 510a64 64 0 1 0 54 94a52 52 0 1 1 -54 -94z" fill="#ffe9a8"/>' + clinic() + win + f'<g id="pa">{pat}</g><g id="cr">{crew}{lad}</g>'
         + pill("l1", 540, 1150, "Siang: klinik buka", 460, "#fff") + pill("l2", 540, 1150, "Malam: kita masuk reno", 560))
    c.scene("Request klien", "Operasi tetap jalan", s, T)
    c.ft("#bd", "y: 80, opacity: 0", "y: 0, opacity: 1", 0.4, 0.1); c.ft(".wi", "opacity: 0", "opacity: 1", 0.2, 0.35)
    c.ft("#l1", f"scale: 0, {CEN}", "scale: 1", 0.3, 0.5, "back.out(2.4)"); c.ft("#pa", "x: -420", "x: 80", 1.4, 0.5, "power1.out")
    t = 2.3
    for sel, p in (("#sk", 'fill: "#14233a"'), (".wi", 'fill: "#ffd766"'), ("#su", "y: 500, opacity: 0"), ("#pa", "opacity: 0"), ("#l1", "opacity: 0")):
        c.j(f'tl.to("{sel}", {{ {p}, duration: 0.45, ease: "power2.inOut" }}, {t});')
    c.ft("#mo", "y: 300, opacity: 0", "y: 0, opacity: 1", 0.5, t + 0.1); c.ft("#cr", "x: 420, opacity: 0", "x: 0, opacity: 1", 0.7, t + 0.3); c.ft("#l2", f"scale: 0, {CEN}", "scale: 1", 0.3, t + 0.45, "back.out(2.4)")
    c.sfx("whoosh", 0, 0.4); c.sfx("pop", 0.5, 0.35); c.sfx("whoosh-cinematic", 2.2, 0.4); c.sfx("pop", 2.75, 0.4); c.sfx("chime", 2.9, 0.3)
    fin(c, "d", "30/12 b-roll: siang klinik buka, malam reno")


def queue(T=5.0):
    c = B("v3012-br-q", T); col = ("#cfc6b8", "#f2a7bd", "#8fc7e8", "#cfc6b8", "#a8d8b0", "#f0c48a")
    s = ('<rect x="40" y="470" width="1000" height="730" rx="30" fill="#f3b98a"/><circle id="su" cx="850" cy="640" r="70" fill="#f5c22e"/><rect x="40" y="1086" width="1000" height="114" fill="#4b5a63"/>'
         f'<g transform="translate(-190 0)">{clinic()}</g>')
    s += "".join(f'<g class="qp" id="q{i}"><g transform="translate({478 + i * 98} 1000) scale(.82)">{person(f"qq{i}", 0, 0).replace("#cfc6b8", k)}</g></g>' for i, k in enumerate(col))
    s += pill("tm", 540, 1150, "Baru pukul 7 pagi", 460)
    c.scene("Klinik ni", "Dah ramai beratur", s, T)
    c.ft("#su", "y: 260", "y: 0", 1.2, 0.1, "power2.out"); c.ft("#tm", f"scale: 0, {CEN}", "scale: 1", 0.3, 0.35, "back.out(2.4)")
    for i in range(6):
        c.ft(f"#q{i}", "x: 700", "x: 0", 0.45, 1.0 + i * 0.32, "power3.out"); c.sfx("pop", 1.15 + i * 0.32, 0.28)
        c.j(f'tl.to("#q{i}", {{ y: -10, duration: 0.22, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {3.4 + i * 0.07:.2f});')
    c.sfx("whoosh", 0, 0.4); c.sfx("ping", 0.35, 0.35)
    fin(c, "q", "30/12 b-roll: beratur pukul 7 pagi")


def trades(T=11.0):
    c = B("v3012-br-t", T)
    ic = ('<rect x="-52" y="-46" width="104" height="92" rx="8" fill="#a8703f"/><path d="M-52 -16H52M-52 14H52" stroke="#7a4a2c" stroke-width="6"/>',
          '<path d="M12 -56L-34 10H-2L-14 56L36 -12H4z" fill="#f5c22e"/>',
          '<path d="M-56 -30H56M-56 8H56M-20 -30V46M20 -30V46M-56 46H56M-56 -30V46M56 -30V46" stroke="#cfe3ee" stroke-width="9" fill="none"/>')
    rows = (("Kerja kayu", "Carpenter"), ("Wiring", "Wireman"), ("Partition &amp; siling", "Orang mahir"))
    s = ""
    for i, (a, w) in enumerate(rows):
        y = 590 + i * 220
        s += (f'<g id="r{i}"><rect x="70" y="{y - 88}" width="940" height="176" rx="26" fill="#0d1c27" stroke="#2f5a75" stroke-width="4"/><g transform="translate(165 {y})">{ic[i]}</g>'
              f'<text x="262" y="{y - 12}" font-size="{42 if len(a) > 12 else 50}">{a}</text><text x="262" y="{y + 48}" font-size="36" style="fill:#9fb6c4">serah kepada</text></g>' + pill(f"w{i}", 815, y, w, 330))
    c.scene("Setiap kerja ada orang dia", "Serah pada ahlinya", s, T)
    for i, (t, u) in enumerate(((0.3, 1.6), (3.2, 5.0), (6.6, 9.0))):
        c.ft(f"#r{i}", "x: -1100", "x: 0", 0.45, t); c.ft(f"#w{i}", f"scale: 0, {CEN}", "scale: 1", 0.32, u, "back.out(2.6)")
        c.sfx("whoosh-short", t, 0.35); c.sfx("pop", u, 0.4); c.sfx("click", u + 0.1, 0.3)
    c.sfx("whoosh", 0, 0.35); c.sfx("chime", 9.2, 0.35)
    fin(c, "t", "30/12 b-roll: serah pada ahlinya")


def loss(T=9.0):
    c = B("v3012-br-r", T); g = ""
    for d in range(3):
        x = 110 + d * 300
        g += (f'<g id="d{d}"><rect x="{x}" y="520" width="260" height="290" rx="22" fill="#f6f2e6"/><path d="M{x} 600V542a22 22 0 0 1 22 -22H{x + 238}a22 22 0 0 1 22 22V600z" fill="#c9372c"/><text x="{x + 130}" y="576" text-anchor="middle" font-size="38">HARI</text><text x="{x + 130}" y="752" text-anchor="middle" font-size="130" style="fill:#15171a">{d + 1}</text></g>'
              f'<path id="x{d}" d="M{x + 40} 630l180 150m0-150l-180 150" stroke="#c9372c" stroke-width="22" stroke-linecap="round"/>')
    g += "".join(f'<g class="nt"><g transform="translate({150 + i * 130} 920) rotate({(-9, 7, -4, 10)[i % 4]})"><rect x="-62" y="-36" width="124" height="72" rx="8" fill="#2f8f5b"/><rect x="-52" y="-26" width="104" height="52" rx="5" fill="none" stroke="#cfeedd" stroke-width="4"/><text y="13" text-anchor="middle" font-size="34">RM</text></g></g>' for i in range(7))
    g += '<text id="r0" x="540" y="1050" text-anchor="middle" font-size="46">Boleh rugi</text><text id="rm" x="540" y="1165" text-anchor="middle" font-size="108" style="fill:#f5c22e">PULUHAN RIBU</text>'
    g += pill("kb", 540, 1100, "Klien bising", 330, "#c9372c", "#fff")
    c.scene("Kalau tutup", "3 hari je pun", g, T)
    for d in range(3):
        c.ft(f"#d{d}", f"scale: 0, {CEN}", "scale: 1", 0.3, 0.3 + d * 0.12, "back.out(2)"); c.ft(f"#x{d}", f"scale: 0, {CEN}", "scale: 1", 0.18, 1.0 + d * 0.35, "back.out(2)"); c.sfx("click", 1.0 + d * 0.35, 0.5)
    c.ft(".nt", f"scale: 0, {CEN}", "scale: 1", 0.25, 0.7, "back.out(2)")
    c.j('tl.to(".nt", { y: -1500, rotation: 40, duration: 0.6, stagger: 0.12, ease: "power2.in" }, 6.4);')
    c.ft("#kb", f"scale: 0, rotation: -12, {CEN}", "scale: 1, rotation: -4", 0.3, 4.0, "back.out(2.4)"); c.j('tl.to("#kb", { opacity: 0, duration: 0.2 }, 6.2);')
    c.ft("#r0", "opacity: 0", "opacity: 1", 0.15, 7.4); c.ft("#rm", f"scale: 1.7, opacity: 0, {CEN}", "scale: 1, opacity: 1", 0.28, 7.6, "back.out(2)")
    c.sfx("whoosh", 0, 0.4); c.sfx("error", 4.0, 0.3); c.sfx("whoosh-cinematic", 6.4, 0.35); c.sfx("impact-bass-1", 7.6, 0.45, dur=1.2)
    fin(c, "r", "30/12 b-roll: tutup 3 hari, rugi puluhan ribu")


F = {"c": clock, "d": day, "q": queue, "t": trades, "r": loss}
if __name__ == "__main__":
    for x in sys.argv[1:] or F: F[x]()
