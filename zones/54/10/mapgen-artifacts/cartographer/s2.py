import sys,json,shapely,numpy as np
sys.path.insert(0,'.')
import measure as M
from scipy import ndimage as nd
from shapely.geometry import shape,Polygon,box
B=(464,480,1424,1600)
def load(t):
    f,k,o=M.heights(t,*B); off=np.zeros(f.shape,bool)
    for w,m in M.not_floor(t,f,k,o): off|=m
    return f,off,k,o
f,off,k,o=load('reef')
fs=json.load(open('walkable.geojson'))['features']
W=shapely.union_all([shape(q['geometry']).buffer(0) for q in fs])
Wo=W.buffer(1.5).buffer(-3.7).buffer(2.2)
m=np.nan_to_num(f,nan=-9)>0.15
m&=~off
g=M.mask_polygon(m,k,o).buffer(0)
g=g.buffer(-2.2).buffer(3.4).buffer(-1.2)
out=[]
for p in g.geoms:
    a=p.intersection(Wo).area
    print(round(p.area),[round(v) for v in p.bounds],round(a/p.area,2)) if p.area>60 else 0
    if p.area>300 and a/p.area>.3:
        out.append(Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>25]))
g=shapely.MultiPolygon(out)
open('scratch/ground.wkt','w').write(g.wkt)
