import sys;sys.path.insert(0,'.')
import numpy as np,json,shapely,measure
from shapely.geometry import shape
from scipy import ndimage as nd
from PIL import Image
def tor(b=(1240,1014,1388,1188),lim=50,sig=.8):
    f,k,o=measure.heights('land',*b);fin=np.isfinite(f)
    ys,xs=np.mgrid[0:f.shape[0],0:f.shape[1]]
    w=shapely.contains_xy(shapely.union_all([shape(q['geometry']).buffer(0) for q in json.load(open('walkable.geojson'))['features']]),o[0]+(xs+.5)/k,o[1]+(ys+.5)/k)
    c=nd.gaussian_filter(fin.astype(float),sig);g=np.where(fin,nd.gaussian_filter(np.where(fin,f,0),sig)/np.maximum(c,1e-6),np.nan)
    gy,gx=np.gradient(g,1.25/k);s=np.degrees(np.arctan(np.hypot(gx,gy)));s=np.where(np.isfinite(s),s,90)
    m=w&(s<lim)
    # a steep strip counts only where it is more than a step: over 1 yalm from side to side
    l,n=nd.label(w&~m,np.ones((3,3)))
    for i,sl in enumerate(nd.find_objects(l),1):
        q=l[sl]==i;v=f[sl][q]
        if q.sum()<6 or v.max()-v.min()<1.0: m[sl]|=q
    return f,k,o,w,s,m
if __name__=='__main__':
    ims=[]
    for lim in(50,56,62):
        f,k,o,w,s,m=tor(lim=lim);v=np.nan_to_num((f+42)/72)*225+20
        im=np.stack([v,v,v*.8],-1);im[~m]=(150,50,40);im[~w]=(70,10,10)
        ims.append(np.clip(im,0,255).astype('uint8'))
        l,n=nd.label(m);print(lim,'pieces over 20 pixels',(np.bincount(l.ravel())[1:]>20).sum())
    Image.fromarray(np.hstack(ims)).resize((ims[0].shape[1]*3*1,ims[0].shape[0]*1),0).save('scratch/mask3.png')
    for a,lim in zip(ims,(50,56,62)): Image.fromarray(a).resize((a.shape[1]*3,a.shape[0]*3),0).save(f'scratch/mask{lim}.png')
