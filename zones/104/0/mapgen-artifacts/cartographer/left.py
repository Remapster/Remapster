import json,re,shapely,xml.etree.ElementTree as ET
from shapely import LineString,Polygon
from shapely.ops import unary_union
r=ET.parse('out/drawing.svg').getroot();W=[];F=None
for p in r.iter('{http://www.w3.org/2000/svg}path'):
    subs=[[tuple(map(float,t.split(','))) for t in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in p.get('d').split('M') if s.strip()]
    if p.get('data-layer')=='walls': W+=[LineString(s) for s in subs]
    if p.get('id')=='floor-1': F=Polygon(subs[0],subs[1:])
W=unary_union(W)
d=[x for x in json.load(open('scratch/drops.json'))['drops']]
S=[]
for x in d:
    l=LineString([x['from'],x['to']])
    if x['drop']>=1.3 and x['len_yalm']>=5 and F.contains(l.centroid) and W.distance(l.centroid)>5: S.append((x,l))
print(len(S),'drops inside the drawn floor, >5 px from any line')
u=unary_union([l.buffer(4) for _,l in S])
for g in getattr(u,'geoms',[u]):
    m=[x for x,l in S if g.contains(l.centroid)]
    print([round(v) for v in g.bounds],'n',len(m),'len',round(sum(x['len_yalm'] for x in m)),'max drop',max(x['drop'] for x in m))
