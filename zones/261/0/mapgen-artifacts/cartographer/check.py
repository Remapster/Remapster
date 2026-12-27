import re, subprocess, sys
import shapely
from shapely.geometry import Point, Polygon, LineString
s = open('out/drawing.svg').read()
fl = []
for m in re.finditer(r'<path id="floor-\d+"[^>]*? d="([^"]+)"', s):
    r = [[tuple(map(float, p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+', x)] for x in m[1].split('Z') if ',' in x]
    fl.append(Polygon(r[0], r[1:]))
allf = shapely.union_all(fl)
for m in re.finditer(r'^\| ([a-z_\d]+) \| \((\d+), (\d+)\) \|', open('brief.md').read(), re.M):
    p = Point(int(m[2]), int(m[3]))
    inside, d = allf.covers(p), p.distance(allf.boundary)
    if not inside or d < 2:
        print(m[1], (p.x, p.y), 'inside' if inside else 'OUT', round(d, 1))
out = subprocess.run(['./mgpy', 'measure.py', 'drops', '560', '600', '1545', '1480', '--drawing', '--top', '0'], capture_output=True, text=True).stdout
inner = fl[0].buffer(-2.5)
for l in out.splitlines():
    m = re.search(r'([\d.]+) yalm down.*?([\d.]+) long\s+\((\d+), (\d+)\) -> \((\d+), (\d+)\)', l)
    if m and float(m[2]) > 3:
        g = LineString([(int(m[3]), int(m[4])), (int(m[5]), int(m[6]))])
        if inner.intersection(g).length > g.length * .5: print('drop inside', l.strip()[:150])
