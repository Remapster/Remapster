# sheet.py x0 y0 x1 y1 zoom out : slope picture, new fitted floor filled and its points
import sys;sys.path[:0]=['.','scratch']
from newmask import *
from PIL import Image,ImageDraw
x0,y0,x1,y1=map(int,sys.argv[1:5]);z=int(sys.argv[5]);out=sys.argv[6]
c=lambda a:a[int((y0-o[1])*k):int((y1-o[1])*k),int((x0-o[0])*k):int((x1-o[0])*k)]
v=c(s);im=np.clip(255-v*2.2,40,255);im=np.stack([im]*3,-1);im[~c(fin)]=(120,120,230)
im=Image.fromarray(im.astype('uint8')).resize(((x1-x0)*z,(y1-y0)*z),0);ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
def draw(G,col,f):
    for p in getattr(G,'geoms',[G]):
        if p.geom_type!='Polygon' or not p.intersects(box(x0,y0,x1,y1)):continue
        m=Image.new('L',im.size,0);e=ImageDraw.Draw(m);q=lambda r:[((x-x0)*z,(y-y0)*z) for x,y in r.coords]
        e.polygon(q(p.exterior),fill=f)
        for r in p.interiors:e.polygon(q(r),fill=0)
        ov.paste(Image.new('RGBA',im.size,col+(f,)),(0,0),m.point(lambda t:255 if t else 0))
        for r in[p.exterior,*p.interiors]:
            d.line(q(r),fill=col+(255,),width=2)
            for a,b in q(r):d.rectangle([a-2,b-2,a+2,b+2],fill=col+(255,))
L=lambda f:shapely.from_wkb(open(f,'rb').read())
if len(sys.argv)>7:
    draw(shapely.MultiPolygon([p for i,p in shapes(sys.argv[7],'floor-2')]),(0,130,0),40);draw(shapely.MultiPolygon([p for i,p in shapes(sys.argv[7],'floor-(30|3[1-9]|4)')]),(0,60,255),60)
else: draw(L('scratch/plain.wkb'),(0,130,0),40);draw(L('scratch/T.wkb'),(0,60,255),60)
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB');d=ImageDraw.Draw(im)
for y in range(y0+1,y1,2):
    for x in range(x0+1,x1,2):
        a=h[int((y-o[1]+.25)*k),int((x-o[0]+.25)*k)]
        if np.isfinite(a):d.text(((x-x0)*z,(y-y0)*z),f'{a:.0f}',fill=(200,0,120))
for a in range(x0,x1,4):d.text(((a-x0)*z,0),str(a),fill='red',stroke_width=2,stroke_fill='white')
for a in range(y0,y1,4):d.text((0,(a-y0)*z),str(a),fill='red',stroke_width=2,stroke_fill='white')
im.save(out)
