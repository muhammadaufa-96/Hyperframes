"""11/12 kit: usual BangFasz style (boxed captions, yellow wipes, SFX on every move) + graphics for the 6 contents."""
import json, re, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2111")
from kit21 import V21, ICON, esc, Y, G, R
import gen

W = "/home/user/Hyperframes/f1112d"
F = "../assets/footage/f1112d/"
END = 3.2

ICON.update({
    "pin2": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" fill="currentColor"/><circle cx="12" cy="9" r="2.6" fill="#15171a"/></svg>',
    "bowl": '<svg viewBox="0 0 24 24"><path d="M2 11h20a10 8 0 0 1-20 0z" fill="currentColor"/><path d="M8 3c-1 2 1 3 0 5M12 2c-1 2 1 3 0 6M16 3c-1 2 1 3 0 5" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round"/><rect x="7" y="19" width="10" height="2.5" rx="1" fill="currentColor"/></svg>',
    "tooth": '<svg viewBox="0 0 24 24"><path d="M7 2c-3 0-5 2-5 6 0 3 1 5 2 7l1.5 6c.3 1.2 2 1.2 2.3 0L9 16c.3-1.4 2-1.4 2.3 0h1.4c.3-1.4 2-1.4 2.3 0l1.2 5c.3 1.2 2 1.2 2.3 0L20 15c1-2 2-4 2-7 0-4-2-6-5-6-2 0-3 1-5 1S9 2 7 2z" fill="currentColor"/></svg>',
    "layers": '<svg viewBox="0 0 24 24"><path d="M12 2l10 5-10 5L2 7z" fill="currentColor"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5" stroke="currentColor" stroke-width="2.2" fill="none" stroke-linejoin="round"/></svg>',
    "wave": '<svg viewBox="0 0 24 24"><path d="M2 8c3-3 5-3 8 0s5 3 8 0 3-2 4-1M2 14c3-3 5-3 8 0s5 3 8 0 3-2 4-1" stroke="currentColor" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>',
    "drop": '<svg viewBox="0 0 24 24"><path d="M12 2s-7 8-7 13a7 7 0 0 0 14 0c0-5-7-13-7-13z" fill="currentColor"/></svg>',
    "shield": '<svg viewBox="0 0 24 24"><path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z" fill="currentColor"/><path d="M8 12l3 3 5-6" stroke="#15171a" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "x": '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/></svg>',
    "hammer": ICON.get("hammer", '<svg viewBox="0 0 24 24"><path d="M3 21l9-9 2 2-9 9z" fill="currentColor"/></svg>'),
    "star": '<svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.4 7 .7-5.3 4.7 1.6 6.9L12 17.3 5.8 20.7l1.6-6.9L2.1 9.1l7-.7z" fill="currentColor"/></svg>',
    "door": '<svg viewBox="0 0 24 24"><path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17z" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="15" cy="12.5" r="1.4" fill="currentColor"/></svg>',
    "cabinet": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="1.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M3 11h18M10 7.5h4M10 15h4" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>',
})

