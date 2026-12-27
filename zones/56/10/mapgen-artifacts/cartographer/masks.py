import sys; sys.path.insert(0,'.')
import numpy as np, measure as M, shapely, json
from scipy import ndimage as nd
print('shapely',shapely.__version__)
f,k,o=M.heights('ground',740,860,1420,1484)
print(f.shape,k,o)
b,_,_=M.heights('bridges',740,860,1420,1484)
d=np.isfinite(b)&(~np.isfinite(f)|(b-f>1))
lab,n=nd.label(d)
for i,s in enumerate(nd.find_objects(lab)):
    a=(lab[s]==i+1).sum()[path]
    if a>8: print('bridge-over', [round(o[0]+s[1].start/k,1),round(o[1]+s[0].start/k,1),round(o[0]+s[1].stop/k,1),round(o[1]+s[0].stop/k,1)],a,np.nanmedian(b[lab==i+1]))
def at(F,u,v): return round(float(F[int((v-o[1])*k),int((u-o[0])*k)]),1)
print('rope S cross x=960',[(v,at(b,960,v)) for v in range(1206,1226)])
print('rope N cross y=1024',[(u,at(b,u,1024)) for u in range(1078,1100)])
print('rope S along',[(u,at(b,u,1215),at(f,u,1215)) for u in range(932,990,2)])
print('rope N along',[(v,at(b,1088,v),at(f,1088,v)) for v in range(994,1054,2)])
w=json.load(open('walkable.geojson'))
for F in w['features']:
    if F['properties']['piece'] in (138,139,14,15,36): print(F['properties'],F['geometry']['coordinates'][0])
