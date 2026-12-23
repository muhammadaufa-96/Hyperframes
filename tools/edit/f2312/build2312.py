"""23/12: two BangFasz videos about X-ray doors, usual style + drawn b-roll (broll_anim.embed).
p v2312-pintu-radiasi (factory, IMG_8110 + 8111) · s v2312-pasang-pintu (Alor Setar clinic, IMG_8159 + TC_00025 drawers)
usage: python3 build2312.py [p s]   (needs f2312/edit/segs_*.json, f2312/winA/*/words.json, assets/footage/f2312/*)"""
import sys
sys.path[:0] = ["/home/user/Hyperframes/tools/edit/f1112d", "/home/user/Hyperframes/tools/edit/f2312"]
import kit1112 as k
from kit1112 import at, norm
from broll_anim import embed

k.gen.CSS += "\n.h2-sh { height: 1150px !important; background: linear-gradient(180deg, rgba(8,9,12,0.8) 0%, rgba(8,9,12,0.72) 58%, rgba(8,9,12,0) 100%) !important; }\n"   # white walls behind the hook
k.W = "/home/user/Hyperframes/f2312"
k.F = F = "../assets/footage/f2312/"
MAP = {"alostar": "Alor Setar", "alustar": "Alor Setar", "alustan": "Alor Setar", "x-ray": "X-ray", "kaunter": "counter", "gang": "geng", "side": "site"}
NAMES = {"Alor Setar", "Perak", "Assalamualaikum", "X-ray", "Part"}


def tidy(ws):
    """Names whisper misses; capitals only at the start or after a full stop."""
    for i, w in enumerate(ws):
        t = MAP.get(norm(w[0]), w[0])
        prev = ws[i - 1][0] if i else "."
        if t not in NAMES and t[:1].isupper() and not prev.endswith((".", "?", "!")):
            t = t[:1].lower() + t[1:]
        w[0] = t


def sub(ws, words, repl, after=0.0):
    """Replace a run of words (as whisper wrote them) by repl, spread over the same time."""
    words = words.split(); n = len(words)
    for i in range(len(ws) - n + 1):
        if ws[i][1] >= after and [norm(x[0]) for x in ws[i:i + n]] == words:
            a, b = ws[i][1], ws[i + n - 1][2]; r = [x.replace("_", " ") for x in repl.split()]
            ws[i:i + n] = [[x, a + (b - a) * j / len(r), a + (b - a) * (j + 1) / len(r)] for j, x in enumerate(r)]
            return
    raise KeyError(f"{words} after {after}")


def breaks(w, ws, skip, extra):
    """Start a new caption at each cut (except the labels in skip) and at each (word, after) in extra: captions_box
    splits where the gap is over 0.45 s, so the word before gets an earlier end."""
    def brk(i):
        if i: ws[i - 1][2] = min(ws[i - 1][2], ws[i][1] - 0.46)
    for x in k.json.load(open(f"{k.W}/edit/segs_{w}.json"))["segments"]:
        if not x["label"].startswith(skip):
            brk(next(i for i, y in enumerate(ws) if y[1] >= x["out_in"] - 0.12))
    for tok, after in extra:
        brk(next(i for i, y in enumerate(ws) if y[1] >= after and norm(y[0]) == norm(tok)))


def retime(ws, tok, after, a, b):
    x = next(x for x in ws if x[1] >= after and norm(x[0]) == tok)
    x[1], x[2] = a, b


