import re,json,subprocess
from shapely.geometry import shape,LineString,Polygon,box
t=open('out/drawing.svg').read()
fl=re.search(r'id="floor-1".*? d="([^"]+)"',t)[1]
R=[Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)]) for r in fl.split('Z') if r.strip()]
F=R[0]
for r in R[1:]:F=F.difference(r)
w=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
w=Polygon(w.exterior,[r for r in w.interiors if Polygon(r).area>1500])
for y in (1470,1490,1505,1515,1525,1540,1550):
    c=LineString([(1295,y),(1330,y)]); print(y,'drawn',c.intersection(F).bounds[::2],'walk',c.intersection(w).bounds[::2])
for n,a,b in(('walk not drawn',w,F),('drawn not walk',F,w)):
    d=a.difference(b).buffer(-1.6).buffer(1.6)
    for g in getattr(d,'geoms',[d]):
        if g.area>15: print(n,round(g.area),[round(v) for v in g.bounds])
print('narrow drawn, buffered 3.5 pieces:',[ [round(v) for v in g.bounds] for g in getattr(F.buffer(-3.5),'geoms',[F]) if g.area<3000][:20])
