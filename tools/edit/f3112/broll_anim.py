"""31/12: animated b-roll for the year-end video. t curtain closes on 2026, last project pin · y 2026 flips to 2027 and a plane takes off.   usage: broll_anim.py [t y]"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import broll_anim as b
from broll_anim import B, pill
OC = "transformOrigin: '50% 50%'"


def fin(c, x, t):
    if B.HOST:
        B.HOST(c, x); return
    c.write(f"{b.OUT}v3112-br-{x}.html", t)


def t(T=5.0):
    c = B("v3112-br-t", T)
    def cur(i, x0):
        return f'<g id="{i}">' + "".join(f'<rect x="{x0 + n * 90}" y="330" width="91" height="1590" fill="{("#a3241d", "#7d1712")[n % 2]}"/><rect x="{x0 + n * 90 + 18}" y="330" width="14" height="1590" fill="#d6473d" opacity=".55"/>' for n in range(6)) + "</g>"
    s = ('<g id="yr"><text x="540" y="860" text-anchor="middle" font-size="300">2026</text></g>' + cur("cl", 0) + cur("cr", 540)
         + '<rect x="0" y="286" width="1080" height="60" rx="12" fill="#f5c22e"/>'
         + '<g id="pn"><path d="M540 860c-90-120-130-170-130-240a130 130 0 0 1 260 0c0 70-40 120-130 240z" fill="#f5c22e"/><circle cx="540" cy="620" r="52" fill="#15171a"/></g>'
         + pill("p1", 540, 950, "Projek penutup 2026", 480, "#fff") + '<text id="pk" x="540" y="1120" text-anchor="middle" font-size="150">PERAK</text>')
    c.scene("", "", s, T)
    c.ft("#yr", f"scale: 1.5, opacity: 0, {OC}", "scale: 1, opacity: 1", 0.35, 0.1, "back.out(1.8)")
    c.ft("#cl", "x: -560", "x: 0", 1.1, 1.0, "power2.inOut"); c.ft("#cr", "x: 560", "x: 0", 1.1, 1.0, "power2.inOut")
    c.ft("#pn", "y: -700, opacity: 0", "y: 0, opacity: 1", 0.5, 2.3, "bounce.out")
    c.ft("#p1", f"scale: 0, {OC}", "scale: 1", 0.3, 2.75, "back.out(2.4)"); c.ft("#pk", f"scale: 0, {OC}", "scale: 1", 0.35, 3.0, "back.out(2)")
    c.sfx("impact-bass-1", 0.1, 0.35, dur=1.0); c.sfx("whoosh-cinematic", 1.0, 0.45); c.sfx("pop", 2.65, 0.45); c.sfx("chime", 3.05, 0.35)
    if not B.HOST: c.cap([(0.2, 1.6, "kita akan menutup tirai juga"), (2.2, 2.0, "untuk sebuah projek kita di Perak")], {"tirai", "projek", "perak"})
    fin(c, "t", "31/12 b-roll: tutup tirai 2026")


def y(T=5.0):
    c = B("v3112-br-y", T); P = "M-260 1270C300 1230 520 1120 700 860S960 420 1240 300"
    dg = lambda i, x, ch, col="#f6f2e6": f'<g id="{i}"><rect x="{x}" y="620" width="205" height="300" rx="26" fill="#0d1c27" stroke="#4d3a2c" stroke-width="4"/><text x="{x + 102}" y="858" text-anchor="middle" font-size="240" style="fill:{col}">{ch}</text></g>'
    s = (f'<path id="tr" d="{P}" stroke="#f5c22e" stroke-opacity=".5" stroke-width="10" stroke-linecap="round" fill="none"/>' + dg("d1", 100, "2") + dg("d2", 325, "0") + dg("d3", 550, "2") + dg("d7", 775, "7", "#f5c22e") + dg("d6", 775, "6")
         + '<path d="M80 770H1000" stroke="#0a0807" stroke-width="5"/>' + pill("q1", 540, 1010, "Terus fly lebih jauh", 500)
         + '<g id="pl"><path d="M-90 40L100 -60L20 70L-6 26z" fill="#fff"/><path d="M100 -60L-6 26L-14 78L14 48z" fill="#b9c4cc"/></g>')
    c.scene("", "", s, T)
    for n, i in enumerate(("#d1", "#d2", "#d3")): c.ft(i, "y: 90, opacity: 0", "y: 0, opacity: 1", 0.3, 0.1 + n * 0.08)
    c.ft("#d6", "y: 90, opacity: 0", "y: 0, opacity: 1", 0.3, 0.34); c.ft("#d7", "opacity: 0", "opacity: 1", 0.01, 1.3, "none")
    c.j(f'tl.to("#d6", {{ scaleY: 0, transformOrigin: "50% 100%", duration: 0.3, ease: "power2.in" }}, 1.3);')
    c.ft("#d7", f"scale: 1", "scale: 1.12", 0.18, 1.62); c.j(f'tl.to("#d7", {{ scale: 1, duration: 0.25 }}, 1.85);')
    c.j('const tp = document.getElementById("tr"), TL = tp.getTotalLength(), po = { v: 0 }; tp.style.strokeDasharray = TL; const pe = document.getElementById("pl");')
    c.j('const pm = () => { const a = tp.getPointAtLength(TL * po.v), b = tp.getPointAtLength(Math.min(TL, TL * po.v + 4)); tp.style.strokeDashoffset = TL * (1 - po.v); pe.setAttribute("transform", `translate(${a.x} ${a.y}) scale(1.5) rotate(${Math.atan2(b.y - a.y, b.x - a.x) * 57.3 + 30})`); }; pm();')
    c.j('tl.fromTo(po, { v: 0 }, { v: 0.99, duration: 2.1, ease: "power1.inOut", onUpdate: pm }, 2.2);')
    c.ft("#q1", f"scale: 0, {OC}", "scale: 1", 0.3, 2.5, "back.out(2.4)")
    c.sfx("whoosh-short", 0.1, 0.35); c.sfx("click", 1.3, 0.5); c.sfx("sparkle", 1.62, 0.35); c.sfx("whoosh-cinematic", 2.3, 0.45); c.sfx("pop", 2.55, 0.4)
    if not B.HOST: c.cap([(0.2, 1.8, "tahun 2027 nanti"), (2.3, 1.8, "kita akan terus fly lebih jauh")], {"2027", "fly", "jauh"})
    fin(c, "y", "31/12 b-roll: 2026 jadi 2027")


F = {"t": t, "y": y}
if __name__ == "__main__":
    for x in sys.argv[1:] or F: F[x]()
