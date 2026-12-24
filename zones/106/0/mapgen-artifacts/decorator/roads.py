"""Roads: hand-read centre lines, pulled to the brightest band of the texture crop, as filled strips for decor.svg."""
import json
import numpy as np
from PIL import Image
from shapely.geometry import LineString
from shapely.ops import unary_union

PIC = 'views/texture.land-420-320-1700-1620-x2.png'
X0, Y0, Z = 420, 320, 2
im = np.asarray(Image.open(PIC).convert('RGB')).astype(float)
lum = im.mean(axis=2)
bright = np.clip(lum - 145, 0, 60)

# points in the x1 crop (add 420, 320); half width in px; area; snap
R = {
 'road.north': (3, 'east-highland', [(845,138),(848,158),(838,176),(805,175),(782,182),(780,215),(782,245),(775,268),(750,280),(746,310),(750,345),(742,365),(718,375),(712,398),(690,405),(680,430),(655,433),(652,470),(645,492),(625,500),(615,522),(590,530),(562,528),(556,550),(557,590),(560,620),(555,650),(530,658),(498,660),(492,680),(492,710),(518,722),(526,750),(524,775),(490,785),(440,787),(429,800),(430,850),(428,880),(432,908),(460,912),(492,910),(540,912),(556,895),(580,880),(610,880),(622,858),(645,845),(652,815),(652,770),(660,753),(690,752),(712,755),(718,775),(735,783),(800,784),(822,784)]),
 'road.spur-west': (2.5, 'east-highland', [(392,850),(410,849),(430,848)]),
 'road.spur-south': (2.5, 'east-highland', [(492,910),(494,930),(494,948)]),
 'road.bastok': (5.5, 'east-highland', [(818,784),(865,782),(876,760),(876,730),(890,718),(950,720),(972,708),(975,690),(1000,678),(1008,658),(1030,655),(1060,657),(1072,680),(1095,692),(1102,715),(1100,742)]),
 'road.west': (3, 'west-lowland', [(333,716),(332,745),(333,790),(328,808),(302,822),(298,845),(260,850),(212,848),(204,862),(206,895),(195,910),(150,912),(140,930),(142,960),(138,985),(148,1006),(190,1006),(232,1012),(238,1035),(238,1075)]),
}
out = {}
for name, (hw, area, pts) in R.items():
    l = LineString(pts)
    n = max(3, int(l.length / 7))
    prev = None
    res = []
    for i in range(n + 1):
        d = l.length * i / n
        p, a, b = l.interpolate(d), l.interpolate(max(0, d - 4)), l.interpolate(min(l.length, d + 4))
        nx, ny = -(b.y - a.y), b.x - a.x
        s = np.hypot(nx, ny); nx /= s; ny /= s
        o = np.arange(-9, 9.1, .5)
        px = np.clip(((p.x + o * nx) * Z).astype(int), 1, lum.shape[1] - 2)
        py = np.clip(((p.y + o * ny) * Z).astype(int), 1, lum.shape[0] - 2)
        w = np.array([bright[y - 1:y + 2, x - 1:x + 2].mean() for x, y in zip(px, py)])
        c = float((w * o).sum() / w.sum()) if w.sum() > 60 else 0.0
        res.append((p.x + c * nx + X0, p.y + c * ny + Y0))
    r = np.array(res)
    sm = r.copy()
    sm[1:-1] = (r[:-2] + 2 * r[1:-1] + r[2:]) / 4
    c = LineString(sm).simplify(1.0)
    g = c.buffer(hw, cap_style=1, join_style=1, quad_segs=2).simplify(0.7)
    def ring(q):
        return 'M' + ' L'.join(f'{round(x)},{round(y)}' for x, y in list(q.coords)[:-1]) + ' Z'
    d = ' '.join(ring(q) for q in [g.exterior, *g.interiors])
    out[name] = (area, d)
    print(name, area, round(c.length), len(g.exterior.coords), len(g.interiors))
json.dump(out, open('scratch/roads.json', 'w'))
