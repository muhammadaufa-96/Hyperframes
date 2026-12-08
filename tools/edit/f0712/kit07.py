"""7/12 kit: founder-reference style (Drive: Raw video AI (test)/References video) on top of the 21/11 kit.
Header pill + progress, gold headlines with kicker, list cards with chips, big word behind the speaker (cutout),
white-outline hook, muted b-roll over every cut with a label, reference captions."""
import re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2111")
from kit21 import V21, ICON, esc, Y, G, R
import gen

GOLD = "linear-gradient(180deg, #fff2c2 0%, #f5c22e 45%, #c98a12 100%)"
ICON.update({
    "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M12 7v5l3.5 2" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>',
    "wrench": '<svg viewBox="0 0 24 24"><path d="M21 6.5a5 5 0 0 1-6.7 4.7L7 18.5a2.1 2.1 0 0 1-3-3l7.3-7.3A5 5 0 0 1 16.5 2l-3 3 1 3 3 1z" fill="currentColor"/></svg>',
    "mosque": '<svg viewBox="0 0 24 24"><path d="M12 3c3 2 5 4 5 7H7c0-3 2-5 5-7z M5 11h14v9H5z" fill="currentColor"/><rect x="10.5" y="14" width="3" height="6" fill="#15171a"/><path d="M2 20V9l1.5-2L5 9v11z M22 20V9l-1.5-2L19 9v11z" fill="currentColor"/></svg>',
    "hand": '<svg viewBox="0 0 24 24"><path d="M2 12l5-4 4 2 3-2 4 2 4 3-6 5-3-1-3 2-3-1z" fill="currentColor"/></svg>',
    "star": '<svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.4 7 .7-5.3 4.7 1.6 6.9L12 17.3 5.8 20.7l1.6-6.9L2.1 9.1l7-.7z" fill="currentColor"/></svg>',
    "door": '<svg viewBox="0 0 24 24"><path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17z" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="15" cy="12.5" r="1.4" fill="currentColor"/></svg>',
})

