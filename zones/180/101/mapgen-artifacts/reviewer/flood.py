"""Widest-climb test on the arena height map: the lowest rise per px step that joins the arena floor to the gate."""
import heapq
import json
import os

import numpy as np
from PIL import Image

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
im = np.asarray(Image.open(os.path.join(R, "heightmap.arena.webp")).convert("RGBA")).astype(float)
m = json.load(open(os.path.join(R, "heightmap.arena.json")))["height"]
print(im.shape, im[882, 1014], im[1110, 1150])
h = m["min"] + im[..., 0] / 255 * (m["max"] - m["min"])
a = im[..., 3] > 0
# clearance: a walker about 0.3 yalm wide each way needs level ground round it: use plain px first
X0, Y0, X1, Y1 = 830, 700, 1240, 1180


def run(start, goal, updown):
    best = {start: 0.0}
    prev = {}
    q = [(0.0, start)]
    while q:
        c, (x, y) = heapq.heappop(q)
        if c > best[(x, y)]:
            continue
        if (x, y) == goal:
            p = [goal]
            while p[-1] != start:
                p.append(prev[p[-1]])
            return c, p[::-1]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if not (X0 <= n[0] < X1 and Y0 <= n[1] < Y1) or not a[n[1], n[0]]:
                continue
            r = h[n[1], n[0]] - h[y, x]
            k = max(c, abs(r) if updown else max(r, 0))
            if h[n[1], n[0]] < 15:
                k = 99
            if k < best.get(n, 1e9):
                best[n] = k
                prev[n] = (x, y)
                heapq.heappush(q, (k, n))
    return None, []


for goal in ((1168, 1140), (1220, 882), (1100, 680), (875, 1130)):
    c, p = run((1014, 882), goal, True)
    print(goal, "largest step", c, "yalm; way:", [q for q in p[:: max(1, len(p) // 22)]])

print("--- with slopes judged over 4 px, inside the south-east part only")
from collections import deque
for lim in (0.5, 0.7, 0.9, 1.3, 1.8):
    for box in ((1060, 940, 1200, 1165), (830, 700, 1240, 1180)):
        x0, y0, x1, y1 = box
        s = (1075, 965) if x0 == 1060 else (1014, 882)
        seen = {s}
        q = deque([s])
        while q:
            x, y = q.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (x + dx, y + dy)
                e = (x + 4 * dx, y + 4 * dy)
                if n in seen or not (x0 <= e[0] < x1 and y0 <= e[1] < y1) or not a[e[1], e[0]]:
                    continue
                if abs(h[e[1], e[0]] - h[y, x]) > lim or h[n[1], n[0]] < 15 or abs(h[n[1], n[0]] - h[y, x]) > 0.5:
                    continue
                seen.add(n)
                q.append(n)
        print(lim, box, len(seen), "stair foot", (1122, 1062) in seen, "stair middle", (1138, 1095) in seen,
              "gate", (1168, 1138) in seen, "west stand", (800, 882) in seen, "lip north", (1080, 700) in seen)
