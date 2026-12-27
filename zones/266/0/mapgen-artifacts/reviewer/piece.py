"""usage: piece.py X Y ...   which walkable piece holds each point; or: piece.py path X0 Y0 X1 Y1 [margin]
path: shortest way inside level-0/1 walkable floor on a 1 px raster (both levels merged), printed every 10 px"""
import json, sys, os
from collections import deque
g = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'walkable.geojson')))
F = [(f['properties'], f['geometry']['coordinates']) for f in g['features'] if f['properties'].get('kind') == 'walkable']
def inring(x, y, r):
    c = False
    for (x0, y0), (x1, y1) in zip(r, r[1:] + r[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            c = not c
    return c
def hold(x, y):
    out = []
    for p, c in F:
        if inring(x, y, c[0]) and not any(inring(x, y, h) for h in c[1:]):
            out.append((p['piece'], p['level'], p['h']))
    return out
a = sys.argv[1:]
if a[0] != 'path':
    v = list(map(float, a))
    for x, y in zip(v[::2], v[1::2]):
        print((x, y), hold(x, y))
else:
    v = list(map(int, a[1:])); m = v[4] if len(v) > 4 else 80
    x0, y0, x1, y1 = v[:4]
    X = (min(x0, x1) - m, max(x0, x1) + m); Y = (min(y0, y1) - m, max(y0, y1) + m)
    memo = {}
    def ok(x, y):
        if (x, y) not in memo:
            memo[x, y] = X[0] <= x <= X[1] and Y[0] <= y <= Y[1] and any(h[1] == 0 for h in hold(x + .01, y + .01))
        return memo[x, y]
    q = deque([(x0, y0)]); prev = {(x0, y0): None}
    while q:
        c = q.popleft()
        if c == (x1, y1): break
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + d[0], c[1] + d[1])
            if n not in prev and ok(*n):
                prev[n] = c; q.append(n)
    c = (x1, y1)
    if c not in prev: print('no way on level 0 in the box', X, Y)
    else:
        w = []
        while c: w.append(c); c = prev[c]
        w.reverse(); print(len(w), 'px:', w[::10])