gen.CSS += r"""
/* ---------- 7/12 reference kit ---------- */
.rh { position: absolute; left: 0; right: 0; top: 236px; display: flex; flex-direction: column; align-items: center; gap: 8px; }
.rh-p { display: flex; align-items: center; gap: 10px; background: rgba(12,13,16,0.82); border: 1.5px solid rgba(255,255,255,0.16); border-radius: 999px; padding: 6px 18px 6px 6px; }
.rh-n { background: #f5c22e; color: #15171a; font-weight: 800; font-size: 22px; border-radius: 999px; padding: 3px 12px; }
.rh-t { font-weight: 800; font-size: 24px; letter-spacing: 0.06em; text-transform: uppercase; color: #fff; white-space: nowrap; }
.rh-b { width: 300px; height: 5px; border-radius: 3px; background: rgba(255,255,255,0.22); overflow: hidden; }
.rh-b i { display: block; height: 100%; background: #f5c22e; transform-origin: left center; transform: scaleX(0); }

.rhl { position: absolute; left: 50px; right: 50px; top: 318px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 6px; }
.rhl-k { display: flex; align-items: center; gap: 8px; font-weight: 800; font-size: 28px; letter-spacing: 0.12em; text-transform: uppercase; color: #fff; background: rgba(12,13,16,0.7); border-radius: 10px; padding: 6px 14px; }
.rhl-k .ico { width: 30px; height: 30px; color: #f5c22e; }
.rhl-t { font-weight: 800; font-size: 96px; line-height: 0.98; text-transform: uppercase; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,0.3), 0 0 36px rgba(0,0,0,0.55); }
.rhl-t .g { background: GOLDBG; -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; filter: drop-shadow(0 6px 0 rgba(0,0,0,0.35)); }
.rhl-t .r { color: #ff3b3b; }
.rhl-t span { display: inline-block; }

.bh { position: absolute; left: 0; right: 0; top: 250px; display: flex; justify-content: center; }
.bh span { display: inline-block; font-weight: 800; font-size: 250px; line-height: 0.9; letter-spacing: -0.02em; text-transform: uppercase; background: GOLDBG; -webkit-background-clip: text; background-clip: text; color: transparent; filter: drop-shadow(0 10px 0 rgba(0,0,0,0.3)); white-space: nowrap; }
.bh-k { position: absolute; left: 0; right: 0; top: 214px; text-align: center; font-weight: 800; font-size: 34px; letter-spacing: 0.16em; text-transform: uppercase; color: #fff; text-shadow: 0 3px 12px rgba(0,0,0,0.8); }

.dim { position: absolute; inset: 0; background: rgba(8,9,12,0.62); }
.ol video { filter: drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff); }

.rc { position: absolute; left: 70px; right: 70px; top: 300px; background: rgba(12,13,16,0.86); border: 1.5px solid rgba(255,255,255,0.14); border-radius: 24px; padding: 18px 22px 20px; box-shadow: 0 20px 56px rgba(0,0,0,0.5); }
.rc-h { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 26px; letter-spacing: 0.1em; text-transform: uppercase; color: #f5c22e; }
.rc-h .ico { width: 30px; height: 30px; }
.rc-r { display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-top: 14px; font-weight: 800; font-size: 40px; color: #fff; }
.rc-r .l { display: flex; align-items: center; gap: 14px; }
.rc-r .l i { width: 14px; height: 14px; border-radius: 50%; background: #f5c22e; flex: none; }
.rc-r .c { flex: none; background: #f5c22e; color: #15171a; font-size: 24px; letter-spacing: 0.06em; text-transform: uppercase; border-radius: 999px; padding: 6px 16px; }
.rc-r.a { color: #f5c22e; }
.rc-r.a .c { background: #20b26b; color: #fff; }

.bl { position: absolute; left: 70px; top: 318px; display: flex; align-items: center; gap: 10px; background: rgba(12,13,16,0.85); border-left: 6px solid #f5c22e; border-radius: 10px; padding: 8px 18px 8px 12px; font-weight: 800; font-size: 32px; letter-spacing: 0.06em; text-transform: uppercase; color: #fff; }
.bl .ico { width: 34px; height: 34px; color: #f5c22e; }

.sn { position: absolute; left: 0; right: 0; top: 318px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.sn-k { font-weight: 800; font-size: 26px; letter-spacing: 0.2em; text-transform: uppercase; color: #fff; text-shadow: 0 3px 12px rgba(0,0,0,0.8); }
.sn-r { display: flex; align-items: center; gap: 16px; }
.sn-n { background: #f5c22e; color: #15171a; font-weight: 800; font-size: 44px; border-radius: 12px; padding: 2px 14px; }
.sn-t { font-weight: 800; font-size: 80px; line-height: 1; text-transform: uppercase; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,0.3), 0 0 30px rgba(0,0,0,0.55); }
.sn-s { margin-top: 6px; font-weight: 800; font-size: 32px; color: #15171a; background: #fff; border-radius: 10px; padding: 4px 14px; }
""".replace("GOLDBG", GOLD)


