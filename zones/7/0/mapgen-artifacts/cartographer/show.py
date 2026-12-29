# show.py x0 y0 x1 y1 zoom out layer...  slope picture with outlines: old (red), raw (blue), svg (black)
import sys;sys.path[:0]=['.','scratch']
from newmask import *
from PIL import Image,ImageDraw
x0,y0,x1,y1=map(int,sys.argv[1:5]);z=int(sys.argv[5]);out=sys.argv[6];L=sys.argv[7:]
c=lambda a:a[int((y0-o[1])*k):int((y1-o[1])*k),int((x0-o[0])*k):int((x1-o[0])*k)]
v=c(s);im=np.clip(255-v*2.2,40,255);im=np.stack([im]*3,-1);im[~c(fin)]=(120,120,230)
im=Image.fromarray(im.astype('uint8')).resize(((x1-x0)*z,(y1-y0)*z),0);d=ImageDraw.Draw(im)
def draw(G,col,w=2,dots=False):
    for p in getattr(G,'geoms',[G]):
        if p.geom_type!='Polygon' or not p.intersects(box(x0,y0,x1,y1)):continue
        for r in[p.exterior,*p.interiors]:
            q=[((x-x0)*z,(y-y0)*z) for x,y in r.coords];d.line(q,fill=col,width=w)
            if dots:
                for a,b in q:d.rectangle([a-2,b-2,a+2,b+2],fill=col)
if 'old' in L:draw(shapely.MultiPolygon([p for i,p in shapes('scratch/prev.svg','floor-[234]')]),(255,60,60),1)
if 'raw' in L:draw(shapely.from_wkb(open('scratch/raw.wkb','rb').read()),(20,60,255))
for a in L:
    if a.endswith('.svg'):
        draw(shapely.MultiPolygon([p for i,p in shapes(a,'floor-2')]),(0,140,0),2,True);draw(shapely.MultiPolygon([p for i,p in shapes(a,'floor-[34]')]),(0,60,255),2,True);[draw(p,(120,60,0),2) for i,p in shapes(a,"wall-")]
if 'h' in L:
    st=2
    for y in range(y0+1,y1,st):
        for x in range(x0+1,x1,st):
            a=h[int((y-o[1]+.25)*k),int((x-o[0]+.25)*k)]
            if np.isfinite(a):d.text(((x-x0)*z,(y-y0)*z),f'{a:.0f}',fill=(200,0,160))
for a in range(x0,x1,4):d.text(((a-x0)*z,0),str(a),fill='red',stroke_width=2,stroke_fill='white')
for a in range(y0,y1,4):d.text((0,(a-y0)*z),str(a),fill='red',stroke_width=2,stroke_fill='white')
im.save(out)
