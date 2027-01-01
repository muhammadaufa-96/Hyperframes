"""1/1: three brighter, quicker beds from the 31/12 synth (own music, no licence) -> assets/footage/f0101/music_<w>.wav.   usage: music0101.py <t|k|c> <seconds>"""
import sys
w, d = sys.argv[1:3]
V = {"t": (88, 0, "[(48, 64, 67, 71, 74), (43, 59, 62, 67, 69), (45, 60, 64, 67, 71), (41, 60, 65, 69, 72)]"),      # bright, new year
     "k": (96, 2, "[(48, 64, 67, 71, 74), (45, 60, 64, 67, 71), (41, 60, 65, 69, 72), (43, 59, 62, 67, 69)]"),
     "c": (92, -3, "[(45, 60, 64, 67, 71), (41, 60, 65, 69, 72), (48, 64, 67, 71, 74), (43, 59, 62, 67, 69)]")}[w]      # minor start, a bit more tension
s = open("/home/user/Hyperframes/tools/edit/f3112/music3112.py").read()
def sub(a, b):
    global s
    assert a in s, a; s = s.replace(a, b)
sub("B = 60 / 66", f"B = 60 / {V[0]}"); sub("(m - 69)", f"(m + {V[1]} - 69)"); i = s.index("CH = ["); j = s.index("      #", i); s = s[:i] + "CH = " + V[2] + s[j:]
if w != "t": i = s.index("    MEL = ["); j = s.index("\n", i); s = s[:i] + ("    MEL = [[(0, 76), (1, 79), (2.5, 76)], [(0, 72), (2, 76)], [(.5, 77), (2, 76), (3, 72)], [(0, 74), (1.5, 79)]]" if w == "k" else "    MEL = [[(0, 76), (2, 72)], [(.5, 77), (2, 76)], [(0, 79), (1.5, 76), (3, 74)], [(0, 74), (2, 71)]]") + s[j:]
sub("T0 = 3 * BAR - .45; ON = 3", "T0 = 0; ON = 1"); sub("footage/f3112", "footage/f0101"); sub('"/music_b.wav"', f'"/music_{w}.wav"')
sys.argv = ["music3112.py", d]; exec(compile(s, "music", "exec"))
