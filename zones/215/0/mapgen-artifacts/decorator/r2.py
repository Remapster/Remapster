import sys; sys.path.insert(0,'scratch')
from geo import *
from shapely.geometry import LineString
import numpy as np
D=paths('drawing.svg'); C=paths('out/decor.svg')
fl=poly(D['floor-100'][1]); w=poly(C['ways-west'][1])
for r in (0,.3,.5,.8,1,1.2,1.5): print(r, fl.buffer(-r).symmetric_difference(w).area)
# distance of the ways' edge from the floor's edge
b=fl.boundary; pts=[w.boundary.interpolate(t) for t in np.arange(0,w.boundary.length,5)]
d=np.array([b.distance(p) for p in pts]); print('dist pct',np.percentile(d,[1,5,25,50,75,95,99]))
# composed wall geometry
M=open('preview/map.svg').read()
i=M.find('ways-west'); print(M[i-200:i+400])
for m in re.finditer(r'<(?:path|g)[^>]{0,80}id="(wall-5\d\d|floor-100|ways-east|cliff-7)"[^>]{0,400}',M): print(m[0][:500]); 
