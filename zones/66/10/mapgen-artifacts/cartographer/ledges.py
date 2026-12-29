"""First pass: outline and bank lines, from the walkable floor and the height map. Prints candidates and draws them."""
import json, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ni
from shapely.geometry import Polygon, LineString, box, Point, MultiLineString, shape
from shapely.ops import unary_union, linemerge
from PIL import Image, ImageDraw
from steep import load
H=load()
W=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
HALLS={ # box, upper level, lower level
 'nw-hall':((836,780,946,948),3.6,-.4),
 'ne-hall':((974,780,1140,948),-2.4,-5.3),
 'sw-hall':((780,964,947,1084),3.6,-.4),
 'se-hall':((974,972,1204,1140),-8.6,-11.1)}
hi=ni.maximum_filter(np.where(np.isnan(H),-99,H),5); lo=ni.minimum_filter(np.where(np.isnan(H),99,H),5)
STEEP=np.where(np.isnan(H),0,hi-lo)
def region(mask,b):
    x0,y0,_,_=b
    ps=[]
    for y in range(mask.shape[0]):
        r=np.flatnonzero(np.diff(np.r_[0,mask[y].astype(int),0]))
        for a,c in zip(r[::2],r[1::2]): ps.append(box(x0+a/2,y0+y/2,x0+c/2,y0+y/2+.5))
    return unary_union(ps)
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    g=linemerge([l for l in g.geoms if l.geom_type=='LineString'])
    return [g] if g.geom_type=='LineString' else list(g.geoms)
def halls():
    res={}
    for n,(b,up,low) in HALLS.items():
        x0,y0,x1,y1=b
        h=H[y0*2:y1*2,x0*2:x1*2]; ok=~np.isnan(h)
        h=np.where(ok,h,99)
        h=ni.median_filter(h,5)
        def clean(m,amin):
            # drop islands (either way) smaller than amin pixels
            for v in (True,False):
                lab,k=ni.label(m==v)
                a=ni.sum(np.ones(m.shape),lab,range(1,k+1))
                for i,s in enumerate(a,1):
                    if s<amin: m=np.where(lab==i,not v,m)
            return m
        u=clean(h>up,700); l=clean(h>low,700)
        u=ni.binary_opening(ni.binary_closing(u,iterations=2),iterations=2); 
        inner=W.buffer(-1.2)
        out=[]
        for kind,m in (('upper',u),('lower',l)):
            g=region(m,b).buffer(1.2).buffer(-2.4).buffer(1.2)
            for ln in lines(g.boundary.intersection(inner.intersection(box(x0+1,y0+1,x1-1,y1-1)))):
                if ln.length<8: continue
                ln=ln.simplify(.9)
                out.append((kind,ln))
        res[n]=out
    return res
if __name__=='__main__':
    z=4; ox,oy=740,760
    im=Image.open('scratch/steep.png').crop((0,160,960,960)).resize((1920*1,1600),0)
    d=ImageDraw.Draw(im)
    for n,ls in halls().items():
        for k,l in ls:
            print(n,k,round(l.length),[(round(x),round(y)) for x,y in l.coords])
            d.line([((x-740)*z,(y-760)*z) for x,y in l.coords],fill=(0,80,255) if k=='upper' else (0,150,0),width=2)
    im.save('scratch/ledges.png')
