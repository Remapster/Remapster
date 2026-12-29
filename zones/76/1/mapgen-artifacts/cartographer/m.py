import json,re
from shapely.geometry import shape,Polygon,LineString,Point
W=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features'] if f['properties']['level']==0][0]
print(W.area/2.56,W.bounds)
def seg(a,b):
    r=W.intersection(LineString([a,b])); 
    return [tuple(round(v,1) for v in g.bounds) for g in getattr(r,'geoms',[r])]
for n,x,y,v in [('N',1024,800,0),('w',992.5,832,1),('w2',960,864.5,0),('960,928',960,928,0),('864,960',864,960,1),('928,960',928,960,1),('832,992',832,992,0),('800,1024',800,1024,1),('864,1024',864,1024,1),('832,1056',832,1056,0),('832,1120',832,1120,0),('832,1184',832,1184,0),('832,1248',832,1248,0),('864,1280',864,1280,1),('992,1280',992,1280,1),('1024,1184',1024,1184,0),('1024,1248',1024,1248,0),('1024,992',1024,992,0),('768,992',768,992,0),('768,928',768,928,0),('800,896',800,896,1),('896,1056',896,1056,0),('896,1120',896,1120,0)]:
    for d in (-2,0,2):
        print(n,d, seg((x+d,y-11),(x+d,y+11)) if v else seg((x-11,y+d),(x+11,y+d)))
for p in [(768,1024),(832,1216),(838,1216),(1024,960),(1024,1088),(928,1262)]: print(p,W.contains(Point(p)))
for l in open('walls.svg'):
    if l.strip().endswith('Z"/>'):
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',l)];print(p[0],Polygon(p).area/2.56)
