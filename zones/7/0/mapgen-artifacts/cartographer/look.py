import sys;sys.path.insert(0,'.')
import numpy as np,json,shapely,measure
from shapely.geometry import shape
from PIL import Image
fs=[shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']]
W=shapely.union_all(fs)
for name,b,z in (('west',(560,780,860,1090),1),('west2',(620,1040,880,1270),1),('east',(1090,880,1520,1330),1),('tor',(1240,1010,1390,1190),2)):
    f,k,o=measure.heights('land',*b)
    ys,xs=np.mgrid[0:f.shape[0],0:f.shape[1]]
    w=shapely.contains_xy(W,o[0]+(xs+.5)/k,o[1]+(ys+.5)/k)
    gy,gx=np.gradient(f,1.25/k);s=np.degrees(np.arctan(np.hypot(gx,gy)))
    print(name,k,'walk share',w.mean(),'slope pct',np.nanpercentile(s,[50,75,90,95,99]))
    g=np.nan_to_num((f-np.nanmin(f))/(np.nanmax(f)-np.nanmin(f)))*200+40
    im=np.stack([g,g,g],-1)
    im[~w]=[200,30,30]                 # not walkable in the data
    im[w&(s>35)]=[240,160,40]          # walked, but steep
    im[~np.isfinite(f)]=[20,20,60]
    Image.fromarray(im.astype('uint8')).resize((f.shape[1]*z,f.shape[0]*z),0).save(f'scratch/{name}.png')
    print(Image.open(f'scratch/{name}.png').size)
