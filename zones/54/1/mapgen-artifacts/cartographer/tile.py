import sys; sys.path.insert(0,'scratch')
from base import *
import glob
from PIL import Image,ImageDraw,ImageFont
# usage: tile.py x0 y0 x1 y1 zoom name
x0,y0,x1,y1,z=map(int,sys.argv[1:6]); name=sys.argv[6]
import subprocess
subprocess.run(['./xi','crop','54','1',f'{x0},{y0}',f'{x1},{y1}','--zoom',str(z),'--maps','texture:reef','--ids','drawing','--gamma','2','--out','scratch/t'],stdout=subprocess.DEVNULL)
f=[p for p in glob.glob(f'scratch/t/texture*{x0}-{y0}-{x1}-{y1}-x{z}*.png')][0]
im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im)
c=lambda p:((p[0]-x0)*z,(p[1]-y0)*z)
B=box(x0,y0,x1,y1)
for s,p in W:
    if not s.intersects(B): continue
    for gg in getattr(s,'geoms',[s]):
        for r in [gg.exterior,*gg.interiors]:
            d.line([c(q) for q in r.coords],fill=(0,220,255) if p['level']==0 else (255,150,0),width=1)
used=[]
for i,(tr,l,h,k) in T.items():
    if tr!='reef' or not l.intersects(B): continue
    d.line([c(q) for q in l.coords],fill=(255,40,220),width=2)
    m=l.intersection(B); q=c(m.interpolate(.5,normalized=True).coords[0]) if m.length else c(l.coords[0])
    q=[min(q[0],im.width-40),q[1]]
    while any(abs(q[0]-u[0])<34 and abs(q[1]-u[1])<11 for u in used): q[1]+=11
    used.append(q); d.text(q,i[6:],fill=(255,255,90))
for x in range(x0-x0%40+40,x1,40): d.text(((x-x0)*z,0),str(x),fill=(255,90,90)); d.line([((x-x0)*z,10),((x-x0)*z,16)],fill=(255,90,90))
for y in range(y0-y0%40+40,y1,40): d.text((0,(y-y0)*z),str(y),fill=(255,90,90))
im.save(f'scratch/{name}.png')
