import json,pickle
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
from shapely import set_precision
d=json.load(open('walkable.geojson'))
G=[shape(f['geometry']).buffer(0) for f in d['features'] if f['properties'].get('level')==0 and f['properties']['h'][1]<=4]
U=unary_union(G)
R=2.2
V=U.buffer(R,join_style='mitre').buffer(-R-1.6,join_style='mitre').buffer(1.6,join_style='mitre')
P=[Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>9*.64*2]) for p in getattr(V,'geoms',[V]) if p.area>60]
P=[p.simplify(1.0) for p in P]
for p in P: print(round(p.area),[round(x) for x in p.bounds],len(p.exterior.coords),[( [round(x) for x in Polygon(h).bounds],round(Polygon(h).area)) for h in p.interiors])
pickle.dump(P,open('scratch/base.pkl','wb'))
from PIL import Image,ImageDraw
def draw(box,z,src,out):
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
    for p in P:
        for r in [p.exterior,*p.interiors]:
            q=[((x-box[0])*z,(y-box[1])*z) for x,y in r.coords]; d.line(q,fill=(0,60,255),width=2)
            for a in q: d.ellipse([a[0]-2,a[1]-2,a[0]+2,a[1]+2],fill=(255,0,255))
    im.save(out)
import sys,glob
draw((820,680),5,'views/texture.forest-820-680-1140-900-x5-filter-dark.png','scratch/b1.png')
for x in (640,910,1180):
    for y in (690,950,1210):
        draw((x,y),5,f'views/texture.forest-{x}-{y}-{x+280}-{y+270}-x5-filter-dark.png',f'scratch/t-{x}-{y}.png')
