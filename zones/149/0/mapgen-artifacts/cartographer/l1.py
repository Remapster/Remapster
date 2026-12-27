import json,shapely,numpy as np
from shapely.geometry import shape,box
P={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('kind')=='walkable'}
A=shapely.union_all(list(P.values()))
for n,b in dict(N=(1036,852,1080,872),W=(788,1036,812,1074),E=(1100,1046,1144,1066),S=(1164,1236,1208,1258)).items():
    b0=(b[0]+b[2])/2;m=(b[1]+b[3])/2
    if n=='W': print(n,A.intersection(box(b[0],1056,b[2],1057)).bounds)
    else: print(n,A.intersection(box(b0,b[1],b0+1,b[3])).bounds)
import numpy as np
z=np.load('scratch/lab.npz');h=z['h'];from scipy import ndimage as nd
s=(slice((998-640)*2,(1064-640)*2),slice((1228-440)*2,(1272-440)*2));m=(h[s]>1.8)&(h[s]<5.2)
l,c=nd.label(m);k=l==l[(1015-998)*2,(1250-1228)*2];k=nd.binary_opening(k,np.ones((4,4)))
p=shapely.union_all([box(1228+x/2,998+y/2,1228.5+x/2,998.5+y/2) for y,x in zip(*np.nonzero(k))]).simplify(1.3);print(p)
for t in ('fort','under'): pass
print([(k,list(map(lambda c:tuple(np.round(c).astype(int).tolist()),P[k].exterior.coords))) for k in(35,38,46)])
