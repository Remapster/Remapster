import json,sys,numpy as np,shapely
sys.path.insert(0,'.')
from shapely.geometry import shape,Polygon
z=np.load('scratch/h.npz');sl=z['sl'];h=z['h']
import measure as M
from scipy import ndimage as nd
g=json.load(open('scratch/geo.json'))
F=Polygon(g['floor'][0]).buffer(4)
fl=shapely.union_all([F]+[Polygon(c).buffer(4) for c in g['ctx'].values()])
W=shapely.union_all([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['piece']==0])
flat=M.mask_polygon((sl<0.5)&~np.isnan(h),1.0,(400,440))
m=W.intersection(flat).difference(fl).buffer(-2).buffer(2)
for p in sorted(m.geoms,key=lambda p:-p.area)[:25]:
    c=p.representative_point();print(round(p.area),[round(v) for v in p.bounds],'h',round(float(h[int(c.y)-440,int(c.x)-400]),1),'gap to floor',round(p.distance(F),1))
