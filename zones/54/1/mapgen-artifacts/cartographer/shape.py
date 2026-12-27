# working floor shape: walkable L0+L1, opened to shed driftwood, for study
import sys; sys.path.insert(0,'scratch')
from base import *
P=unary_union([s for s,p in W if p.get('kind')!='interior' or True])
Q=P.buffer(.8).buffer(-.8)
O=Q.buffer(-2.2).buffer(2.2)
O=unary_union([g for g in getattr(O,'geoms',[O]) if g.area>120])
for g in sorted(getattr(O,'geoms',[O]),key=lambda g:-g.area):
    print(round(g.area),[round(b) for b in g.bounds],'holes',[([round(b) for b in Polygon(r).bounds],round(Polygon(r).area)) for r in g.interiors if Polygon(r).area>23])
from PIL import Image,ImageDraw
im=Image.new('RGB',(1560,2340),'#223'); d=ImageDraw.Draw(im)
c=lambda p:((p[0]-600)*2,(p[1]-370)*2)
for g in getattr(O,'geoms',[O]):
    d.polygon([c(p) for p in g.exterior.coords],fill='#cb8')
    for r in g.interiors: d.polygon([c(p) for p in r.coords],fill='#223')
for i,(tr,l,h,k) in T.items():
    if tr=='reef': d.line([c(p) for p in l.coords],fill='#c0c',width=2)
im.save('scratch/shape.png')
