import json,re
R='./'
p=R+'out/drawing.svg';s=open(p).read()
new='M1125 1167 L1130 1172 L1143 1159 L1170 1186 L1157 1199 L1172 1214 L1221'
old='M1125 1167 L1172 1214 L1221'
assert s.count(old)==2
s=s.replace(old,new);open(p,'w').write(s)
b=R+'scratch/build.py';t=open(b).read()
t=t.replace("area('inventors-lane',[(1125,1167),","area('inventors-lane',[(1125,1167),(1130,1172),(1143,1159),(1170,1186),(1157,1199),");open(b,'w').write(t)
json.dump([dict(id='F007',reply='fixed',text='You are right, this front was left out by mistake. wall-48 now goes round it: 1130,1172 - 1143,1159 - 1170,1186 - 1157,1199, open to the lane between the two corners, and floor-23 fills it. For the decorator: front.lane has to go, and the step lines belong along the line 1130,1172 to 1157,1199.',changed=['wall-48','floor-23'])],open(R+'out/replies.json','w'),indent=1)
from shapely.geometry import Polygon,shape
from shapely.ops import unary_union
F=unary_union([Polygon([tuple(map(int,q)) for q in re.findall(r'(\d+) (\d+)',d)]).buffer(0) for d in re.findall(r'<path id="floor-[^>]* d="([^"]+)"',s)])
g=json.load(open(R+'walkable.geojson'))
print({k:v for k,v in g['features'][0]['properties'].items()})
W=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
d=W.difference(F.buffer(3)).buffer(-2).buffer(2)
for q in sorted(getattr(d,'geoms',[d]),key=lambda q:-q.area)[:45]:
    if q.area>130: print(round(q.area/10.24,1),'yalm2',[round(v) for v in q.bounds])
