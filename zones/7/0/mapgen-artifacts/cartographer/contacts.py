import sys;sys.path[:0]=['.','scratch']
from newmask import *
from shapely.ops import unary_union,linemerge
raw=shapely.from_wkb(open('scratch/raw.wkb','rb').read())
P=dict(shapes('scratch/prev.svg','floor-200'))['floor-200'];hole=max((Polygon(r) for r in P.interiors),key=lambda z:z.area)
hs=Polygon(hole.exterior).buffer(.4).buffer(-.8).buffer(.4)
c=hs.exterior.intersection(raw);c=linemerge(c) if c.geom_type!='LineString' else c
for l in sorted(getattr(c,'geoms',[c]),key=lambda l:-l.length):
    if l.length<.25:continue
    q=[l.interpolate(t,True) for t in(0,.5,1)];hh=[]
    for t in(.2,.5,.8):
        a=l.interpolate(max(0,l.length*t-.1));b=l.interpolate(l.length*t+.1);n=np.array([b.y-a.y,-(b.x-a.x)]);n/=np.hypot(*n)+1e-9
        m=np.array([a.x,a.y]);hh.append([round(float(h[int((m[1]+n[1]*d-o[1])*k),int((m[0]+n[0]*d-o[0])*k)]),1) for d in(-1.5,-1,-.5,0,.5,1,1.5)])
    print('%.1f'%l.length,[(round(p.x,1),round(p.y,1)) for p in q],hh)
print('--- old joins: heights along')
for i,j in enumerate(json.load(open('scratch/joins.json'))):
    v=[round(float(h[int((y-o[1])*k),int((x-o[0])*k)]),1) for x,y in j]
    a,b=j[0],j[-1];print(i,a,b,'inside new %.0f%%'%(100*LineString(j).intersection(raw).length/max(.01,LineString(j).length)) if len(j)>1 else '',v)
