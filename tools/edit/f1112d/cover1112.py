"""Thumbnails for the six 11/12 videos, same style as 7/12 (big gold word behind the speaker cutout).
TikTok (full frame) + IG Reels (plus a b-roll proof card), 1080x1920, text inside the 3:4 centre band.
usage: python3 cover1112.py   (needs f1112d/cut/f_*.png frames, m_*.png cutouts, b_*.png proof stills)"""
import json, os, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f0712")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import covers as cv

C = "/home/user/Hyperframes/f1112d/cut/"
OUT = "/home/user/Hyperframes/f1112d/deliver/"
src = open("/home/user/Hyperframes/tools/edit/f0712/cover07.py").read()
CSS = src.split('CSS = f"""')[1].split('"""')[0].replace("{{", "{").replace("}}", "}").replace("{GOLD}", "linear-gradient(180deg, #fff2c2 0%, #f5c22e 45%, #c98a12 100%)")

V = {
    "1_Maggi-Thailand": dict(f="m", word="MAGGI", wtop=560, num="01", kick="Food trip · Danok",
                             title="Maggi<br><em>Thailand</em>", sub="Kena rasa sendiri baru tahu", proof=("b_m", "Tepi jalan")),
    "2_Site-check-klinik": dict(f="t", word="KLINIK", wtop=560, num="02", kick="Site check · Alor Setar",
                                title="Klinik gigi<br><em>A to Z</em>", sub="Lawa ke tak? Bagi markah 1 hingga 10", proof=("b_t", "Kaunter custom")),
    "3_Kabinet-material": dict(f="k", word="KABINET", wtop=490, num="03", kick="Ramai tanya",
                               title="Kabinet pakai<br><em>material apa?</em>", sub="Untuk projek komersial", proof=("b_k", "Kabinet")),
    "4_Feature-wall": dict(f="f", word="FEATURE", wtop=610, num="04", kick="Klinik gigi · Alor Setar",
                           title="Wall ni pakai<br><em>material apa?</em>", sub="Kos, kelemahan &amp; finishing", proof=("b_f", "LED")),
    "5_Hujan-hujung-tahun": dict(f="h", word="HUJAN", wtop=665, num="05", kick="Hujung tahun",
                                 title="Renovation<br><em>mencabar!</em>", sub="Hujan setiap hari, tapi tak bocor", proof=("b_h", "Extend belakang")),
    "6_Montaj-tukang": dict(f="n", word="TEAM", wtop=230, num="06", kick="Behind the scene",
                            title="Siapa yang<br><em>buat semua ni?</em>", sub="Team kami sendiri, A to Z", proof=("b_n", "Kaunter")),
}


def page(v, ig):
    size = min(260, int(1350 / len(v["word"])))
    proof = (f'<div class="proof"><img src="file://{C}{v["proof"][0]}.png"><span>{v["proof"][1]}</span></div>' if ig else "")
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{cv.CSS}{CSS}</style></head><body>"
            f'<img class="ph" src="file://{C}f_{v["f"]}.png">'
            f'<div class="word" style="top:{v["wtop"]}px"><span style="font-size:{size}px">{v["word"]}</span></div>'
            f'<img class="ph" src="file://{C}m_{v["f"]}.png">{proof}<div class="band"></div>'
            f'<div class="txt"><span class="kk"><b>{v["num"]}</b>{v["kick"]}</span><div class="tt">{v["title"]}</div><div class="ss">{v["sub"]}</div></div>'
            f"<img class='logo' src='file://{cv.LOGO}'></body></html>")


os.makedirs(OUT, exist_ok=True)
only = sys.argv[1:]
jobs = []
for name, v in V.items():
    if only and not any(name.startswith(o) for o in only):
        continue
    for ig in (False, True):
        tag = "ig" if ig else "tiktok"
        p = f"{C}cover_{name}_{tag}.html"
        open(p, "w").write(page(v, ig))
        jobs.append([p, f"{OUT}Enoxin_11-12_{name}_cover-{tag}.jpg"])
open(f"{C}cover_shot.cjs", "w").write(cv.SHOT.format(jobs=json.dumps(jobs)))
subprocess.run(["node", f"{C}cover_shot.cjs"], check=True)
