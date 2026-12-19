"""19/12: BangFasz talking head IMG_8076 (artis kena tipu kontraktor -> punca: percaya orang bukan ahli; site visit klinik PJ)
+ two news screenshots (IMG_8079 Safwan Nazri, IMG_8080 Nora Danish) shown as news cards.
Usual style: boxed captions, yellow wipe with labels, shake on problem moments, SFX on every move, no music.
usage: python3 -I build1912.py   (needs f1912/edit/segs_x.json, f1912/winA/x/words.json, assets/footage/f1912/*)"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
import kit1112 as k
from kit1112 import at, Y, G, R

k.W = "/home/user/Hyperframes/f1912"
k.F = F = "../assets/footage/f1912/"

k.gen.CSS += r"""
/* ---------- 19/12 news card ---------- */
.nw-dim { position: absolute; inset: 0; background: rgba(12,13,15,0.62); }
.nw { position: absolute; left: 90px; width: 900px; top: 250px; border-radius: 26px; overflow: hidden; background: #fff; border: 6px solid #fff; box-shadow: 0 30px 80px rgba(0,0,0,0.6); }
.nw img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: 50% 0%; }
.nwl { position: absolute; left: 110px; top: 182px; background: #ff3b3b; color: #fff; font-weight: 800; font-size: 34px; letter-spacing: 0.12em; text-transform: uppercase; padding: 8px 20px; border-radius: 10px; box-shadow: 0 10px 26px rgba(0,0,0,0.4); }
"""


def news(c, img, start, end, height, label="Berita"):
    n = c.uid("nw")
    c.layers.append(f'<section id="{n}" class="clip" data-start="{start:.3f}" data-duration="{end - start:.3f}" data-track-index="6">'
                    f'<div class="nw-dim" id="{n}d"></div><div class="nw" id="{n}c" style="height:{height}px"><img src="{F}{img}" alt=""></div>'
                    f'<span class="nwl" id="{n}k">{k.esc(label)}</span></section>')
    J = c.js.append
    J(f'tl.fromTo("#{n}d", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {start:.3f});')
    J(f'tl.fromTo("#{n}c", {{ y: 260, rotation: -7, opacity: 0 }}, {{ y: 0, rotation: -2, opacity: 1, duration: 0.5, ease: "back.out(1.6)" }}, {start:.3f});')
    J(f'tl.to("#{n}c", {{ scale: 1.04, duration: {end - start - 0.8:.3f}, ease: "none" }}, {start + 0.5:.3f});')
    J(f'tl.fromTo("#{n}k", {{ scale: 0, rotation: -12 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(3)" }}, {start + 0.35:.3f});')
    J(f'tl.to("#{n}k", {{ opacity: 0, duration: 0.2 }}, {end - 0.25:.3f});')
    J(f'tl.to("#{n}c", {{ y: -140, opacity: 0, duration: 0.25, ease: "power2.in" }}, {end - 0.25:.3f});')
    J(f'tl.to("#{n}d", {{ opacity: 0, duration: 0.25 }}, {end - 0.25:.3f});')
    c.sfx("whoosh", start - 0.05, 0.35); c.sfx("pop", start + 0.35, 0.35)


def build():
    cid = "v1912-artis-kena-tipu"
    fix = {4.69: "Safwan", 5.3: None, 5.51: None, 5.72: None, 23.33: "benda lain", 27.87: "Sambil", 31.15: "Petaling Jaya",
           45.14: "renovate", 48.02: "panggil", 62.58: "expertise", 72.19: None, 72.31: "CKAPS", 76.12: "pemerhatian",
           88.1: "Safwan", 90.1: None, 90.38: None, 90.62: None, 90.92: None, 100.62: "scammer-scammer",
           108.32: "diorang", 110.1: "periuk", 110.43: "nasi", 110.67: "diorang", 111.16: "diorang",
           131.71: "komen", 131.92: '"nak"', 132.72: "nanti", 132.89: None, 133.11: "aku",
           135.26: "perkongsian", 135.77: "aku", 135.81: "pada",
           141.04: "See", 141.32: "you", 141.48: "in", 141.57: "the next", 141.79: "video."}
    c, A, ws = k.base("x", cid, fix, extra=[("Assalamualaikum.", 141.98, 142.42)])
    T = lambda tok, after=0.0: at(ws, tok, after)
    # whisper capitalises words at its own segment starts: keep caps only after a full stop / question mark
    keep = {"Nora", "Danish,", "Safwan", "Petaling", "Petaling Jaya", "CKAPS", "Assalamualaikum.", "See"}
    for i in range(1, len(ws)):
        w, prev = ws[i][0], ws[i - 1][0]
        if w[:1].isupper() and w not in keep and not prev.rstrip().endswith((".", "?", "!")):
            ws[i][0] = w[:1].lower() + w[1:]

    c.camera21(punches=[(T("bodoh"), 0.8), (T("kepercayaan"), 0.9), (T("bukan", 84), 0.8), (T("scammer-scammer"), 0.8),
                        (T("ikhlas"), 0.8), (T("competent"), 0.8)],
               shakes=[T("tipu"), T("tipu", 85)])

    # hook: the two news stories, then the headline
    news(c, "news_nora.jpg", 0.0, T("influencer") - 0.1, 1000)
    news(c, "news_safwan.jpg", T("influencer") - 0.05, T("boleh") + 0.2, 928)
    c.hook21("Artis pun boleh kena", "TIPU", "KONTRAKTOR", T("boleh") + 0.25, T("adakah") - T("boleh") - 0.35, icon="hammer",
             sub="Sampai ratusan ribu")
    c.stamp2("Bodoh<br>ke?", T("bodoh") - 0.05, 1.6, top=520)
    c.mtag("Bukan sebab bodoh", T("bukan") - 0.1, 2.3, icon="x", top=440)
    c.mtag("Ada punca lain", T("punca") - 0.1, T("sambil") - T("punca") - 0.15, icon="bolt", top=440)

    # site visit, PJ clinic client expanding
    c.trans(T("sambil") - 0.02, "wipe", "Sambil tu", "Site visit<br>Petaling Jaya")
    c.pin2("Petaling Jaya", "Site visit", T("site") - 0.1, 2.6, top=470)
    c.mtag("Klien lama: klinik", T("klinik") - 0.1, 3.2, icon="tooth", top=440)
    c.mtag("Expand ke unit sebelah", T("expand") - 0.1, 4.3, icon="layers", top=440)
    c.glass("Kenapa dia panggil kita?", ["Design idea & konsep", "Estimate bilik", "Urusan CKAPS"],
            T("hubungi") - 0.1, T("so", 74) - T("hubungi") - 0.1, top=430,
            at=[T("design") - 0.1, T("estimate") - 0.1, T("ckaps") - 0.1], icons=[("✓", "")] * 3)

    # the real cause
    c.trans(T("so", 74) - 0.02, "zoom")
    c.stamp2("Percaya orang<br>bukan ahli", T("meletakkan") - 0.05, 3.6, top=520, cls="y")
    news(c, "news_safwan.jpg", T("berita") - 0.1, T("aku", 90.5) - 0.05, 928, label="Kawan baik")
    c.stamp2("Bukan contractor<br>pun!", T("contractor", 93) - 0.05, 1.8, top=520)
    c.versus(T("aku", 95) - 0.1, T("dan", 114) - 0.1,
             ("Scammer", "Memang ramai", "Hati-hati", R, "x"),
             ("Contractor<br>ikhlas", "Periuk nasi diorang", "Deliver", G, "check"),
             T("scammer-scammer") - 0.1, T("kontraktor-kontraktor") - 0.1, t_win=T("deliver") - 0.05)

    # part 2 tease
    c.mtag("Contractor kompeten?", T("identify") - 0.1, 3.6, icon="shield", top=440)
    c.mtag("Projek 5 angka ke atas", T("5") - 0.1, T("kalau", 129) - T("5") - 0.05, icon="bolt", top=440)
    c.comment_ask(T("kalau", 129), T("nanti") - 0.1, '"Nak!"', T("komen"))
    c.nextup(T("nanti") - 0.05, T("so", 134) - 0.08, "Next video", "Cara kenal contractor kompeten", icon="shield")

    c.trans(T("so", 134) - 0.02, "dip")
    c.cta(T("so", 134) + 0.3, A - 0.3, t_like=T("like"), t_share=T("share", 137), t_follow=T("follow"), topics=[])
    hot = {"nora", "danish", "safwan", "tipu", "ratusan", "jutaan", "renovation", "bodoh", "kompeten", "kontraktor", "contractor",
           "punca", "utama", "petaling", "site", "visit", "klinik", "expand", "expertise", "design", "estimate", "ckaps",
           "kepercayaan", "ahli", "berita", "kawan", "scammer-scammer", "ikhlas", "deliver", "identify", "competent", "5",
           "figures", "komen", "like", "share", "follow"}
    k.finish(c, "x", A, ws, hot, "19/12: Artis pun kena tipu kontraktor (punca: percaya orang bukan ahli)", cid)


if __name__ == "__main__":
    build()