gen.CSS += r"""
/* ---------- 11/12 kit ---------- */
.pn2 { position: absolute; left: 0; right: 0; display: flex; justify-content: center; }
.pn2 > div { display: flex; align-items: center; gap: 14px; background: #fff; color: #15171a; border-radius: 999px; padding: 12px 34px 12px 14px; font-weight: 800; font-size: 46px; text-transform: uppercase; box-shadow: 0 16px 40px rgba(0,0,0,0.45); }
.pn2 .ico { width: 66px; height: 66px; border-radius: 50%; background: #ff3b3b; color: #fff; padding: 12px; }
.pn2 small { font-weight: 600; font-size: 32px; color: #555; text-transform: none; }

.vs3 { position: absolute; left: 50px; right: 50px; top: 280px; display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.vs3-c { position: relative; background: rgba(14,16,20,0.9); border-radius: 26px; padding: 22px 18px 24px; display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center; border-top: 10px solid; box-shadow: 0 20px 50px rgba(0,0,0,0.5); }
.vs3-c .ico { width: 88px; height: 88px; border-radius: 50%; padding: 18px; color: #fff; }
.vs3-c b { font-weight: 800; font-size: 44px; line-height: 1.02; text-transform: uppercase; }
.vs3-c span { font-weight: 600; font-size: 28px; line-height: 1.2; color: #d9dadc; }
.vs3-c em { font-style: normal; font-weight: 800; font-size: 26px; text-transform: uppercase; border-radius: 999px; padding: 6px 16px; margin-top: 4px; }
.vs3-x { position: absolute; left: 50%; top: 120px; width: 96px; height: 96px; margin-left: -48px; border-radius: 50%; background: #f5c22e; color: #15171a; font-weight: 800; font-size: 40px; display: flex; align-items: center; justify-content: center; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
.vs3-no { position: absolute; inset: -6px; border: 8px solid #ff3b3b; border-radius: 30px; }

.qz { position: absolute; left: 70px; right: 70px; top: 270px; background: rgba(14,16,20,0.9); border-radius: 28px; padding: 24px 26px 28px; box-shadow: 0 24px 60px rgba(0,0,0,0.5); border: 2px solid rgba(255,255,255,0.14); }
.qz-q { display: flex; align-items: center; gap: 14px; font-weight: 800; font-size: 50px; line-height: 1.05; text-transform: uppercase; color: #fff; }
.qz-q .ico { width: 64px; height: 64px; border-radius: 50%; background: #f5c22e; color: #15171a; padding: 13px; }
.qz-o { position: relative; display: flex; align-items: center; gap: 18px; margin-top: 16px; background: rgba(255,255,255,0.08); border: 3px solid rgba(255,255,255,0.18); border-radius: 18px; padding: 12px 20px; font-weight: 800; font-size: 42px; color: #fff; text-transform: uppercase; }
.qz-o i { width: 52px; height: 52px; border-radius: 12px; background: rgba(255,255,255,0.16); font-style: normal; font-size: 30px; display: flex; align-items: center; justify-content: center; flex: none; }
.qz-o.ok i { background: #20b26b; }
.qz-o .bad { position: absolute; left: 18px; right: 18px; top: 50%; height: 6px; margin-top: -3px; background: #ff3b3b; border-radius: 3px; transform-origin: left center; transform: scaleX(0); }

.rn { position: absolute; inset: 0; overflow: hidden; }
.rn i { position: absolute; top: -200px; width: 4px; height: 120px; border-radius: 2px; background: linear-gradient(180deg, rgba(190,220,255,0) 0%, rgba(190,220,255,0.75) 100%); transform: rotate(12deg); }
.rn-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,20,40,0.55) 0%, rgba(10,20,40,0.1) 60%); }

.sc { position: absolute; left: 50px; right: 50px; top: 300px; display: flex; flex-direction: column; align-items: center; gap: 18px; }
.sc-q { font-weight: 800; font-size: 60px; text-transform: uppercase; color: #fff; text-shadow: 0 5px 0 rgba(0,0,0,0.35), 0 0 30px rgba(0,0,0,0.6); }
.sc-row { display: flex; gap: 10px; background: rgba(14,16,20,0.85); border-radius: 22px; padding: 14px; }
.sc-row div { width: 80px; height: 96px; border-radius: 14px; background: rgba(255,255,255,0.12); display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 44px; color: #fff; }

.ab { position: absolute; left: 0; right: 0; top: 290px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.ab-t { display: flex; align-items: center; gap: 30px; font-weight: 800; font-size: 108px; line-height: 1; text-transform: uppercase; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,0.35), 0 0 30px rgba(0,0,0,0.6); }
.ab-t .z { color: #f5c22e; }
.ab-s { display: flex; gap: 10px; flex-wrap: wrap; justify-content: center; max-width: 960px; }
.ab-s span { font-weight: 800; font-size: 32px; text-transform: uppercase; color: #15171a; background: #fff; border-radius: 12px; padding: 6px 16px; }
.ab-s span.y { background: #f5c22e; }

.mtg { position: absolute; left: 0; right: 0; display: flex; justify-content: center; }
.mtg div { display: flex; align-items: center; gap: 14px; background: rgba(14,16,20,0.86); border-left: 8px solid #f5c22e; border-radius: 14px; padding: 12px 28px 12px 16px; font-weight: 800; font-size: 50px; text-transform: uppercase; color: #fff; box-shadow: 0 16px 40px rgba(0,0,0,0.45); }
.mtg .ico { width: 56px; height: 56px; color: #f5c22e; }
.mtg small { font-weight: 800; font-size: 30px; color: #15171a; background: #f5c22e; border-radius: 8px; padding: 2px 10px; }
"""


