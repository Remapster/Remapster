import json,sys
sys.path.insert(0,'.')
import measure as m, numpy as np, shapely, pickle
from shapely.geometry import shape,box,LineString,Point,Polygon,MultiPolygon
from shapely.ops import unary_union
from scipy import ndimage as nd
f,k,o=m.heights('land',448,448,1616,1460)
print(f.shape,k,o)
f=f[::2,::2];k/=2
sea=np.isfinite(f)&(f<-10)
# L10: land next to sea; void counts as land
land=nd.binary_closing(nd.binary_opening(np.isfinite(f)&(f>-10),iterations=3),iterations=3)
strip=np.isfinite(f)&(f>-10)&(nd.median_filter(np.nan_to_num(f,nan=99),size=9)<5.5)
strip=nd.binary_opening(nd.binary_closing(strip,iterations=4),iterations=5)
P=lambda a:m.mask_polygon(a,k,o)
pickle.dump((P(land),P(strip),P(sea)),open('scratch/m.pkl','wb'))
d=json.load(open('walkable.geojson'))
W=unary_union([shape(x['geometry']).buffer(0) for x in d['features'] if x['properties']['piece'] not in(2,3,7)])
C=W.buffer(2.5).buffer(-2.5)
cr=C.difference(W.buffer(.01))
print('cracks')
for g in sorted(getattr(cr,'geoms',[cr]),key=lambda g:-g.area):
    b=g.bounds
    if max(b[2]-b[0],b[3]-b[1])>6 and g.centroid.distance(C.boundary)>5: print([round(x) for x in b],round(g.area,1))
