"""Thumbnails for the three 7/12 videos (reference style: big gold word behind the speaker cutout).
TikTok (full frame) + IG Reels (same, plus a b-roll proof card), 1080x1920, text inside the 3:4 centre band.
usage: python3 cover07.py   (needs f0712/cut/f_*.png frames, m_*.png cutouts, b_*.png b-roll stills)"""
import json, os, subprocess, sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f2810")
import covers as cv

C = "/home/user/Hyperframes/f0712/cut/"
OUT = "/home/user/Hyperframes/f0712/deliver/"
GOLD = "linear-gradient(180deg, #fff2c2 0%, #f5c22e 45%, #c98a12 100%)"
CSS = f"""
.ph {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
.word {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; }}
.word span {{ font-weight: 800; line-height: 0.9; letter-spacing: -0.02em; text-transform: uppercase; background: {GOLD};
  -webkit-background-clip: text; background-clip: text; color: transparent; filter: drop-shadow(0 12px 0 rgba(0,0,0,0.35)) drop-shadow(0 0 40px rgba(0,0,0,0.35)); white-space: nowrap; }}
.band {{ position: absolute; left: 0; right: 0; top: 1060px; height: 860px; background: linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(0,0,0,0.72) 22%, rgba(0,0,0,0.82) 100%); }}
.txt {{ position: absolute; left: 60px; right: 60px; top: 1230px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 14px; }}
.kk {{ display: inline-flex; align-items: center; gap: 10px; background: #f5c22e; color: #15171a; font-weight: 800; font-size: 40px; letter-spacing: 0.06em;
  text-transform: uppercase; border-radius: 12px; padding: 8px 22px; }}
.kk b {{ background: #15171a; color: #f5c22e; border-radius: 8px; padding: 0 10px; }}
.tt {{ font-weight: 800; font-size: 104px; line-height: 0.98; text-transform: uppercase; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,0.35); }}
.tt em {{ font-style: normal; background: {GOLD}; -webkit-background-clip: text; background-clip: text; color: transparent; }}
.ss {{ font-weight: 600; font-size: 42px; color: #fff; }}
.proof {{ position: absolute; right: 50px; top: 860px; width: 250px; height: 330px; border-radius: 22px; overflow: hidden; border: 6px solid #fff;
  transform: rotate(4deg); box-shadow: 0 20px 50px rgba(0,0,0,0.5); }}
.proof img {{ width: 100%; height: 100%; object-fit: cover; }}
.proof span {{ position: absolute; left: 10px; bottom: 10px; background: #f5c22e; color: #15171a; font-weight: 800; font-size: 26px; text-transform: uppercase; border-radius: 8px; padding: 4px 10px; }}
.logo {{ position: absolute; left: 50%; top: 70px; bottom: auto; transform: translateX(-50%); width: 230px; opacity: 0.95; }}
"""

V = {
    "A_masjid-klia": dict(f="a_4.4", word="MASJID", wtop=610, num="01", kick="Site visit · KLIA",
                          title="Ducting &amp;<br><em>security</em>", sub="Site masjid · progres kerja team kita", proof=("b_a", "Ducting")),
    "B_klinik-perak": dict(f="b_30.5", word="KLINIK", wtop=600, num="02", kick="Makeover di Perak",
                           title="2 cabaran<br><em>besar</em>", sub="Ruang terhad + tempoh singkat", proof=("b_b", "Kondisi asal")),
    "C_custom-cabinet": dict(f="c_18.6", word="CUSTOM", wtop=585, num="03", kick="Target 2027",
                             title="Unit baru<br><em>custom cabinet</em>", sub="Semua kerja kayu kita buat sendiri", proof=("b_c", "Bengkel")),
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
jobs = []
for name, v in V.items():
    for ig in (False, True):
        tag = "ig" if ig else "tiktok"
        p = f"/tmp/cover07_{name}_{tag}.html"
        open(p, "w").write(page(v, ig))
        jobs.append([p, f"{OUT}BangFasz_07-12_{name}_cover-{tag}.jpg"])
open("/tmp/cover07_shot.js", "w").write(cv.SHOT.format(jobs=json.dumps(jobs)))
subprocess.run(["node", "/tmp/cover07_shot.js"], check=True)