def tmap(w):
    """v1 A-roll time -> current A-roll time (after the second-pass DROPS). Times inside a drop land on the join."""
    import os
    p1 = f"{W}/edit/segs_{w}_v1.json"
    if not os.path.exists(p1):
        f = lambda t: t
        f.dropped = lambda t: False
        return f
    v1 = json.load(open(p1))["segments"]; nw = json.load(open(f"{W}/edit/segs_{w}.json"))["segments"]

    def src(t):
        s = next((x for x in v1 if x["out_in"] - 1e-6 <= t < x["out_out"]), v1[-1] if t >= v1[-1]["out_out"] else v1[0])
        return s["clip"], s["src_in"] + t - s["out_in"]

    def f(t):
        clip, st = src(t)
        for x in nw:
            if x["clip"] == clip and x["src_in"] - 0.02 <= st <= x["src_out"] + 0.02:
                return round(x["out_in"] + max(0.0, st - x["src_in"]), 3)
        nxt = sorted((x for x in nw if x["clip"] == clip and x["src_in"] > st), key=lambda x: x["src_in"])
        return nxt[0]["out_in"] if nxt else nw[-1]["out_out"]

    def dropped(t):
        clip, st = src(t)
        return not any(x["clip"] == clip and x["src_in"] - 0.02 <= st <= x["src_out"] + 0.02 for x in nw)
    f.dropped = dropped
    return f


def load_words(w, fix, extra=(), side=True):
    out = []
    M = tmap(w)
    for x in json.load(open(f"{W}/winA/{w}/words.json")):
        k = round(x["start"], 2)
        t = fix.get(k, x["text"]) if k in fix else x["text"]
        if t is None or M.dropped(x["start"] + 0.04):
            continue
        x = dict(x, start=M(x["start"]), end=M(x["end"]))
        if side:
            t = re.sub(r"(?i)\bside\b", "site", t)
        out.append([t, x["start"], x["end"]])
    out += [list(e) for e in extra]
    out.sort(key=lambda v: v[1])
    for i in range(len(out) - 1):
        out[i][2] = min(out[i][2], out[i + 1][1])
    return out


def norm(s):
    return re.sub(r"[^\w'-]", "", s).lower()


def at(ws, tok, after=0.0):
    for x in ws:
        if x[1] >= after and norm(x[0]) == tok.lower():
            return x[1]
    raise KeyError(f"{tok} after {after}")