class V07(V21):
    # camera: same alternation as camera21, but punch-ins skip the cutout windows and zoom_at is exposed
    def camera07(self, punches, quiet=()):
        z = 1.0; self.base = []
        for t, same in self.cuts:
            z = (1.08 if z == 1.0 else 1.0) if same else 1.0
            self.base.append((t, z))
        J = self.js.append
        J('tl.set("#acam", { scale: 1, transformOrigin: "50% 42%" }, 0);')
        for t, v in self.base:
            J(f'tl.set("#acam", {{ scale: {v} }}, {t:.3f});')
        for t, hold in punches:
            if any(a - 0.4 <= t <= b + 0.2 for a, b in quiet):
                continue
            z0 = self.zoom_at(t)
            nxt = min([c for c, _ in self.cuts if c > t] + [self.A])
            back = min(t + hold, nxt - 0.52)
            if back - t < 0.4:
                continue
            J(f'tl.to("#acam", {{ scale: {z0 + 0.12:.3f}, duration: 0.25, ease: "power3.out" }}, {t - 0.05:.3f});')
            J(f'tl.to("#acam", {{ scale: {z0}, duration: 0.4, ease: "power2.inOut" }}, {back:.3f});')

    def zoom_at(self, t):
        zz = 1.0
        for c, v in self.base:
            if c <= t:
                zz = v
        return zz

    def header(self, num, text, start, end):
        h = self.uid("rh")
        self.layers.append(f'<section id="{h}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="5">'
                           f'<div class="rh" id="{h}m"><div class="rh-p"><span class="rh-n">{esc(num)}</span><span class="rh-t">{esc(text)}</span></div>'
                           f'<div class="rh-b"><i id="{h}b"></i></div></div></section>')
        self.js.append(f'tl.fromTo("#{h}m", {{ y: -40, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "back.out(2)" }}, {start:.3f});')
        self.js.append(f'tl.fromTo("#{h}b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {end - start:.3f}, ease: "none" }}, {start:.3f});')

    def headline(self, kicker, title_html, start, dur, icon="star", top=318):
        h = self.uid("hl")
        words = re.split(r"(<br>)", title_html)
        parts, n = [], 0
        for w in words:
            if w == "<br>":
                parts.append("<br>"); continue
            for tok in re.findall(r'<span class="[gr]">.*?</span>|\S+', w):
                if tok.startswith("<span"):
                    parts.append(tok.replace("<span ", f'<span id="{h}w{n}" ', 1))
                else:
                    parts.append(f'<span id="{h}w{n}">{tok}</span>')
                parts.append(" "); n += 1
        kick = f'<div class="rhl-k" id="{h}k">{self.ico(icon)}{esc(kicker)}</div>' if kicker else ""
        self.layers.append(f'<section id="{h}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="6">'
                           f'<div class="rhl" style="top:{top}px">{kick}<div class="rhl-t">{"".join(parts)}</div></div></section>')
        J = self.js.append
        if kicker:
            J(f'tl.fromTo("#{h}k", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {start:.3f});')
        for i in range(n):
            J(f'tl.fromTo("#{h}w{i}", {{ opacity: 0, scale: 1.5, filter: "blur(8px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.28, ease: "power4.out" }}, {start + 0.08 + i * 0.07:.3f});')
        J(f'tl.to("#{h} .rhl > *", {{ opacity: 0, y: -24, filter: "blur(8px)", duration: 0.22, stagger: 0.03 }}, {start + dur - 0.25:.3f});')
        self.sfx("whoosh-short", start, 0.3)
        self.sfx("pop", start + 0.1, 0.25)

    def behind(self, word, start, dur, cutout, kicker=None, outline=False):
        """Big gold word between the footage and a cutout of the speaker. Cutout was cut from the A-roll at [start, start+dur]."""
        b = self.uid("bh")
        z = self.zoom_at(start + 0.01)
        kick = f'<div class="bh-k" id="{b}k">{esc(kicker)}</div>' if kicker else ""
        dim = f'<div class="dim" id="{b}d"></div>' if outline else ""
        self.layers.append(f'<section id="{b}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="4">'
                           f'{dim}{kick}<div class="bh"><span id="{b}w" style="font-size:{min(230, int(1280 / max(1, len(word))))}px">{esc(word)}</span></div></section>')
        w = self.uid("cw"); v = self.uid("cv")
        self.layers.append(f'<div class="cam{" ol" if outline else ""}" id="{w}" style="transform-origin:50% 42%">'
                           f'<video id="{v}" class="clip" src="{cutout}" muted playsinline data-start="{start:.3f}" data-duration="{dur:.3f}" '
                           f'data-media-start="0" data-track-index="5"></video></div>')
        J = self.js.append
        J(f'tl.set("#{w}", {{ scale: {z} }}, {start:.3f});')
        J(f'tl.to(".rh", {{ opacity: 0, duration: 0.15 }}, {start:.3f});')
        J(f'tl.to(".rh", {{ opacity: 1, duration: 0.25 }}, {start + dur - 0.1:.3f});')
        J(f'tl.fromTo("#{b}w", {{ y: 160, opacity: 0, scale: 0.7 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, {start + 0.05:.3f});')
        if kicker:
            J(f'tl.fromTo("#{b}k", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {start + 0.2:.3f});')
        if outline:
            J(f'tl.fromTo("#{b}d", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {start:.3f});')
        J(f'tl.to(["#{b}w", "#{b}k"], {{ opacity: 0, y: -40, duration: 0.25, ease: "power2.in" }}, {start + dur - 0.28:.3f});')
        if outline:
            J(f'tl.to("#{b}d", {{ opacity: 0, duration: 0.25 }}, {start + dur - 0.28:.3f});')
        self.sfx("whoosh-cinematic", start - 0.05, 0.35)
        self.sfx("impact-bass-1", start + 0.15, 0.4, dur=0.9)

    def rcard(self, head, rows, start, end, icon="wrench", top=300):
        """rows: [(text, chip_or_None, t, answer_bool)]"""
        k = self.uid("rc")
        rr = "".join(f'<div class="rc-r{" a" if a else ""}" id="{k}r{i}"><span class="l"><i></i>{esc(t)}</span>{f"<span class=c>{esc(c)}</span>" if c else ""}</div>'
                     for i, (t, c, tt, a) in enumerate(rows))
        self.layers.append(f'<section id="{k}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                           f'<div class="rc" id="{k}m" style="top:{top}px"><div class="rc-h">{self.ico(icon)}{esc(head)}</div>{rr}</div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{k}m", {{ y: -30, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }}, {start:.3f});')
        for i, (t, c, tt, a) in enumerate(rows):
            J(f'tl.fromTo("#{k}r{i}", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {tt:.3f});')
            if c:
                J(f'tl.fromTo("#{k}r{i} .c", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {tt + 0.15:.3f});')
            self.sfx("ping" if not a else "chime", tt, 0.3)
        J(f'tl.to("#{k}m", {{ opacity: 0, y: -20, duration: 0.22 }}, {end - 0.22:.3f});')
        self.sfx("whoosh-short", start, 0.3)

    def section(self, num, kicker, title, start, dur, sub=None):
        s = self.uid("sn")
        subh = f'<div class="sn-s" id="{s}s">{esc(sub)}</div>' if sub else ""
        self.layers.append(f'<section id="{s}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="6">'
                           f'<div class="sn"><div class="sn-k" id="{s}k">{esc(kicker)}</div><div class="sn-r" id="{s}r"><span class="sn-n">{esc(num)}</span>'
                           f'<span class="sn-t">{esc(title)}</span></div>{subh}</div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{s}k", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {start:.3f});')
        J(f'tl.fromTo("#{s}r", {{ opacity: 0, x: -80, filter: "blur(10px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.35, ease: "expo.out" }}, {start + 0.08:.3f});')
        if sub:
            J(f'tl.fromTo("#{s}s", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }}, {start + 0.45:.3f});')
        J(f'tl.to("#{s} .sn > *", {{ opacity: 0, y: -20, duration: 0.22, stagger: 0.03 }}, {start + dur - 0.25:.3f});')
        self.sfx("whoosh-short", start, 0.35); self.sfx("click", start + 0.1, 0.3)

    def broll07(self, src, start, dur, media_start, label=None, icon="wrench", zoom=(1.04, 1.12)):
        self.broll(src, start, dur, media_start=media_start, zoom=zoom, track=1)
        if label:
            l = self.uid("bl")
            self.layers.append(f'<section id="{l}" class="clip" data-start="{start + 0.1:.3f}" data-duration="{dur - 0.15:.3f}" data-track-index="7">'
                               f'<div class="bl" id="{l}m">{self.ico(icon)}{esc(label)}</div></section>')
            self.js.append(f'tl.fromTo("#{l}m", {{ x: -300, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "expo.out" }}, {start + 0.1:.3f});')
            self.js.append(f'tl.to("#{l}m", {{ opacity: 0, duration: 0.2 }}, {start + dur - 0.25:.3f});')
        self.sfx("whoosh-short", start - 0.05, 0.25)
