import pickle, subprocess, sys
from shapely.geometry import Point
wet, floor = pickle.load(open('scratch/faces.pkl', 'rb'))
wet = [f for f in wet if not f.contains(Point(1400, 968))]
def d(f):
    f = f.simplify(0)
    return ' '.join('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in r.coords[:-1]) + ' Z' for r in [f.exterior, *f.interiors])
wells = [f for f in wet if f.area < 2000]
chan = [f for f in wet if f.area >= 2000]
print(len(chan), len(wells), sum(f.intersection(floor).area for f in wet))
for area, i, fs in (('walkways', 'water.channels', chan), ('south-chamber', 'water.deck-wells', wells)):
    x = f'<path id="{i}" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{" ".join(map(d, fs))}"/>'
    subprocess.run([sys.executable, 'svgq.py', 'add', area, x], check=True)
