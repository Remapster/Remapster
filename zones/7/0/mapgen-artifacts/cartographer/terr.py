# narrow ledges the 50 degree cut loses: pixels clearly flatter than what lies 1 to 1.6 px above and below them
import sys;sys.path[:0]=['.','scratch']
import numpy as np,measure,re,shapely,json
from scipy import ndimage as nd
from shapely.geometry import Polygon
from torslope import field
b=(1240,1014,1392,1192)
def terraces(svg='out/drawing.svg',sig=.5,rel=9,top=68):
    f,k,o=measure.heights('land',*b);g,gy,gx,s=field(f,k,sig);n=np.hypot(gx,gy)+1e-6
    G=field(f,k,1.2);uy,ux=G[1]/(np.hypot(G[1],G[2])+1e-6),G[2]/(np.hypot(G[1],G[2])+1e-6);uy=np.nan_to_num(uy);ux=np.nan_to_num(ux)
    yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];raw=np.where(np.isfinite(f),f,1e3);up=np.zeros(f.shape);dn=np.zeros(f.shape)
    s0=np.where(np.isfinite(s),s,90)
    for r in(3,4,5,6):
        up=np.maximum(up,nd.map_coordinates(s0,[yy+uy*r,xx+ux*r],order=1,mode='nearest'));dn=np.maximum(dn,nd.map_coordinates(s0,[yy-uy*r,xx-ux*r],order=1,mode='nearest'))
    P=[]
    for m in re.finditer(r'<path [^>]*/>',open(svg).read()):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
        if a['data-layer'].startswith('floor') :
            R=[[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in a['d'].split('M')[1:]]
            p=Polygon(R[0],[q for q in R[1:] if len(q)>2]).buffer(0)
            if p.intersects(shapely.box(*b)):P.append(p)
    U=shapely.union_all(P);X,Y=o[0]+(xx+.5)/k,o[1]+(yy+.5)/k;w=shapely.contains_xy(U,X,Y)
    t=(s0<top)&(up>s0+rel)&(dn>s0+rel)&~w&np.isfinite(f)
    return f,g,k,o,w,t,s0,X,Y
if __name__=='__main__':
    f,g,k,o,w,t,s,X,Y=terraces()
    l,n=nd.label(t,np.ones((3,3)));out=[]
    for i,sl in enumerate(nd.find_objects(l),1):
        q=l[sl]==i;x=X[sl][q];y=Y[sl][q];L=np.hypot(np.ptp(x),np.ptp(y))
        if q.sum()<5 or L<1.2:continue
        out.append((g[sl][q].mean(),L,q.sum(),x[0],y[0],x[-1],y[-1],s[sl][q].mean(),g[sl][q].min(),g[sl][q].max()))
    for r in sorted(out): print('h %.1f len %.1f n %d (%.1f,%.1f)-(%.1f,%.1f) slope %.0f  %.1f..%.1f'%r)
