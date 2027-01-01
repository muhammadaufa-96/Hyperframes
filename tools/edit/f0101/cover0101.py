"""Thumbnail for the 1/1/2027 videos, same style as 7/12 (big gold word behind the speaker cutout).
TikTok (full frame) + IG Reels (plus a b-roll proof card), 1080x1920, text inside the 3:4 centre band.
usage: python3 cover0101.py   (needs f0101/cut/f_*.png frames, m_*.png cutouts, b_*.png proof stills)"""
import json, os, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f0712")
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import covers as cv

C = "/home/user/Hyperframes/f0101/cut/"
OUT = "/home/user/Hyperframes/f0101/deliver/"
src = open("/home/user/Hyperframes/tools/edit/f0712/cover07.py").read()
CSS = src.split('CSS = f"""')[1].split('"""')[0].replace("{{", "{").replace("}}", "}").replace("{GOLD}", "linear-gradient(180deg, #fff2c2 0%, #f5c22e 45%, #c98a12 100%)")

V = {
    "1_Klinik-Kena-Reject": dict(f="c", word="CKAPS", wtop=300, kick="Klinik dah siap, lawa", title="Kenapa kena<br><em>reject?</em>", sub="Silap ukur pintu, ramai tak tahu", proof=("b_c", "Toilet baru")),
    "2_Kabinet-Klinik": dict(f="k", word="KABINET", wtop=300, kick="Hujung selalu pecah", title="Ini cara<br><em>kita elak</em>", sub="Kabinet klinik, buat kilang sendiri", proof=("b_k", "Kaunter")),
    "3_Tahun-Baru-Di-Site": dict(f="t", word="2027", wtop=300, kick="Pemulaan tahun baru", title="Hari pertama<br><em>dah kat site</em>", sub="Klinik GP Seri Iskandar, Perak", proof=("b_t", "Hasil")),
}


def page(v, ig):
    size = min(260, int(1350 / len(v["word"])))
    proof = (f'<div class="proof"><img src="file://{C}{v["proof"][0]}.png"><span>{v["proof"][1]}</span></div>' if ig else "")
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{cv.CSS}{CSS}</style></head><body>"
            f'<img class="ph" src="file://{C}f_{v["f"]}.png">'
            f'<div class="word" style="top:{v["wtop"]}px"><span style="font-size:{size}px">{v["word"]}</span></div>'
            f'<img class="ph" src="file://{C}m_{v["f"]}.png">{proof}<div class="band"></div>'
            f'<div class="txt"><span class="kk">{"<b>" + v["num"] + "</b>" if v.get("num") else ""}{v["kick"]}</span><div class="tt">{v["title"]}</div><div class="ss">{v["sub"]}</div></div>'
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
        jobs.append([p, f"{OUT}BangFasz_1-1_{name}_cover-{tag}.jpg"])
open(f"{C}cover_shot.cjs", "w").write(cv.SHOT.format(jobs=json.dumps(jobs)))
subprocess.run(["node", f"{C}cover_shot.cjs"], check=True)
