import json
from shapely.geometry import shape
from shapely.ops import unary_union
from PIL import Image, ImageDraw
d=json.load(open('walkable.geojson'))
F=[(f['properties'],shape(f['geometry']).buffer(0)) for f in d['features']]
U=unary_union([g for p,g in F]).buffer(1.2).buffer(-1.2)
for r in (5,6,7):
    op=U.buffer(-r).buffer(r*1.15).intersection(U)
    parts=[g for g in getattr(op,'geoms',[op]) if g.area>150]
    O=unary_union(parts)
    T=[g for g in getattr(U.difference(O.buffer(.3)),'geoms',[]) if g.area>120]
    im=Image.new('RGB',(2304,2048),'white');dr=ImageDraw.Draw(im)
    def P(g,c):
        q=lambda R:[((x-448)*2,(y-576)*2) for x,y in R.coords]
        dr.polygon(q(g.exterior),fill=c)
        for h in g.interiors: dr.polygon(q(h),fill='white')
    for g in parts:P(g,(120,190,110))
    for i,g in enumerate(T):
        P(g,(230,140,40));c=g.representative_point();dr.text(((c.x-448)*2,(c.y-576)*2),str(i),fill='black')
    im.save(f'scratch/split{r}.png')
    print(r,len(parts),len(T))
for p,g in F: print(p['piece'],p['level'],p['h'],[round(v) for v in g.bounds],round(g.area))
