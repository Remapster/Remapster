import json,numpy as np
from shapely.geometry import shape,box,Point
g=json.load(open('walkable.geojson'))
fs=[(f['properties'],shape(f['geometry'])) for f in g['features']]
import collections
print(g['units'],collections.Counter(str(sorted(p.keys())) for p,_ in fs), collections.Counter(p.get('kind') for p,_ in fs))
for i,(p,s) in enumerate(fs):
  if s.area>120: print(i,p,[round(v) for v in s.bounds],round(s.area/2.56,1))
f=json.load(open('features.geojson'))
print(collections.Counter(x['properties'].get('kind') or str(list(x['properties'])[:4]) for x in f['features'] if x.get('properties')))
H=np.load('scratch/H.npy')
def show(x0,y0,x1,y1,s=4):
  for y in range(y0,y1,s): print(y,' '.join('%5.1f'%H[int(y*2+1),int(x*2+1)] if H[int(y*2+1),int(x*2+1)]>-90 else '   . ' for x in range(x0,x1,s)))
print('gate');show(412,976,468,1040,2)
print('door');show(336,284,356,316,2)
