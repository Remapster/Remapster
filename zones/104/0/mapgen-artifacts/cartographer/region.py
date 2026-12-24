import json,sys;sys.path.insert(0,'.')
import numpy as np,shapely,measure as M
from shapely.geometry import shape,Point
from scipy import ndimage as nd
z=np.load('scratch/h.npz');h=z['h'];sl=z['sl'];bad=np.isnan(h)
m=(sl<0.8)&~bad;l,n=nd.label(m)
seeds=[(1105,1105),(700,1080),(1060,1100),(980,1220)]
keep=np.zeros_like(m)
for x,y in seeds: keep|=l==l[y-440,x-400]
keep=nd.binary_dilation(keep,iterations=3)
R0=M.mask_polygon(keep,1.0,(400,440))
W=shapely.union_all([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['kind']=='walkable' and f['properties']['piece']==0])
R=W.intersection(R0).buffer(-1.6).buffer(1.6)
R=max(R.geoms,key=lambda g:g.area) if R.geom_type=='MultiPolygon' else R
print(R.area,R.bounds,len(R.interiors))
for i in sorted(R.interiors,key=lambda r:-shapely.Polygon(r).area):
    p=shapely.Polygon(i)
    if p.area>6: print(round(p.area),[round(v) for v in p.bounds],i.is_ccw)
open('scratch/R.wkt','w').write(R.wkt)
