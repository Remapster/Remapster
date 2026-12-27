import json,sys
from PIL import Image,ImageDraw
from shapely import wkt
v=json.load(open('scratch/vec.json'));G=wkt.loads(v['G']);W=wkt.loads(v['W'])
def pic(x0,y0,x1,y1,k,out):
    i=Image.new('RGB',((x1-x0)*k,(y1-y0)*k),'white')
    t=Image.open('scratch/seg.png').convert('RGB').crop((x0*2,y0*2,x1*2,y1*2)).resize(i.size)
    i=Image.blend(i,t,.35);d=ImageDraw.Draw(i);c=lambda p:((p[0]-x0)*k,(p[1]-y0)*k)
    for r in [G.exterior,*G.interiors]: d.line([c(p) for p in r.coords],fill='black',width=3)
    for p in getattr(W,'geoms',[W]): d.line([c(q) for q in p.exterior.coords],fill='blue',width=3)
    for n,q in enumerate(v['L']):
        d.line([c(p) for p in q],fill=(200,0,0),width=3);a=c(q[len(q)//2]);d.text((a[0]+3,a[1]),str(n),fill=(0,90,0))
    i.save(out)
pic(480,770,920,1190,4,'views/q1.png');pic(990,780,1270,1220,4,'views/q2.png');pic(1200,970,1560,1360,4,'views/q3.png');pic(490,1040,1500,1540,2,'views/q4.png')
