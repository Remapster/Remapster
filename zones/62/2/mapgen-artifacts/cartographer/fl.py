import json,numpy as np
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
from PIL import Image,ImageDraw
w=json.load(open('walkable.geojson'))
P={f['properties']['piece']:(f['properties'],shape(f['geometry']).buffer(0)) for f in w['features']}
nf=json.load(open('heightmap.main.json'))['notfloor']
print(len(nf),nf[0].keys())
def poly(n): 
    r=n['px']; return Polygon(r[0],r[1:]).buffer(0)
for n in nf: print(n.get('h'),n.get('why','')[:20],[round(x) for x in poly(n).bounds],round(poly(n).area)) if poly(n).area>300 else 0
import math
S=3;x0,y0,x1,y1=460,690,1550,1490
im=Image.new('RGB',((x1-x0)*S,(y1-y0)*S),'white');d=ImageDraw.Draw(im)
lava=unary_union([poly(n) for n in nf if n['h'][1]<=12.5 and poly(n).area>900])
def dr(g,c):
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon':continue
        d.polygon([((a-x0)*S,(b-y0)*S) for a,b in q.exterior.coords],outline='black',fill=c)
        for i in q.interiors:d.polygon([((a-x0)*S,(b-y0)*S) for a,b in i.coords],outline='black',fill='white')
dr(P[5][1].difference(lava),(150,200,150))
for k,(p,g) in sorted(P.items(),key=lambda t:t[1][0]['level']):
    if k==5: continue
    dr(g,{0:(100,160,250),1:(250,200,90),2:(250,110,110)}[p['level']])
    if g.area>25:
        c=g.representative_point(); d.text(((c.x-x0)*S,(c.y-y0)*S),str(k),fill='blue')
im.save('views/fl.png');print(im.size)
