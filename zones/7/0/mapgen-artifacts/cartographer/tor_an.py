import sys;sys.path.insert(0,'.')
import numpy as np,json,shapely,measure
from shapely.geometry import shape
from scipy import ndimage as nd
from PIL import Image
fs=json.load(open('walkable.geojson'))['features']
b=(1240,1010,1390,1190)
f,k,o=measure.heights('land',*b)
ys,xs=np.mgrid[0:f.shape[0],0:f.shape[1]];X=o[0]+(xs+.5)/k;Y=o[1]+(ys+.5)/k
W=shapely.union_all([shape(q['geometry']).buffer(0) for q in fs])
w=shapely.contains_xy(W,X,Y)
fin=np.isfinite(f)
def sm(sig):
    a=nd.gaussian_filter(np.where(fin,f,0),sig);c=nd.gaussian_filter(fin.astype(float),sig);return np.where(fin,a/np.maximum(c,1e-6),np.nan)
for sig in(1,1.5,2):
    g=sm(sig);gy,gx=np.gradient(g,1.25/k);s=np.degrees(np.arctan(np.hypot(gx,gy)))
    s=np.where(np.isfinite(s),s,90)
    print('sigma',sig,'slope at the walkable edge / inside pct',np.percentile(s[w],[50,90,95,99]).round(1),'outside',np.percentile(s[~w&fin],[5,25,50]).round(1))
    top=(int((1105-o[1])*k),int((1300-o[0])*k));gr=(int((1015-o[1])*k),int((1300-o[0])*k))
    for lim in range(30,64,2):
        for nm,m in(('slope',s<lim),('slope+walk',(s<lim)&w)):
            l,_=nd.label(m);a=l[top[0]-3:top[0]+4,top[1]-3:top[1]+4].max();c=l[gr[0]-3:gr[0]+4,gr[1]-3:gr[1]+4].max()
            print(lim,nm,'JOINED' if a==c and a else '-',end='; ')
    print()
l,_=nd.label(w);print('walkable alone: top',l[top],'ground',l[gr])
# pieces of the walkable floor here, with heights
for q in fs:
    g=shape(q['geometry'])
    if g.intersects(shapely.box(1250,1025,1376,1180)) and g.area>3: print(q['properties'],round(g.area,1),[round(v) for v in g.bounds])
