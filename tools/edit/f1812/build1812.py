"""18/12: BangFasz site video IMG_7971 (Jalan Kebun, client's leaking building) + b-roll IMG_7972 (stained ceiling).
Usual style: boxed captions, yellow wipe with labels, shake on problem moments, SFX on every move, no music.
usage: python3 -I build1812.py   (needs f1812/edit/segs_x.json, f1812/winA/x/words.json, assets/footage/f1812/*)"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
import kit1112 as k
from kit1112 import at

k.W = "/home/user/Hyperframes/f1812"
k.F = F = "../assets/footage/f1812/"


def build():
    cid = "v1812-contractor-lari"
    fix = {19.94: "tak?", 23.8: "komen", 45.93: "Dah", 69.78: "itulah.", 80.56: "memudaratkan", 84.96: "the",
           86.35: "Sama ada", 86.77: None, 88.75: "Haa", 89.72: "air", 96.1: None, 103.61: "Assalamualaikum"}
    c, A, ws = k.base("x", cid, fix)
    T = lambda tok, after=0.0: at(ws, tok, after)
    # whisper capitalises words at its own segment starts: keep caps only after a full stop / question mark
    for i in range(1, len(ws)):
        w, prev = ws[i][0], ws[i - 1][0]
        if w[:1].isupper() and w not in ("Assalamualaikum",) and not prev.rstrip().endswith((".", "?", "!")):
            ws[i][0] = w[:1].lower() + w[1:]

    c.camera21(punches=[(T("takutkan"), 0.8), (T("terburuk"), 0.8), (T("teruk"), 0.8), (T("industrial"), 0.8),
                        (T("calculate"), 0.9), (T("tahu", 94), 0.8)],
               shakes=[T("lari"), T("barai"), T("barai", 40)])

    # hook + the three fears, one row per point
    c.hook21("Bila buat renovation", "3 MIMPI", "NGERI", 0.0, 4.75, icon="hammer", sub="Dengan contractor")
    c.glass("Paling ditakuti", ["Contractor lari", "Kerja barai", "Kualiti tak macam dijanji"], 4.85, 19.0 - 4.85, top=430,
            at=[T("contractor") - 0.1, T("barai") - 0.1, T("kualiti") - 0.1], icons=[("✕", "w")] * 3)
    c.comment_ask(19.2, 27.95, "Pengalaman korang?", T("komen") - 0.1)

    # the example site
    c.trans(28.0, "wipe", "Contoh", "Site<br>Jalan Kebun")
    c.pin2("Jalan Kebun", "Site klien", T("jalan") - 0.1, 2.6, top=470)
    c.stamp2("Mangsa<br>contractor", T("mangsa") - 0.05, 1.7, top=520)
    c.stamp2("Barai<br>teruk!", T("barai", 40) - 0.05, 1.6, top=520)
    c.broll(F + "broll_7972.mp4", T("bila", 41.5) - 0.1, T("saluran") - T("bila", 41.5) - 0.1, media_start=0.0, zoom=(1.04, 1.12))
    c.sfx("whoosh-short", T("bila", 41.5) - 0.15, 0.25)
    c.mtag("Bocor bila hujan", T("bocor", 43) - 0.1, 2.2, icon="drop", top=440)
    c.mtag("Air bertakung", T("bertakung", 44) - 0.1, 1.9, icon="drop", top=440)
    c.mtag("Bocor masuk dalam", T("bocor", 46) - 0.1, 1.9, icon="drop", top=440)
    c.mtag("Saluran paip tak betul", T("saluran") - 0.1, 2.8, icon="x", top=440)

    # what the client wants
    c.mtag("Konsep: cafe industrial", T("style") - 0.1, 3.6, icon="star", top=440)
    c.trans(55.02, "whip")
    c.stamp2("Kami dipanggil<br>untuk adjust", T("panggil") - 0.1, 2.4, top=460, cls="y")
    c.mtag("Target: operasi bulan puasa", T("supaya") - 0.1, 4.3, icon="bolt", top=440)

    # the lesson
    c.trans(71.0, "zoom")
    c.glass("Nak tolong boleh, tapi...", ["Fikir cara terbaik", "Jangan memudaratkan diri", "Calculate the risk", "Boleh deliver ke tak?"],
            71.1, 88.5 - 71.1, top=430,
            at=[T("fikirkan") - 0.1, T("jangan", 78) - 0.1, T("calculate") - 0.1, T("samaada")], icons=[("✓", "")] * 4)
    c.stamp2("Air<br>bertakung", T("bertakung", 89) - 0.05, 1.5, top=520)
    c.stamp2("Contractor lama:<br>\"Tak tahu\"", T("kata", 94) - 0.05, 1.6, top=520)
    c.nextup(T("takpelah") - 0.1, 97.85, "Next video", "Hasil adjust site ni", icon="hammer")

    c.trans(97.89, "dip")
    c.cta(98.4, A - 0.3, t_like=T("like"), t_share=T("share"), t_follow=T("follow"), topics=[])
    hot = {"takutkan", "renovation", "contractor", "kontraktor", "lari", "barai", "deliver", "kualiti", "dijanjikan", "komen",
           "terburuk", "jalan", "kebun", "mangsa", "teruk", "hujan", "bocor", "bertakung", "saluran", "pipe", "cafe",
           "industrial", "adjust", "puasa", "operasi", "terbaik", "memudaratkan", "calculate", "risk", "tahu", "like",
           "share", "follow"}
    k.finish(c, "x", A, ws, hot, "18/12: Contractor lari, kerja barai (site Jalan Kebun)", cid)


if __name__ == "__main__":
    build()
