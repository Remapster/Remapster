import json
import numpy as np
from shapely.geometry import shape, LineString
from shapely.ops import unary_union
h = np.load('scratch/h.npy')
g = json.load(open('walkable.geojson'))
ps = [(f['properties'], shape(f['geometry']).buffer(0)) for f in g['features']]
print({k: str(v)[:60] for k, v in ps[0][0].items()})
big = max((p for _, p in ps), key=lambda p: p.area)
for y in (860, 870, 880, 890, 990, 1000, 1010, 1020, 1030, 1120, 1140, 1160, 1180, 1190):
    c = big.intersection(LineString([(1360, y), (1560, y)]))
    print(y, [tuple(round(v) for v in (s.bounds[0], s.bounds[2])) for s in getattr(c, 'geoms', [c]) if s.length],
          ' '.join('%.1f' % h[y*4, x*4] for x in range(1372, 1452, 4)))
