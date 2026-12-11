"""11/12 content 6: 'Siapa yang buat semua ni?' craftsmanship montage from the b-roll clips, natural sound + music.
usage: python3 build_montage.py [music_file_relative_to_compositions]"""
import sys
sys.path.insert(0, "/home/user/Hyperframes/tools/edit/f1112d")
from kit1112 import V12, F

CID = "v1112n-montaj-tukang"
# (clip, media_start, dur, label, icon)
SHOTS = [
    ("7628", 0.0, 3.6, None, None),
    ("7636", 0.5, 3.2, "Potong jubin", "layers"),
    ("7635", 0.4, 3.0, "Pasang skirting", "hammer"),
    ("7647", 1.2, 3.4, "Tabletop · gam laminate", "layers"),
    ("7638", 0.6, 3.4, "Pasang kabinet", "cabinet"),
    ("7632", 0.2, 3.2, "Pintu sliding", "door"),
    ("7633", 0.4, 4.0, "LED feature wall", "wave"),
    ("7628", 3.2, 3.8, None, None),
]
END = 3.2


def build(music=None):
    A = sum(s[2] for s in SHOTS)
    c = V12(CID, A + END)
    t = 0.0
    for i, (clip, ms, d, lab, ic) in enumerate(SHOTS):
        c.broll_snd(clip, t, d if i < len(SHOTS) - 1 else d + END, ms, vol=0.22, zoom=(1.0, 1.08), track=0)
        if lab:
            c.mtag(lab, t + 0.25, d - 0.45, icon=ic, top=1360)
        if i:
            if i in (3, 6):
                c.trans(t, "wipe")
            else:
                c.flash(t)
        t += d
    c.hook21("Siapa yang buat", "SEMUA", "NI?", 0.15, 3.3, icon="hammer")
    t_last = A - SHOTS[-1][2]
    c.stamp2("Team kami<br>sendiri!", t_last + 0.3, 2.2, top=560, cls="y")
    c.chip("Custom · A to Z", t_last + 1.0, SHOTS[-1][2] - 1.2, x=70, y=1380, yellow=True)
    c.end_card("bangfasz", 'Follow<em>for more</em>', "Renovation · Business · Life", "+ Follow bangfasz", A, END, logo=None)
    if music:
        c.music(music, 0.0, A + END, vol=0.45, fade=1.5)
    c.write(f"/home/user/Hyperframes/compositions/{CID}.html", "11/12: Montaj tukang, siapa yang buat semua ni")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else None)
