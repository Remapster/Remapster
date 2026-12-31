import json,re
from shapely.geometry import shape,Polygon,Point
from shapely.ops import unary_union
def load(f): return [(x['properties'],shape(x['geometry']).buffer(0)) for x in json.load(open(f))['features'] if 'Polygon' in x['geometry']['type']]
W=load('walkable.geojson');R=load('reachable.geojson')
print(W[0][0],R[0][0])
for n,p in dict(terrace=(992,680),terrW=(970,675),rampW=(945,670),rampW2=(925,695),landW=(921,735),footW=(929,706),mid=(992,735),ground=(950,720),south=(992,800),lower=(992,840),shaft=(992,866),trap=(980,866),hall=(992,950),north=(992,620),chanW=(979,790),sideW=(960,770),blockW=(980,665),blockC=(992,665)).items():
    for nm,S in(('W',W),('R',R)):
        print(n,nm,[{k:v for k,v in q.items() if k in('level','reach','doubtful','h','kind','unreached','status')} for q,g in S if g.contains(Point(p))])
wl=unary_union([g for q,g in W if q.get('level')==0])
# free ground beyond the drawn house feet
d=open('out/drawing.svg').read()
f3=re.search(r'id="floor-3".*? d="(.*?)"',d).group(1)
pts=[tuple(map(float,p.split(','))) for p in re.findall(r'L(\d+,\d+)',f3.split('Z')[0])]
print(pts)
for y in range(752,816,4):
    ln=[x for x in range(905,980) if wl.contains(Point(x,y))]
    print(y,ln[0] if ln else None,[x for x in ln if x-1 not in ln][:6])
