"""Clearance from each tower stencil's outline to the drawing's lines, less half the stroke widths (wall 1.5, outline 1)."""
import math, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
FEET = {"northwest": (752, 930), "north": (1106, 931), "middle": (1008, 1087),
        "southwest": (880, 1219), "east": (1232, 1055), "south": (1072, 1309)}
OUT = [(12.2,2.2),(16.8,2.1),(17.8,8.1),(21.5,6.2),(22.2,2.2),(26.6,2.2),(25.7,7.7),(20.8,12.4),(22.3,19.6),
       (24.2,27.6),(28.8,29.4),(31,35.4),(28.8,35.7),(22.2,34.1),(15.9,35.1),(9.7,34.1),(3.8,36.6),(1.8,33.4),
       (7.2,28.4),(9.3,19.6),(10,11.7),(6.5,10.7),(4.2,6.7),(8.3,3.9),(11.5,8.1),(13.3,8.4)]
def seg(p, a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]; n = dx*dx+dy*dy
    t = 0 if not n else max(0, min(1, ((p[0]-a[0])*dx+(p[1]-a[1])*dy)/n))
    return math.hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dy)
s = (ROOT/"drawing.svg").read_text(encoding="utf-8")
lines, cmds = [], set()
for tag in re.findall(r"<path[^>]*>", s):
    if "rm-s-" not in tag: continue
    i = re.search(r'\bid="([^"]*)"', tag); d = re.search(r'\bd="([^"]*)"', tag)[1]
    cmds |= set(re.findall("[A-Za-z]", d))
    for sub in re.split("(?=M)", d):
        n = list(map(float, re.findall(r"-?\d+\.?\d*", sub)))
        pts = list(zip(n[::2], n[1::2]))
        if "Z" in sub.upper() and pts: pts.append(pts[0])
        lines += [(i and i[1], a, b) for a, b in zip(pts, pts[1:])]
print("path commands:", cmds)
for n, (x, y) in FEET.items():
    o = [(x-16.3+a, y-36+b) for a, b in OUT]
    best = {}
    for i, a, b in lines:
        m = min([seg(p, a, b) for p in o] + [seg(q, o[k-1], o[k]) for q in (a, b) for k in range(len(o))])
        best[i] = min(best.get(i, 1e9), m)
    print(n, [(i, round(v-2.5, 1)) for i, v in sorted(best.items(), key=lambda t: t[1])[:3]])
