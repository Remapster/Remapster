import json
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
F=json.load(open('walkable.geojson'))['features']
U=unary_union([shape(f['geometry']).buffer(0.01) for f in F])
L0=shape(F[0]['geometry']).buffer(0)
for n,b in dict(rab=(780,480,1000,745),wolf=(780,1300,1000,1560),spid=(1176,650,1440,872),tig=(1176,1175,1440,1400),west=(530,915,745,1130),cen=(785,785,1262,1262)).items():
    g=U.intersection(box(*b)).buffer(2).buffer(-4).buffer(2)
    g=max(getattr(g,'geoms',[g]),key=lambda a:a.area)
    print(n,[tuple(map(round,p)) for p in Polygon(g.exterior).simplify(1.6).exterior.coords])
def show(n,b,g=L0,t=1.2):
    h=g.intersection(box(*b)).buffer(.6).buffer(-1.6).buffer(1)
    for q in getattr(h,'geoms',[h]):
        if q.area>60: print('T',n,round(q.area),[tuple(map(round,p)) for p in q.exterior.simplify(t).coords])
show('west-rab',(690,735,850,928)); show('west-wolf',(690,1120,850,1310))
show('rab-spid',(994,680,1184,730)); show('wolf-tig',(994,1320,1184,1370))
show('chamberN',(1225,870,1412,1000)); show('chamberS',(1225,1050,1412,1185))
show('westdungeon',(380,1050,545,1105)); show('rabW',(764,566,830,600)); show('wolfW',(764,1450,830,1485))
show('spidN',(1200,636,1245,700)); show('tigS',(1200,1350,1245,1412))
show('rabcen',(935,715,985,825)); show('wolfcen',(935,1225,985,1330)); show('spidcen',(1095,815,1205,850)); show('tigcen',(1095,1200,1205,1235)); show('wcen',(710,1005,825,1043))
for f in F[1:]:
    p=f['properties']; g=shape(f['geometry'])
    if g.area/10.24>60: print('L1',p['piece'],p['h'],[tuple(map(round,q)) for q in g.exterior.simplify(1.3).coords])
