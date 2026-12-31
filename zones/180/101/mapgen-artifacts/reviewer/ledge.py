"""Is the whole ledge and every stand joined to the arena? Same rule as flood.py, over the whole hall."""
import json, os
from collections import deque
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
im = np.asarray(Image.open(os.path.join(R, "heightmap.arena.webp")).convert("RGBA")).astype(float)
m = json.load(open(os.path.join(R, "heightmap.arena.json")))["height"]
h = m["min"] + im[..., 0] / 255 * (m["max"] - m["min"]); a = im[..., 3] > 0
spots = {"SE gate": (1168, 1138), "ledge E": (1306, 882), "ledge NE archway": (1271, 734), "ledge N archway": (1014, 584), "ledge NW archway": (757, 734), "ledge W": (717, 882), "ledge SW archway": (757, 1030), "ledge S archway": (1014, 1180), "ledge SE archway": (1271, 1030),
 "stand E": (1230, 925), "stand NE": (1100, 680), "stand NW": (925, 680), "stand W": (795, 925), "stand SW": (930, 1085), "stand SE": (1140, 1100), "south way": (1210, 1220), "S chamber": (1137, 1567), "W gate end": (645, 882), "N slope inside lip": (1050, 728)}
for lim in (0.5, 0.9, 1.3):
    s = (1014, 882); seen = {s}; q = deque([s])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy); e = (x + 4 * dx, y + 4 * dy)
            if n in seen or not a[e[1], e[0]] or abs(h[e[1], e[0]] - h[y, x]) > lim or h[n[1], n[0]] < 15 or abs(h[n[1], n[0]] - h[y, x]) > .5:
                continue
            seen.add(n); q.append(n)
    print(lim, {k: any((v[0]+i, v[1]+j) in seen for i in range(-4, 5) for j in range(-4, 5)) for k, v in spots.items()})
