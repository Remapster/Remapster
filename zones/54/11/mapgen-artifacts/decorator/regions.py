import re,json,numpy as np
from PIL import Image
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
t=open('drawing.svg').read()
fl=[];ln=[]
for m in re.finditer(r'<path ([^>]*)/>',t):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1])); 
    subs=[]
    for s in re.split(r'(?=M)',a['d']):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
        if len(p)>1: subs.append((p,'Z' in s))
    if a['id'].startswith('floor'):
        g=None
        for p,z in subs:
            q=Polygon(p).buffer(0) if len(p)>2 else None
            if q is None: continue
            g=q if g is None else g.symmetric_difference(q)
        fl.append(g)
    else:
        for p,z in subs: ln.append(LineString(p+[p[0]] if z else p))
F=unary_union(fl); W=unary_union(ln)
if __name__=='__main__':
    wat=np.array(Image.open('water.webp').convert('RGBA')); print(wat.shape, wat[1000,1200],wat[100,100],wat[1700,1700])
    gm=np.array(Image.open('gamemap.webp').convert('RGB').resize((2048,2048),3)).astype(int)
    free=box(400,300,1700,1600)-F.buffer(.3)-W.buffer(.8)
    for i,c in enumerate(sorted(free.geoms,key=lambda c:-c.area)):
        if c.area<25: continue
        p=c.representative_point(); b=c.buffer(-4)
        if b.is_empty: b=c.buffer(-1)
        if b.is_empty: continue
        x0,y0,x1,y1=map(int,b.bounds); pts=[(x,y) for x in range(x0,x1,3) for y in range(y0,y1,3) if b.contains(Point(x,y))]
        if not pts: continue
        g=np.mean([gm[min(y+4,2047),min(x+4,2047)] for x,y in pts],0).round()
        w=np.mean([wat[int(y*wat.shape[0]/2048),int(x*wat.shape[1]/2048)] for x,y in pts],0).round()
        print(i,int(c.area),[int(v) for v in c.bounds],int(p.x),int(p.y),'gm',g,'r-b',g[0]-g[2],'w',w)
