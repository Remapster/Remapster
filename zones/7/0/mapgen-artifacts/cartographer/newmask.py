# the Tor's floor as a mask at 16 per px, from the smooth surface
import sys,re,json;sys.path[:0]=['.','scratch']
import numpy as np,shapely
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box
from surf import surface,slope
def rings(d):return [[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
def shapes(svg,pat):
    out=[]
    for m in re.finditer(r'<path [^>]*/>',open(svg).read()):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
        if re.match(pat,a['id']): 
            r=rings(a['d'])
            if len(r[0])<3: continue
            out.append((a['id'],Polygon(r[0],[q for q in r[1:] if len(q)>2]).buffer(0)))
    return out
f,k,o,fin,g=surface()
# plants: small spots that stand out over what is round them
med=nd.median_filter(np.where(fin,g,-99),size=7)
sp=fin&(g-med>.7);l,n=nd.label(sp,np.ones((3,3)));ar=np.bincount(l.ravel());sp&=ar[l]<=14
h=np.where(sp,np.nan,g)
idx=nd.distance_transform_edt(np.isnan(h)&fin|~fin,return_distances=False,return_indices=True)
h=np.where(sp,h[tuple(idx)],g)
gy,gx,s=slope(h,k);s=nd.median_filter(s,size=3);s[~fin]=90
yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];X,Y=o[0]+(xx+.5)/k,o[1]+(yy+.5)/k
# flatter than the faces above and below: narrow ledges a little over the limit
fi=np.where(fin,h,0);c=nd.gaussian_filter(fin.astype(float),3)+1e-6;G=nd.gaussian_filter(fi,3)/c;uy,ux=np.gradient(G);m=np.hypot(uy,ux)+1e-6;uy/=m;ux/=m
def look(a,r):return nd.map_coordinates(a,[yy+uy*r,xx+ux*r],order=1,mode='nearest')
up=np.max([look(s,r) for r in(2,3,4,5,6)],0);dn=np.max([look(s,-r) for r in(2,3,4,5,6)],0)
def base(lim=50,top=62,rel=10):
    a=s<lim;t=(s<top)&(up>s+rel)&(dn>s+rel)&fin
    return a,t
if __name__=='__main__':
    from PIL import Image
    a,t=base();old=shapely.union_all([p for i,p in shapes('scratch/prev.svg','floor-(3|4)')]);pl=shapely.union_all([p for i,p in shapes('scratch/prev.svg','floor-2')])
    w=shapely.contains_xy(old,X,Y);p=shapely.contains_xy(pl,X,Y)
    im=np.full(f.shape+(3,),255,'uint8');im[~fin]=(120,120,220)
    im[(w|p)&~a&~t]=(255,120,120);im[a&~(w|p)]=(120,220,120);im[a&(w|p)]=(225,225,205);im[p&a]=(235,215,160);im[t&(w|p)&~a]=(200,190,90);im[t&~a&~(w|p)]=(30,140,30)
    x0,y0,x1,y1=1244,1018,1384,1186
    q=im[int((y0-o[1])*k):int((y1-o[1])*k),int((x0-o[0])*k):int((x1-o[0])*k)]
    Image.fromarray(q).resize((q.shape[1]*3,q.shape[0]*3),0).save('scratch/cmp.png')
