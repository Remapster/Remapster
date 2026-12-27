s=open('scratch/build.py').read()
a=s.index("lines=unary_union([r.boundary");b=s.index("from shapely.ops import split")
new='''import numpy as np
from PIL import Image,ImageDraw
Z=4;X0,Y0,X1,Y1=200,330,1640,1920
im=Image.new('L',((X1-X0)*Z,(Y1-Y0)*Z),0);dr=ImageDraw.Draw(im)
LAB={'-':0,'F':1,'S':2,'C':3,'X':4,'P':5,'T':6,'B':7}
def paint(g,v):
    for p in geoms(g):
        if p.geom_type!='Polygon' or p.is_empty: continue
        m=Image.new('1',im.size,0);d=ImageDraw.Draw(m)
        t=lambda r:[((x-X0)*Z,(y-Y0)*Z) for x,y in r.coords]
        d.polygon(t(p.exterior),fill=1)
        for h in p.interiors: d.polygon(t(h),fill=0)
        im.paste(v,mask=m)
for k in 'XCFSP': paint(R[k],LAB[k])
for r in rocks: paint(r,0)
paint(towers,LAB['T']);paint(fort,LAB['B']);paint(hut,LAB['B'])
A=np.array(im)
from collections import deque
# crumbs of a label (under 12 px2) go to the label round them
def comps(A):
    from shapely import box as _b
    H,Wd=A.shape;seen=np.zeros(A.shape,bool)
    return seen
inv={v:k for k,v in LAB.items()}
def segs(A):
    d=defaultdict(list)
    ys,xs=np.nonzero(A[:,1:]!=A[:,:-1])
    for y,x in zip(ys.tolist(),xs.tolist()):
        k=''.join(sorted(inv[int(A[y,x])]+inv[int(A[y,x+1])]));d[k].append(((x+1,y),(x+1,y+1)))
    ys,xs=np.nonzero(A[1:]!=A[:-1])
    for y,x in zip(ys.tolist(),xs.tolist()):
        k=''.join(sorted(inv[int(A[y,x])]+inv[int(A[y+1,x])]));d[k].append(((x,y+1),(x+1,y+1)))
    return d
A0=A
sg=segs(A)
polyall=[]
u=unary_union([LineString(q) for v in sg.values() for q in v])
for p in polygonize(u):
    if p.area<14*Z*Z:
        rp=p.representative_point();v=A[int(rp.y),int(rp.x)]
        nb=Counter()
        for x,y in p.exterior.segmentize(1).coords:
            for dx,dy in((1,1),(-1,-1),(1,-1),(-1,1)):
                yy,xx=int(y+dy),int(x+dx)
                if 0<=yy<A.shape[0] and 0<=xx<A.shape[1] and A[yy,xx]!=v: nb[int(A[yy,xx])]+=1
        if nb and not any(r.buffer(1).contains(Point(rp.x/Z+X0,rp.y/Z+Y0)) for r in rocks):
            t=nb.most_common(1)[0][0]
            m=Image.new('1',im.size,0);ImageDraw.Draw(m).polygon([(x-.5,y-.5) for x,y in p.exterior.coords],fill=1)
            mm=np.array(m)&(A==v);print('crumb',inv[int(v)],'->',inv[t],round(rp.x/Z+X0),round(rp.y/Z+Y0),round(p.area/Z/Z,1));A=A.copy();A[mm]=t
sg=segs(A)
nodes=Counter();allseg=[(k,q) for k,v in sg.items() for q in v]
deg=Counter();kinds=defaultdict(set)
for k,(p,q) in allseg:
    for z in(p,q): deg[z]+=1;kinds[z].add(k)
arcs=[]
from shapely.ops import linemerge as lm
for k,v in sg.items():
    m=lm([LineString(q) for q in v])
    for l in geoms(m): arcs.append((k,LineString([(x/Z+X0,y/Z+Y0) for x,y in l.coords])))
'''
s=s[:a]+new+s[b:]
s=s.replace("for l in arcs:\n    s=sides(l)","for s,l in arcs:")
s=s.replace("    onT=l.intersection(bnd.buffer(.01));\n","")
s=s.replace("else: print('??',s,c[:4],round(l.length))","else: print('??',s,c[:4],round(l.length))\n").replace("s in('CF','FX','-X','FP','-T')","s in('CF','FX','-X','FP','-T','ST')")
open('scratch/build.py','w').write(s)
