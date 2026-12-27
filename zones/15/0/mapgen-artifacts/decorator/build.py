"""Rebuild out/decor.svg and out/labels.json from the road middle lines (traced on the texture map) and the stencil lists."""
import json, math, re
R = {
 'road.north': [(879,494),(881,560),(880,624),(944,624),(947,656),(947,689)],
 'road.west': [(947,688),(912,689),(912,719),(849,720),(848,784),(785,784),(784,816),(720,815),(721,880),(752,881),(752,912),(800,913),(848,912),(848,944)],
 'road.southwest': [(848,943),(847,976),(816,977),(816,1008),(784,1009),(783,1040),(736,1040),(688,1041),(687,1072),(657,1073),(656,1135),(719,1135),(721,1167),(784,1169),(848,1167),(850,1200),(847,1232),(785,1232),(786,1264),(785,1306)],
 'road.middle': [(848,944),(912,944),(912,912),(976,911),(1040,913),(1040,864),(1041,816),(1040,752),(1008,751),(1009,720),(1006,688),(947,688)],
 'road.south': [(1007,912),(1008,943),(1040,945),(1040,976),(1082,975)],
 'road.east': [(1040,817),(1104,815),(1104,752),(1136,751),(1168,752),(1168,785),(1216,784),(1264,785),(1264,752),(1328,751),(1360,752),(1361,783),(1392,785),(1394,832),(1392,879),(1360,881),(1361,912),(1359,943),(1328,945),(1327,976),(1264,976),(1194,975)],
 'road.northeast': [(1328,752),(1327,720),(1328,688),(1359,687),(1361,656),(1359,618)],
}
W = 3.0; RAD = 17
def path(pts):
    # offset every straight by W, meet neighbours in a mitre, round real corners with Q
    def side(p):
        L = []
        for a, b in zip(p, p[1:]):
            d = math.dist(a, b); n = ((a[1]-b[1])/d*W, (b[0]-a[0])/d*W)
            L.append(((a[0]+n[0], a[1]+n[1]), (b[0]+n[0], b[1]+n[1])))
        out = [('L', L[0][0])]
        for i, (s, t) in enumerate(zip(L, L[1:])):
            (x1,y1),(x2,y2) = s; (x3,y3),(x4,y4) = t
            D = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
            u = (x2-x1)/math.dist(*s), (y2-y1)/math.dist(*s); v = (x4-x3)/math.dist(*t), (y4-y3)/math.dist(*t)
            if abs(D) < 1e-6: X = s[1]
            else:
                k1 = x1*y2-y1*x2; k2 = x3*y4-y3*x4
                X = ((k1*(x3-x4)-(x1-x2)*k2)/D, (k1*(y3-y4)-(y1-y2)*k2)/D)
            cr = u[0]*v[1]-u[1]*v[0]
            before, after = math.dist(p[i], p[i+1]), math.dist(p[i+1], p[i+2])
            c = min(RAD, before/2, after/2)          # on the middle line
            c = c - (W if cr > 0 else -W)*(1 if abs(cr) > .5 else 0)   # inner side shorter
            out.append(('L', (X[0]-u[0]*c, X[1]-u[1]*c)))
            out.append(('Q', X, (X[0]+v[0]*c, X[1]+v[1]*c)))
        out.append(('L', L[-1][1])); return out
    r = lambda q: f'{round(q[0])},{round(q[1])}'
    d = []
    for k, s in enumerate((side(pts), side(pts[::-1]))):
        for j, o in enumerate(s):
            cmd = 'M' if (k == 0 and j == 0) else o[0]
            d.append(cmd + ' '.join(r(q) for q in o[1:]))
    return ' '.join(d) + ' Z'
S = json.load(open('style/stencils.json'))
def use(i, kind, x, y, k=1.0, mirror=False):
    (ax, ay), (w, h) = S[kind]['anchor_px'], S[kind]['size_px']
    f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    t = f' transform="translate({2*x} 0) scale(-1 1)"' if mirror else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-{kind}" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w*k)}" height="{f(h*k)}"{t}/>'
T = [(975,674,.92,0),(1008,666,1.06,1),(813,888,1,0),(1312,838,.94,0),(1340,872,1.07,0),(1312,896,1,1)]
H = [ # west, middle, north-east, east hill: at the arcs of the game map
 (706,950,1.05,0),(757,974,.95,1),(713,1002,1,0),
 (961,848,1.05,1),(905,876,1,0),
 (1245,620,1.05,0),(1281,618,.92,1),(1247,665,.95,1),(1240,710,1.08,0),(1217,749,.95,1),
 (1408,733,1.08,0)]
K = [(932,675,1.08,0),(926,682,.95,1),(825,813,1.08,0),(824,821,.95,1),(829,828,1,0),(650,1034,.9,0),(678,1179,.92,1),(950,1597,.9,0)]
hi, pa = [], []
for n, p in R.items(): hi.append(f'<path id="{n}" data-layer="decorations" class="rm-f-road" d="{path(p)}"/>')
for n, (x,y,k,m) in enumerate(T, 1): hi.append(use(f'tree.{n}', 'tree', x, y, k, m))
for n, (x,y,k,m) in enumerate(H, 1): hi.append(use(f'hill.{n}', 'hill', x, y, k, m))
for n, (x,y,k,m) in enumerate(K, 1): (pa if y > 1400 else hi).append(use(f'rock.{n}', 'rock', x, y, k, m))
s = open('decor.svg').read()
for g, items in (('highlands', hi), ('aulgung-pass', pa)):
    s = re.sub(rf'(<g id="{g}"[^>]*>\n)', lambda m: m[1] + '\n'.join(items) + '\n', s)
open('out/decor.svg', 'w').write(s)
json.dump({"units":"px","labels":[{"id":"region.aulgung-pass","type":"region","anchor":{"map":[1115,1152]},
 "label":{"text":"Aulgung\nPass","offset":[0,0],"align":"center","valign":"middle"},
 "note":"gamemap: printed at (1115, 1193), on two lines as there; moved up 41 px so that no grid line runs through it"}]}, open('out/labels.json','w'), indent=1)
