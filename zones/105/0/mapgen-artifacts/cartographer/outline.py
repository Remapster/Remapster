import json,numpy as np,pickle
from shapely.geometry import shape,Point,box,Polygon,LineString
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0])
u=u.buffer(1).buffer(-1)              # heal 2 px cracks
r=3.2
o=u.buffer(-r)
seeds=[Point(960,800),Point(1230,1410),Point(1500,1095),Point(1540,1080)]
parts=[p for p in o.geoms if p.area>1500 or any(p.contains(s) for s in seeds)]
m=unary_union([p.buffer(r+.3) for p in parts]).intersection(u.buffer(.4))
m=m.buffer(1.5).buffer(-1.5)
m=m.simplify(1.3)
res=[]
for p in getattr(m,'geoms',[m]):
    if p.area<800: continue
    print('PIECE',round(p.area),[round(v) for v in p.bounds],len(p.exterior.coords))
    hs=[h for h in p.interiors if Polygon(h).area>12]
    for h in hs: print('  hole',round(Polygon(h).area),[round(v) for v in h.bounds],len(h.coords))
    res.append(Polygon(p.exterior,hs))
pickle.dump(res,open('scratch/main.pkl','wb'))
from PIL import Image,ImageDraw
im=Image.open('views/texture.downs-460-520-1580-1480-x2.png').convert('RGB');d=ImageDraw.Draw(im)
for p in res:
    for k,c in enumerate([p.exterior,*p.interiors]):
        d.line([((x-460)*2,(y-520)*2) for x,y in c.coords],fill=(255,40,40) if k==0 else (255,220,0),width=3)
im.save('scratch/outline.png')
