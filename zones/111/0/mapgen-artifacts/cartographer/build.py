"""Beaucidine Glacier: builds out/drawing.svg from the walkable floor (outer edge) and the height map (cliffs between terraces)."""
import json, sys, re
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import shapely
from shapely.geometry import shape, LineString, MultiLineString, Polygon, box, Point
from shapely.ops import unary_union, linemerge, substring
R=Path(__file__).resolve().parent.parent
Image.MAX_IMAGE_PIXELS=None
X0,Y0,X1,Y1=540,430,1450,1600
def load():
    a=np.asarray(Image.open(R/'heightmap.glacier.webp').crop((X0*4,Y0*4,X1*4,Y1*4))).astype(float)
    h=-29.28+a[...,0]/255*151.2; h[a[...,3]==0]=np.nan
    return h
def march(z,lev,x0,y0,step):
    """Marching squares; closed and open lines as arrays of points."""
    z=np.where(z==lev,lev+1e-6,z); A=z>lev; segs=[]
    def fr(a,b): return (lev-a)/(b-a)
    a,b,c,d=z[:-1,:-1],z[:-1,1:],z[1:,1:],z[1:,:-1]
    code=(A[:-1,:-1]*1+A[:-1,1:]*2+A[1:,1:]*4+A[1:,:-1]*8)
    T={1:['LT'],2:['TR'],3:['LR'],4:['RB'],5:['LT','RB'],6:['TB'],7:['LB'],8:['LB'],9:['TB'],10:['TR','LB'],11:['RB'],12:['LR'],13:['TR'],14:['LT']}
    for r,q in zip(*np.nonzero((code>0)&(code<15))):
        def pt(e):
            if e=='T': return (x0+(q+fr(a[r,q],b[r,q]))*step, y0+r*step)
            if e=='B': return (x0+(q+fr(d[r,q],c[r,q]))*step, y0+(r+1)*step)
            if e=='L': return (x0+q*step, y0+(r+fr(a[r,q],d[r,q]))*step)
            return (x0+(q+1)*step, y0+(r+fr(b[r,q],c[r,q]))*step)
        for e in T[code[r,q]]:
            p,w=pt(e[0]),pt(e[1])
            p=tuple(round(v,4) for v in p); w=tuple(round(v,4) for v in w)
            if p!=w: segs.append((p,w))
    if not segs: return []
    m=linemerge(MultiLineString(segs)); ls=m.geoms if m.geom_type!='LineString' else [m]
    return [np.array(l.coords) for l in ls]
def lines_at(h,lev): return march(h[::2,::2],lev,X0+.125,Y0+.125,.5)
def closefloor(g,r): return g.buffer(r).buffer(-r)
def largest(g): return max(g.geoms,key=lambda p:p.area) if g.geom_type=='MultiPolygon' else g
h=load(); nan=np.isnan(h)
idx=ndi.distance_transform_edt(nan,return_distances=False,return_indices=True)
hf=h[tuple(idx)]
hs=ndi.gaussian_filter(hf,3)
gy,gx=np.gradient(hs); grad=np.hypot(gx,gy)*4   # yalm per px
walk=json.load(open(R/'walkable.geojson'))['features']
W=[shape(f['geometry']).buffer(0) for f in walk]
main=W[0]
def region(b,lo,hi,seed):
    c0,r0,c1,r1=[int(v) for v in ((b[0]-X0)*4,(b[1]-Y0)*4,(b[2]-X0)*4,(b[3]-Y0)*4)]
    m=np.zeros(h.shape,bool); m[r0:r1,c0:c1]=((hf>=lo)&(hf<=hi))[r0:r1,c0:c1]
    m=ndi.binary_opening(m,iterations=3)
    lab,_=ndi.label(m); l=lab[int((seed[1]-Y0)*4),int((seed[0]-X0)*4)]
    assert l, seed
    m=ndi.binary_fill_holes(lab==l)
    z=np.pad(m,1).astype(float)
    return largest(unary_union([Polygon(l).buffer(0) for l in march(z,.5,X0-.125,Y0-.125,.25) if len(l)>3]))