class V12(V21):
    def broll_snd(self, name, start, dur, media_start, label=None, vol=0.12, zoom=(1.04, 1.12), track=1):
        w = self.uid("bw"); v = self.uid("bv")
        self.layers.append(f'<div class="cam" id="{w}"><video id="{v}" class="clip" src="{F}broll_{name}.mp4" playsinline data-has-audio="true" '
                           f'data-volume="{vol}" data-start="{start:.3f}" data-duration="{dur:.3f}" data-media-start="{media_start:.3f}" data-track-index="{track}"></video></div>')
        self.js.append(f'tl.fromTo("#{w}", {{ scale: {zoom[0]} }}, {{ scale: {zoom[1]}, duration: {dur:.3f}, ease: "none" }}, {start:.3f});')
        self.sfx("whoosh-short", start - 0.05, 0.25)
        if label:
            self.chip(label, start + 0.15, dur - 0.2, x=70, y=320, yellow=True)

    def pin2(self, place, sub, start, dur, top=470):
        p = self.uid("pn")
        self.layers.append(f'<section id="{p}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                           f'<div class="pn2" style="top:{top}px"><div id="{p}b">{self.ico("pin2")}{esc(place)}<small>{esc(sub)}</small></div></div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{p}b", {{ y: -90, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "bounce.out" }}, {start:.3f});')
        J(f'tl.fromTo("#{p}b .ico", {{ scale: 0 }}, {{ scale: 1, duration: 0.35, ease: "back.out(3)" }}, {start + 0.3:.3f});')
        J(f'tl.to("#{p}b", {{ opacity: 0, y: -20, duration: 0.2 }}, {start + dur - 0.2:.3f});')
        self.sfx("pop", start + 0.3, 0.45)

    def mtag(self, text, start, dur, icon="star", top=330, small=None):
        m = self.uid("mt")
        sm = f"<small>{esc(small)}</small>" if small else ""
        self.layers.append(f'<section id="{m}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="7">'
                           f'<div class="mtg" style="top:{top}px"><div id="{m}b">{self.ico(icon)}{esc(text)}{sm}</div></div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{m}b", {{ x: -700, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.4, ease: "expo.out" }}, {start:.3f});')
        J(f'tl.fromTo("#{m}b .ico", {{ rotation: -60, scale: 0 }}, {{ rotation: 0, scale: 1, duration: 0.35, ease: "back.out(3)" }}, {start + 0.15:.3f});')
        J(f'tl.to("#{m}b", {{ x: 700, opacity: 0, duration: 0.25, ease: "power2.in" }}, {start + dur - 0.25:.3f});')
        self.sfx("whoosh-short", start - 0.03, 0.3); self.sfx("pop", start + 0.15, 0.3)

    def versus(self, start, end, a, b, t_a, t_b, t_no=None, t_win=None):
        """a/b: (title, sub, chip, colour, icon). t_no strikes card a; t_win pops card b."""
        k = self.uid("vs")
        def card(i, c):
            t, s, chip, col, ic = c
            no = f'<div class="vs3-no" id="{k}n"></div>' if i == 0 else ""
            return (f'<div class="vs3-c" id="{k}c{i}" style="border-color:{col}"><span class="ico" style="background:{col}">{ICON[ic]}</span>'
                    f'<b>{t}</b><span>{esc(s)}</span><em id="{k}e{i}" style="background:{col};color:{"#15171a" if col == Y else "#fff"}">{esc(chip)}</em>{no}</div>')
        self.layers.append(f'<section id="{k}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                           f'<div class="vs3">{card(0, a)}{card(1, b)}<div class="vs3-x" id="{k}x">VS</div></div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{k}c0", {{ x: -600, rotation: -8, opacity: 0 }}, {{ x: 0, rotation: 0, opacity: 1, duration: 0.5, ease: "back.out(1.6)" }}, {t_a:.3f});')
        J(f'tl.fromTo("#{k}c1", {{ x: 600, rotation: 8, opacity: 0 }}, {{ x: 0, rotation: 0, opacity: 1, duration: 0.5, ease: "back.out(1.6)" }}, {t_b:.3f});')
        J(f'tl.fromTo("#{k}x", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.4, ease: "back.out(3)" }}, {max(t_a, t_b) + 0.3:.3f});')
        for i, t in ((0, t_a), (1, t_b)):
            J(f'tl.fromTo("#{k}e{i}", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {t + 0.4:.3f});')
        self.sfx("whoosh-short", t_a, 0.4); self.sfx("whoosh", t_b, 0.4); self.sfx("pop", max(t_a, t_b) + 0.3, 0.35)
        if t_no:
            J(f'tl.fromTo("#{k}n", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power4.in" }}, {t_no:.3f});')
            J(f'tl.to("#{k}c0", {{ opacity: 0.55, scale: 0.94, duration: 0.3 }}, {t_no + 0.2:.3f});')
            self.sfx("error", t_no, 0.3)
        if t_win:
            J(f'tl.to("#{k}c1", {{ scale: 1.06, duration: 0.3, ease: "back.out(2)" }}, {t_win:.3f});')
            self.sfx("chime", t_win, 0.35)
        J(f'tl.to("#{k} .vs3", {{ opacity: 0, y: -30, duration: 0.25 }}, {end - 0.25:.3f});')

    def quiz(self, start, end, q, opts, t_opts, t_ans, ans, icon="wave"):
        k = self.uid("qz")
        oo = "".join(f'<div class="qz-o" id="{k}o{i}"><i>{chr(65 + i)}</i>{esc(o)}{"" if i == ans else f"<div class=bad id={k}b{i}></div>"}</div>' for i, o in enumerate(opts))
        self.layers.append(f'<section id="{k}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                           f'<div class="qz" id="{k}m"><div class="qz-q">{self.ico(icon)}{esc(q)}</div>{oo}</div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{k}m", {{ y: -40, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }}, {start:.3f});')
        self.sfx("whoosh-short", start, 0.35)
        for i, t in enumerate(t_opts):
            J(f'tl.fromTo("#{k}o{i}", {{ x: -50, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {t:.3f});')
            self.sfx("click", t, 0.3)
        if t_ans is not None:
            for i in range(len(opts)):
                if i != ans:
                    J(f'tl.to("#{k}b{i}", {{ scaleX: 1, duration: 0.25, ease: "power2.out" }}, {t_ans:.3f});')
                    J(f'tl.to("#{k}o{i}", {{ opacity: 0.4, duration: 0.25 }}, {t_ans + 0.1:.3f});')
            J(f'tl.to("#{k}o{ans}", {{ backgroundColor: "#20b26b", borderColor: "#20b26b", scale: 1.05, duration: 0.3, ease: "back.out(2)" }}, {t_ans + 0.2:.3f});')
            J(f'tl.set("#{k}o{ans}", {{ className: "qz-o ok" }}, {t_ans + 0.2:.3f});')
            self.sfx("error", t_ans, 0.2); self.sfx("chime", t_ans + 0.2, 0.4)
        J(f'tl.to("#{k}m", {{ opacity: 0, y: -24, duration: 0.25 }}, {end - 0.25:.3f});')

    def rain(self, start, dur, n=46):
        r = self.uid("rn")
        drops = []
        for i in range(n):
            x = (i * 241) % 1180 - 60
            h = 80 + (i * 37) % 90
            drops.append(f'<i id="{r}d{i}" style="left:{x}px;height:{h}px;opacity:{0.35 + (i * 13 % 50) / 100:.2f}"></i>')
        self.layers.append(f'<section id="{r}" class="clip" data-start="{start:.3f}" data-duration="{dur:.3f}" data-track-index="3">'
                           f'<div class="rn" id="{r}m"><div class="rn-sh"></div>{"".join(drops)}</div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{r}m", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {start:.3f});')
        for i in range(n):
            sp = 0.55 + (i * 7 % 10) / 25
            off = (i * 0.137) % sp
            reps = int((dur + off) / sp) + 1
            J(f'tl.fromTo("#{r}d{i}", {{ y: 0, x: 0 }}, {{ y: 2300, x: -460, duration: {sp:.3f}, ease: "none", repeat: {reps} }}, {start - off:.3f});')
        J(f'tl.to("#{r}m", {{ opacity: 0, duration: 0.4 }}, {start + dur - 0.4:.3f});')

    def scale10(self, start, end, t_go, q="Bagi markah"):
        k = self.uid("sc")
        cells = "".join(f'<div id="{k}n{i}">{i + 1}</div>' for i in range(10))
        self.layers.append(f'<section id="{k}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                           f'<div class="sc"><div class="sc-q" id="{k}q">{esc(q)}</div><div class="sc-row" id="{k}r">{cells}</div></div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{k}q", {{ y: -30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {start:.3f});')
        J(f'tl.fromTo("#{k}r", {{ scaleX: 0.3, opacity: 0 }}, {{ scaleX: 1, opacity: 1, duration: 0.4, ease: "expo.out" }}, {start + 0.1:.3f});')
        for i in range(10):
            col = "#ff3b3b" if i < 4 else ("#ff8a00" if i < 7 else Y)
            J(f'tl.to("#{k}n{i}", {{ backgroundColor: "{col}", color: "#15171a", scale: 1.12, duration: 0.12 }}, {t_go + i * 0.1:.3f});')
            J(f'tl.to("#{k}n{i}", {{ scale: 1, duration: 0.15 }}, {t_go + i * 0.1 + 0.12:.3f});')
        J(f'tl.to("#{k}n9", {{ scale: 1.3, duration: 0.3, ease: "back.out(3)" }}, {t_go + 1.1:.3f});')
        self.sfx("pop", start, 0.3); self.sfx("riser", t_go, 0.2, dur=1.0); self.sfx("sparkle", t_go + 1.1, 0.4)
        J(f'tl.to("#{k} .sc > *", {{ opacity: 0, y: -24, duration: 0.25 }}, {end - 0.25:.3f});')

    def atoz(self, start, end, steps, at_steps, t_z):
        k = self.uid("az")
        ss = "".join(f'<span id="{k}s{i}" class="{"y" if i == len(steps) - 1 else ""}">{esc(s)}</span>' for i, s in enumerate(steps))
        self.layers.append(f'<section id="{k}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                           f'<div class="ab"><div class="ab-t" id="{k}t"><span id="{k}a">A</span><span id="{k}to">TO</span><span class="z" id="{k}z">Z</span></div>'
                           f'<div class="ab-s">{ss}</div></div></section>')
        J = self.js.append
        J(f'tl.fromTo("#{k}a", {{ x: -400, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "expo.out" }}, {start:.3f});')
        J(f'tl.fromTo("#{k}to", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)" }}, {start + 0.15:.3f});')
        J(f'tl.fromTo("#{k}z", {{ x: 400, opacity: 0, rotation: 20 }}, {{ x: 0, opacity: 1, rotation: 0, duration: 0.45, ease: "back.out(2)" }}, {t_z:.3f});')
        self.sfx("whoosh-short", start, 0.35); self.sfx("impact-bass-2", t_z, 0.35, dur=0.8)
        for i, t in enumerate(at_steps):
            J(f'tl.fromTo("#{k}s{i}", {{ y: 30, opacity: 0, scale: 0.6 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }}, {t:.3f});')
            self.sfx("pop" if i < len(steps) - 1 else "chime", t, 0.3)
        J(f'tl.to("#{k} .ab > *", {{ opacity: 0, y: -24, duration: 0.25, stagger: 0.04 }}, {end - 0.3:.3f});')


def base(w, cid, fix, extra=()):
    segs = json.load(open(f"{W}/edit/segs_{w}.json"))
    A = segs["duration"]
    c = V12(cid, A + END)
    c.setup(A, segs)
    c.aroll(F + f"aroll_{w}.mp4", [(0.0, A, 0.0)])
    c.shade(0, A)
    return c, A, load_words(w, fix, extra)


def finish(c, w, A, ws, hot, title, cid, hide=()):
    c.image(F + f"last_{w}.jpg", A, END, zoom=(1.0, 1.06))
    c.end_card("bangfasz", 'Follow<em>for more</em>', "Renovation · Business · Life", "+ Follow bangfasz", A, END, logo=None)
    c.captions_box(ws, hot, hide=[(A, A + END)] + list(hide))
    c.write(f"/home/user/Hyperframes/compositions/{cid}.html", title)
