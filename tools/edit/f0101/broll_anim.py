"""1/1: animated b-roll for the three Seri Iskandar clinic videos.
j borang CKAPS reject · o opening 900 vs bukaan bersih · l tukang -> klien -> scam · b ukur di sini (bukaan bersih) · m kaunter Terengganu = Seri Iskandar · w laluan lepas 1200 · p klinik, spa, butik
usage: python3 broll_anim.py [j o l b m w p]"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2312")
import broll_anim as b
from broll_anim import B, pill, person, gen
gen.CSS += """.br4 { background: radial-gradient(circle at 50% 38%, #6a4a2a 0%, #33241a 60%, #1a120d 100%); }"""
CEN = "transformOrigin: '50% 50%'"; YEL, GR, RD, INK, CR = "#f5c22e", "#14803f", "#c9372c", "#15171a", "#f6f2e6"


def fin(c, x, t):
    c.layers = [l.replace('class="br"', 'class="br br4"') for l in c.layers]
    if B.HOST: B.HOST(c, x); return
    c.write(f"{b.OUT}v0101-br-{x}.html", t)


def pop(c, sel, t, d=0.3): c.ft(sel, f"scale: 0, {CEN}", "scale: 1", d, t, "back.out(2.4)")
def tick(i, x, y): return f'<g id="{i}"><circle cx="{x}" cy="{y}" r="34" fill="{GR}"/><path d="M{x - 15} {y}l11 12l20 -23" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def cross(i, x, y, r=34): q = r * .38; return f'<g id="{i}"><circle cx="{x}" cy="{y}" r="{r}" fill="{RD}"/><path d="M{x - q} {y - q}L{x + q} {y + q}M{x + q} {y - q}L{x - q} {y + q}" stroke="#fff" stroke-width="{r * .27:.0f}" stroke-linecap="round"/></g>'
def dim(i, x0, x1, y, col, w=10): return f'<g id="{i}"><path d="M{x0} {y}H{x1}M{x0} {y - 30}V{y + 30}M{x1} {y - 30}V{y + 30}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/></g>'


def form(T=2.6):
    c = B("v0101-br-j", T)
    rows = "".join(f'<g class="rw" id="r{i}"><text x="330" y="{y + 15}" font-size="44" style="fill:{INK}">{s}</text>{tick(f"t{i}", 262, y)}</g>' for i, (s, y) in enumerate((("Klinik dah siap", 740), ("Pintu dah ukur", 850), ("Tukang dah ikut", 960))))
    s = (f'<g id="pp"><rect x="180" y="540" width="720" height="640" rx="24" fill="{CR}"/><rect x="180" y="540" width="720" height="110" rx="24" fill="{YEL}"/><rect x="180" y="620" width="720" height="30" fill="{YEL}"/>'
         f'<text x="540" y="615" text-anchor="middle" font-size="48" style="fill:{INK}">Permohonan CKAPS</text>{rows}</g>'
         f'<g id="st"><g transform="rotate(-12 540 1060)"><rect x="235" y="975" width="610" height="170" rx="22" fill="{RD}" stroke="#fff" stroke-width="10"/><text x="540" y="1097" text-anchor="middle" font-size="112">REJECT</text></g></g>')
    c.scene("Semua dah buat", "Kenapa tak lulus?", s, T)
    c.ft("#pp", "y: 260, opacity: 0", "y: 0, opacity: 1", 0.35, 0.05)
    for i in range(3): pop(c, f"#t{i}", 0.35 + i * .22, 0.22)
    c.ft("#st", f"scale: 2.6, opacity: 0, {CEN}", "scale: 1, opacity: 1", 0.18, 1.35, "power4.in")
    c.j('tl.fromTo("#pp", { rotation: 0, transformOrigin: "50% 50%" }, { rotation: -1.5, duration: 0.06, repeat: 3, yoyo: true, immediateRender: false }, 1.54);')
    c.sfx("whoosh", 0, 0.35); [c.sfx("pop", 0.35 + i * .22, 0.3) for i in range(3)]; c.sfx("impact-bass-1", 1.5, 0.5); c.sfx("error", 1.55, 0.3)
    fin(c, "j", "1/1 b-roll: CKAPS reject")


def wall(x0=190, x1=890):
    """Front view: brick wall with an opening x0..x1; floor at 1150."""
    return (f'<rect x="40" y="520" width="1000" height="630" fill="#b9a488"/><g stroke="#a38e72" stroke-width="5">' + "".join(f'<path d="M40 {y}H1040"/>' for y in range(583, 1150, 63))
            + "".join(f'<path d="M{x} {y}V{y + 63}"/>' for k, y in enumerate(range(520, 1150, 63)) for x in range(90 + (k % 2) * 60, 1040, 120)) + f'</g><rect x="{x0}" y="640" width="{x1 - x0}" height="510" fill="#2a1d14"/><rect x="40" y="1150" width="1000" height="26" fill="#4b3625"/>')


FRAME = ('<g id="fr"><path d="M190 640H890V1150H832V698H248V1150H190Z" fill="#15171a" stroke="#6b727a" stroke-width="4"/></g>'
         '<g id="lf"><rect x="768" y="698" width="64" height="452" fill="#7a3a22" stroke="#4c2212" stroke-width="5"/><circle cx="782" cy="930" r="10" fill="#f5c22e"/></g>')


def opening(T=8.0):
    """anchors: 0.4 ukur · 1.6 '900 tu' · 3.0 'opening size' · 4.6 'tak termasuk' frame in · 6.0 pintu in · 6.8 shrink"""
    c = B("v0101-br-o", T)
    s = (wall() + FRAME + dim("d1", 190, 890, 820, YEL) + pill("n1", 540, 745, "900", 190)
         + dim("d2", 248, 768, 960, "#ff8d80") + pill("n2", 508, 1040, "Tak sampai 900", 380, RD, "#fff")
         + pill("k1", 540, 575, "Opening size", 340, "#fff") + pill("k2", 330, 575, "+ Frame", 230, "#fff") + pill("k3", 770, 575, "+ Daun pintu", 320, "#fff"))
    c.scene("Silap dekat sini", "Dia ukur opening", s, T)
    c.ft("#d1", "scaleX: 0, transformOrigin: '0% 50%'", "scaleX: 1", 0.8, 0.5, "power2.inOut"); pop(c, "#n1", 1.6); pop(c, "#k1", 3.0)
    c.j('tl.to("#k1", { opacity: 0, duration: 0.15 }, 4.5);')
    c.ft("#fr", "y: -700, opacity: 0", "y: 0, opacity: 1", 0.45, 4.6, "power3.in"); pop(c, "#k2", 4.95)
    c.ft("#lf", "x: 420, opacity: 0", "x: 0, opacity: 1", 0.4, 6.0); pop(c, "#k3", 6.25)
    c.ft("#d2", "scaleX: 1.34, opacity: 0, transformOrigin: '50% 50%'", "scaleX: 1, opacity: 1", 0.45, 6.8, "power2.inOut"); pop(c, "#n2", 7.1)
    c.sfx("whoosh", 0, 0.35); c.sfx("whoosh-short", 0.5, 0.3); c.sfx("pop", 1.6, 0.4); c.sfx("pop", 3.0, 0.3); c.sfx("impact-bass-2", 5.0, 0.4); c.sfx("impact-bass-2", 6.35, 0.35); c.sfx("error", 7.1, 0.35)
    fin(c, "o", "1/1 b-roll: opening size lawan bukaan bersih")


def chain(T=8.0):
    """anchors: 0.3 tukang · 2.6 klien · 5.0 scam"""
    c = B("v0101-br-l", T)
    hat = f'<path d="M-48 -98a48 46 0 0 1 96 0z" fill="{YEL}"/><rect x="-60" y="-102" width="120" height="14" rx="7" fill="{YEL}"/>'
    s = (f'<g id="a1"><g transform="translate(270 760)">{person("p1", 0, 0)}{hat}</g>{cross("x1", 372, 640)}</g>' + pill("t1", 270, 925, "Tak nak betulkan", 400, "#fff")
         + f'<g id="a2"><g transform="translate(810 760)">{person("p2", 0, 0)}</g>{cross("x2", 912, 640)}</g>' + pill("t2", 810, 925, "Tak nak bayar", 340, "#fff")
         + f'<g id="ar"><path d="M420 760H640M600 722L642 760L600 798" stroke="{YEL}" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
         + f'<g id="sc"><path d="M540 975L660 1180H420Z" fill="{RD}" stroke="#fff" stroke-width="8" stroke-linejoin="round"/><text x="540" y="1152" text-anchor="middle" font-size="108">!</text></g>' + pill("t3", 540, 1225, "Dua-dua rasa kena scam", 560, RD, "#fff"))
    c.scene("Salah ukur punya pasal", "Jadi gaduh", s, T)
    for n, t in ((1, 0.3), (2, 2.6)):
        c.ft(f"#a{n}", "y: 120, opacity: 0", "y: 0, opacity: 1", 0.4, t); pop(c, f"#t{n}", t + .35); pop(c, f"#x{n}", t + .6)
        c.sfx("whoosh-short", t, 0.3); c.sfx("pop", t + .35, 0.3); c.sfx("error", t + .6, 0.25)
    c.ft("#ar", "scaleX: 0, transformOrigin: '0% 50%'", "scaleX: 1", 0.3, 2.35)
    c.ft("#sc", f"scale: 0, rotation: -20, {CEN}", "scale: 1, rotation: 0", 0.4, 5.0, "back.out(2.2)"); pop(c, "#t3", 5.3)
    c.sfx("impact-bass-1", 5.0, 0.45); c.sfx("pop", 5.3, 0.35)
    fin(c, "l", "1/1 b-roll: tukang dengan klien")


def clear(T=4.0):
    """anchors: 0.3 opening ✗ · 1.5 'clear' ✓"""
    c = B("v0101-br-b", T)
    s = (wall() + FRAME + dim("d1", 190, 890, 790, "#ff8d80") + cross("x1", 540, 790, 44) + pill("k1", 540, 575, "Bukan opening size", 440, "#fff")
         + f'<rect id="gl" x="248" y="860" width="520" height="290" fill="{GR}" opacity=".55"/>' + dim("d2", 248, 768, 960, "#7fe0a4", 14) + pill("n2", 508, 1060, "Bukaan bersih", 360, GR, "#fff"))
    c.scene("Bagitahu tukang", "Ukur yang ni", s, T)
    c.ft("#d1", "opacity: 0", "opacity: 1", 0.2, 0.2); pop(c, "#k1", 0.25); pop(c, "#x1", 0.55)
    c.ft("#gl", "scaleX: 0, transformOrigin: '50% 50%'", "scaleX: 1", 0.4, 1.5); c.ft("#d2", "scaleX: 0, transformOrigin: '50% 50%'", "scaleX: 1", 0.45, 1.5); pop(c, "#n2", 1.85)
    c.sfx("whoosh", 0, 0.35); c.sfx("error", 0.55, 0.25); c.sfx("whoosh-short", 1.5, 0.35); c.sfx("chime", 1.85, 0.4)
    fin(c, "b", "1/1 b-roll: ukur bukaan bersih")


def counter(i, x, y, k=1.0):
    return (f'<g id="{i}"><g transform="translate({x} {y}) scale({k})"><path d="M-190 -60H120Q190 -60 190 10V150Q190 190 150 190H-190Z" fill="#eef1f2"/><path d="M-190 -60H120Q190 -60 190 10V34H-190Z" fill="#fff"/>'
            '<path d="M-205 34H196Q214 34 214 52V72H-205Z" fill="#d9a05c"/><path d="M-205 72H214" stroke="#a87336" stroke-width="5"/></g></g>')


def same(T=8.0):
    """anchors: 0.4 pernah buat Terengganu · 2.6 klien Seri Iskandar · 4.4 bentuk · 5.2 warna · 6.4 sizing"""
    c = B("v0101-br-m", T)
    s = ('<rect x="40" y="500" width="480" height="480" rx="28" fill="#00000055"/><g id="rt"><rect x="560" y="500" width="480" height="480" rx="28" fill="#00000055"/></g>'
         + counter("c1", 276, 720, .98) + counter("c2", 796, 720, .98) + pill("k1", 280, 560, "Terengganu", 330) + pill("k2", 800, 560, "Seri Iskandar", 370)
         + pill("v1", 280, 1055, "Bentuk sama", 350, "#fff") + pill("v2", 800, 1055, "Warna sama", 350, "#fff") + pill("v3", 540, 1160, "Saiz ikut ruang site", 500, GR, "#fff"))
    c.scene("Klien request", "Kaunter yang sama", s, T)
    c.ft("#c1", f"scale: 0.6, opacity: 0, {CEN}", "scale: 1, opacity: 1", 0.4, 0.3, "back.out(1.8)"); pop(c, "#k1", 0.5)
    c.ft("#rt", "opacity: 0", "opacity: 1", 0.25, 2.5); c.ft("#c2", "x: -520, opacity: 0", "x: 0, opacity: 1", 0.55, 2.6, "power3.inOut"); pop(c, "#k2", 3.1)
    pop(c, "#v1", 4.4); pop(c, "#v2", 5.2); pop(c, "#v3", 6.4)
    c.sfx("whoosh", 0, 0.35); c.sfx("pop", 0.5, 0.35); c.sfx("whoosh-cinematic", 2.5, 0.3); c.sfx("pop", 3.1, 0.35); c.sfx("pop", 4.4, 0.35); c.sfx("pop", 5.2, 0.35); c.sfx("chime", 6.4, 0.35)
    fin(c, "m", "1/1 b-roll: kaunter sama")


def lane(T=4.4):
    """Plan view. anchors: 0.3 laluan · 2.2 '1200'"""
    c = B("v0101-br-w", T)
    ch = (f'<g id="wc"><circle cx="0" cy="-52" r="26" fill="{YEL}"/><path d="M-10 -20V30H34L54 84" stroke="{YEL}" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-30 4A52 52 0 1 0 42 62" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round"/></g>')
    s = ('<rect x="90" y="510" width="900" height="690" rx="18" fill="#a9825a"/><g stroke="#94704b" stroke-width="5">' + "".join(f'<path d="M{x} 510V1200"/>' for x in range(190, 990, 100)) + '</g>'
         '<rect x="90" y="510" width="40" height="690" fill="#efe3cf"/><path id="ct" d="M640 620H990V1100H760Q640 1100 640 980Z" fill="#fff" stroke="#d9a05c" stroke-width="34"/><text x="835" y="875" text-anchor="middle" font-size="46" style="fill:#15171a">Kaunter</text>'
         f'<g transform="translate(372 1040)">{ch}</g>' + dim("d1", 145, 608, 790, GR, 14) + pill("n1", 376, 715, "1,200 mm", 290, GR, "#fff"))
    c.scene("Laluan kena lepas", "Minimum 1,200", s, T)
    c.ft("#ct", "x: 380", "x: 0", 0.45, 0.2); c.ft("#wc", "y: 260, opacity: 0", "y: 0, opacity: 1", 1.3, 0.7, "power2.out")
    c.ft("#d1", "scaleX: 0, transformOrigin: '0% 50%'", "scaleX: 1", 0.4, 2.0); pop(c, "#n1", 2.25)
    c.sfx("whoosh", 0, 0.4); c.sfx("whoosh-short", 2.0, 0.3); c.sfx("chime", 2.25, 0.4)
    fin(c, "w", "1/1 b-roll: laluan 1200")


def shop(i, x, y, col, name, icon):
    return (f'<g id="{i}"><rect x="{x - 140}" y="{y}" width="280" height="250" rx="12" fill="{CR}"/><path d="M{x - 160} {y}H{x + 160}L{x + 140} {y + 66}H{x - 140}Z" fill="{col}"/><rect x="{x - 104}" y="{y + 96}" width="92" height="96" rx="8" fill="#a9d4ea"/>'
            f'<rect x="{x + 16}" y="{y + 96}" width="88" height="154" fill="#7a4a2c"/><circle cx="{x}" cy="{y - 62}" r="56" fill="#fff"/>{icon}</g>' + pill(i + "t", x, y + 300, name, 250, "#fff"))


def places(T=10.0):
    """anchors: 0.4 klinik · 4.0 selain klinik · 6.0 spa · 7.4 butik"""
    c = B("v0101-br-p", T)
    ic = {"k": lambda x, y: f'<path d="M{x - 11} {y - 34}H{x + 11}V{y - 11}H{x + 34}V{y + 11}H{x + 11}V{y + 34}H{x - 11}V{y + 11}H{x - 34}V{y - 11}H{x - 11}Z" fill="{RD}"/>',
          "s": lambda x, y: f'<path d="M{x} {y - 36}Q{x + 26} {y} {x} {y + 30}Q{x - 26} {y} {x} {y - 36}Z" fill="{GR}"/><path d="M{x - 38} {y - 8}Q{x - 30} {y + 30} {x} {y + 30}Q{x + 30} {y + 30} {x + 38} {y - 8}Q{x + 14} {y} {x} {y + 30}Q{x - 14} {y} {x - 38} {y - 8}Z" fill="#3aa667"/>',
          "b": lambda x, y: f'<path d="M{x - 28} {y - 12}H{x + 28}L{x + 34} {y + 34}H{x - 34}Z" fill="#c05a86"/><path d="M{x - 14} {y - 8}V{y - 22}a14 14 0 0 1 28 0V{y - 8}" stroke="#c05a86" stroke-width="7" fill="none"/>'}
    s = '<g transform="translate(97 86) scale(.82)">' + (shop("s1", 540, 600, "#d98a63", "Klinik", ic["k"](540, 538)) + shop("s2", 290, 1000, "#3aa667", "Spa", ic["s"](290, 938)) + shop("s3", 790, 1000, "#c05a86", "Butik", ic["b"](790, 938))) + "</g>"
    c.scene("Nak renovate?", "Kita boleh bantu", s, T)
    for n, t in ((1, 0.4), (2, 6.0), (3, 7.4)):
        c.ft(f"#s{n}", "scale: 0, transformOrigin: '50% 100%'", "scale: 1", 0.4, t, "back.out(1.9)"); pop(c, f"#s{n}t", t + .2); c.sfx("pop", t, 0.4)
    c.sfx("whoosh", 0, 0.35); c.sfx("chime", 7.6, 0.3)
    fin(c, "p", "1/1 b-roll: klinik, spa, butik")


F = {"j": form, "o": opening, "l": chain, "b": clear, "m": same, "w": lane, "p": places}

if __name__ == "__main__":
    for x in sys.argv[1:] or F: F[x]()