def p():
    cid = "v2312-pintu-radiasi"
    c, A, ws = k.base("p", cid, {})
    sub(ws, "masih balik di", "masih berada di"); sub(ws, "minut dia guys", "ni dia guys,"); sub(ws, "dah ada requirement", "ada requirement")
    sub(ws, "spek", "specs"); sub(ws, "lid plumbum", "lead plumbum"); sub(ws, "itu saja", "itu saja,"); sub(ws, "sahabat aku", "support aku")
    retime(ws, "kerja", 24, 24.31, 24.9)
    tidy(ws)
    T = lambda tok, after=0.0: at(ws, tok, after)
    cut = lambda s: next(x["out_in"] for x in k.json.load(open(f"{k.W}/edit/segs_p.json"))["segments"] if x["label"].startswith(s))
    boss = cut("big boss")
    c.camera21(punches=[(T("malam"), 0.8), (T("siapkan"), 0.7), (T("top"), 0.9), (T("terbaik"), 0.8)], shakes=[])

    c.hook21("Ini bukan pintu biasa", "PINTU KALIS", "RADIASI", 0.0, 4.0, icon="shield", sub="Custom dari kilang sendiri")
    c.trans(cut("hari dah"), "zoom")
    c.pin2("Kilang kita", "Dah malam, masih kerja", T("malam") - 0.1, 3.4, top=330)
    c.mtag("Supply & install", T("supply") - 0.1, 2.3, icon="hammer", top=330)
    c.mtag("Counter", T("counter") - 0.1, 3.6, icon="cabinet", top=330, small="Site Perak")
    c.mtag("Sambung kerja", T("sambung") - 0.1, 3.1, icon="hammer", top=330, small="Alor Setar")

    t = cut("ini pintu")
    c.trans(t, "wipe", "Yang special", "Pintu<br>X-ray room")
    c.glass("Pintu X-ray room", ["Kalis radiasi", "Custom kat kilang", "Khas untuk X-ray room"], t + 1.2, 34.1 - t - 1.2, top=300,
            at=[T("kalis") - 0.1, T("custom", 30) - 0.1, T("x-ray", 32) - 0.1])
    t0, t1 = 34.2, cut("insyaAllah")
    embed(c, "a", t0, t1 - t0, [(1.0, T("radiation") - 0.1), (2.3, T("lead") - 0.15), (3.7, T("untuk", 40) - 0.1), (5.2, t1 - 0.62), (5.72, t1 - 0.12)])

    t0 = T("nanti", 41) - 0.05
    embed(c, "r", t0, boss - t0, [(0.6, T("install", 43) - 0.6), (2.85, next(x[1] for x in ws if x[1] > 44 and x[0] == "Alor Setar"))])
    c.trans(boss, "whip")
    big = T("big") - 0.1
    c.stamp2("Big boss!", big, cut("sekarang") - big - 0.05, top=330, cls="y")
    c.js.append(f'tl.to("#acam", {{ scale: 1.22, transformOrigin: "50% 42%", duration: 0.3, ease: "power4.out" }}, {big:.3f});')
    c.js.append(f'tl.set("#acam", {{ scale: 1 }}, {cut("sekarang"):.3f});')
    c.mtag("Tengah testing", T("testing") - 0.1, 2.2, icon="bolt", top=330)
    c.stamp2("Finishing<br>top notch", T("top") - 0.05, 2.2, top=300, cls="g")
    c.layers = c.layers[:-2]      # own sound for this one: magic whoosh in, big hit, reward tone, sparkle on "notch"
    top = T("top") - 0.05
    c.sfx("mk/magic-whoosh", top - 0.45, 0.5, dur=1.3); c.sfx("impact-bass-1", top + 0.18, 0.22, dur=1.2)
    c.sfx("mk/gs-win", top + 0.24, 0.18, dur=1.4); c.sfx("sparkle", T("notch") - 0.05, 0.2)
    c.mtag("Terbaik untuk klien", T("terbaik") - 0.1, 2.0, icon="star", top=330)
    end = cut("like and")
    c.trans(end, "dip")
    c.cta(end + 0.5, A - 0.2, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    breaks("p", ws, ("kalis", "untuk pintu", "kena siap", "untuk site"), [("ini", 2.3), ("kita", 30.3), ("ni", T("big") - 0.4), ("korang", 60), ("kalau", 60), ("dan", 62), ("see", 65)])
    hot = {"pintu", "luar", "biasa", "malam", "kilang", "supply", "install", "alor setar", "alorsetar", "perak", "counter", "kalis", "radiasi", "custom",
           "x-ray", "radiation", "lead", "plumbum", "big", "boss", "testing", "top", "notch", "terbaik", "like", "share", "follow", "support"}
    k.finish(c, "p", A, ws, hot, "23/12: Pintu kalis radiasi, custom dari kilang", cid)


def s():
    cid = "v2312-pasang-pintu"
    c, A, ws = k.base("s", cid, {})
    sub(ws, "ada sebab apa sebab", "ada, sebab apa? Sebab"); sub(ws, "lip plumbum", "lead plumbum"); sub(ws, "lip plumbum", "lead plumbum")
    sub(ws, "spek", "spec"); sub(ws, "mesti kita balance dia", "mesti ketebalan dia"); sub(ws, "lip balm burn", "lead plumbum")
    sub(ws, "rm1200", "1200mm"); sub(ws, "size ni this week", "size. This week"); sub(ws, "bagi kasteria pun", "bahagian casting area pun")
    sub(ws, "part tu kita akan", "Part 2, aku akan")
    retime(ws, "memang", 37, 37.2, 37.95); retime(ws, "cun-cun", 38, 38.3, 38.95); retime(ws, "ini", 42, 45.3, 46.1)
    tidy(ws)
    T = lambda tok, after=0.0: at(ws, tok, after)
    cut = lambda x: next(y["out_in"] for y in k.json.load(open(f"{k.W}/edit/segs_s.json"))["segments"] if y["label"].startswith(x))
    c.camera21(punches=[(T("handover"), 0.9), (T("komen"), 0.9)], shakes=[])

    # unused take of the same install (src 37.9 s) covers the pan across a blank wall
    c.broll(F + "broll_hook.mp4", 0.0, 2.3, media_start=0.0, zoom=(1.12, 1.02))
    c.hook21("Pasang di Alor Setar", "PINTU X-RAY", "3 SYARAT", 0.0, 4.55, icon="door", sub="Bukan boleh main pasang")
    c.trans(cut("pintu"), "zoom")
    b0, b1 = cut("sebab lead"), cut("spec 1")
    c.mtag("Lebih tebal & berat", T("ketebalan") - 0.1, b0 - T("ketebalan"), icon="layers", top=330)
    embed(c, "b", b0, b1 - b0, [(0.5, b0 + 0.35), (1.5, b0 + 1.15), (2.6, T("lead") - 0.1), (3.7, T("elak"))])

    # three specs: BangFasz counts on camera, the drawing drops in for each number
    s2, s3, wk = cut("spec 2"), cut("spec 3"), cut("this week")
    show = [(T("ketebalan", 15) - 0.2, s2), (T("lead", 21) + 0.1, s3), (T("melebihi") - 0.35, wk - 0.05)]
    c.mtag("Syarat 1", b1 + 0.15, show[0][0] - b1 - 0.15, icon="shield", top=330, small="Tebal lead")
    c.mtag("Syarat 2", s2 + 0.1, show[1][0] - s2 - 0.1, icon="layers", top=330, small="Letak lead")
    c.mtag("Syarat 3", s3 + 0.1, show[2][0] - s3 - 0.1, icon="door", top=330, small="Saiz pintu")
    t0 = show[0][0]
    n = c.n
    embed(c, "c", t0, wk - 0.05 - t0, [(0.3, t0 + 0.2), (0.6, t0 + 0.45), (1.0, T("lebih") - 0.1), (3.05, s2 + 0.3), (3.35, s2 + 0.6), (3.4, s2 + 0.7),
          (4.1, T("both") - 0.35), (4.6, T("both") + 0.05), (6.25, s3 + 0.3), (6.55, s3 + 0.6), (6.6, s3 + 0.7), (7.2, T("1200mm") - 0.45)])
    br = f"#ba{n + 1}_brs .br"
    c.js.append(f'tl.set("{br}", {{ yPercent: 0 }}, 0);')
    for (_, off), (on, _) in zip(show, show[1:]):
        c.js.append(f'tl.to("{br}", {{ yPercent: -101, duration: 0.3, ease: "power3.in" }}, {off - 0.3:.3f});')
        c.js.append(f'tl.to("{br}", {{ yPercent: 0, duration: 0.35, ease: "power3.out" }}, {on:.3f});')
        c.sfx("whoosh-short", off - 0.3, 0.3); c.sfx("whoosh-short", on, 0.35)

    c.trans(wk, "wipe", "Minggu ni", "Handover")
    d0 = cut("pintu sliding")
    c.pin2("Alor Setar", "Handover minggu ni", wk + 1.15, d0 - wk - 1.25, top=330)
    embed(c, "d", d0, 3.6, [(1.6, T("siap") + 0.35), (2.3, T("siap") + 1.05)])
    c.mtag("Pintu sliding", d0 + 3.65, 3.2, icon="door", top=330)
    cas = cut("casting"); e = cut("komen")
    c.mtag("Kabinet casting area", cas + 0.1, cut("soft close") - cas - 0.2, icon="cabinet", top=330)
    # his own drawer shot runs uncut until it shuts by itself, then one slow-mo close-up of the soft close
    sc = cut("soft close")
    n0 = len(c.layers); c.trans(sc, "zoom")
    c.stamp2("Soft close", sc + 1.0, e - sc - 1.05, top=330, cls="g", shake=False)
    c.layers[n0:] = [x for x in c.layers[n0:] if "impact-bass" not in x]      # a soft close has to sound soft: no bass hits
    c.sfx("chime", sc + 0.75, 0.6)
    c.trans(e, "whip")
    c.comment_ask(T("komen", 50) - 0.1, cut("like share") - 0.3, "Nak tengok Part 2", T("komen", 50) + 0.3)
    end = cut("like share")
    c.trans(end, "dip")
    c.cta(end + 0.3, A - 0.2, t_like=T("like"), t_share=T("share", end), t_follow=T("follow"), topics=[])
    breaks("s", ws, ("X-ray", "casting", "pintu sliding"), [("pintu", 34.8), ("kita", 1.4), ("dia", 9.6), ("Sebab", 11), ("memang", 36), ("ini", 44), ("nanti", 53), ("aku", 56.5), ("and", 62.8), ("see", 64.3)])
    hot = {"pemasangan", "pintu", "x-ray", "ketebalan", "berat", "berbeza", "lead", "plumbum", "radiasi", "pertama", "kedua", "ketiga", "20mm", "both", "sides",
           "sizing", "1200mm", "this", "week", "handover", "alor setar", "alorsetar", "sliding", "siap", "cun-cun", "casting", "komen", "part", "2", "like", "share", "follow"}
    k.finish(c, "s", A, ws, hot, "23/12: Pasang pintu X-ray, 3 syarat", cid)


if __name__ == "__main__":
    for x in sys.argv[1:] or ["p", "s"]:
        {"p": p, "s": s}[x]()
