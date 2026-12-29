import re,xml.etree.ElementTree as ET
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union,polygonize
T=ET.parse('drawing.svg')
L=[]
for e in T.iter():
    if e.tag.endswith('path') and e.get('data-layer')=='walls' :
        n=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',e.get('d'))]
        if len(n)>1:L.append(LineString(n))
# coast the drawing leaves open, after the game map
NW=[(1110,676),(1124,658),(1144,640),(1150,622),(1142,606),(1120,596),(1096,586),(1078,574),(1060,564)]
NE=[(1246,617),(1272,608),(1306,600),(1338,586),(1362,570),(1388,560),(1418,570),(1450,566),(1482,578),(1518,576)]
SE=[(1408,945),(1428,952),(1452,950),(1478,958)]
BK={'bank-1':[(723,763),(711,768),(716,785),(728,793),(741,796),(743,804),(740,815),(743,828)],
'bank-2':[(701,819),(700,807),(716,809),(725,817),(729,828)],
'bank-3':[(743,835),(750,850),(760,857),(786,860),(793,856),(797,846)],
'bank-4':[(729,835),(731,848),(727,856),(718,858)],
'bank-5':[(657,1079),(668,1081),(684,1080),(697,1066),(701,1051),(713,1049),(725,1051),(732,1043)],
'bank-6':[(732,1063),(720,1067),(713,1078),(710,1090),(698,1104)],
'bank-7':[(739,1063),(752,1060),(759,1064),(765,1073)]}
frame=[(1060,564),(1012,508),(1010,430),(1070,330),(1200,190),(1380,60),(1440,0),(2048,0),(2048,1240),(1800,1240),(1640,1100),(1540,1010),(1478,958)]
closes=[LineString(p) for p in BK.values()]+[LineString(NW),LineString(NE),LineString(SE),LineString(frame),
 LineString([(577,766),(577,771)]),LineString([(577,1117),(577,1122)])]
u=unary_union(L+closes)
P=list(polygonize(u))
seeds=[(900,860),(1100,780),(1130,560),(1250,910),(700,1060),(705,785),(760,1040),(600,768),(600,1119),(1560,740),(1700,900),(760,868),(650,770),(650,1120)]
S=[p for p in P if any(p.contains(Point(s)) for s in seeds)]
for s in seeds: print(s,[round(p.area) for p in P if p.contains(Point(s))])
# strips between inner edge and coast are bank, not chosen; bridges: fill the span
br=[box(731,1043,740,1063),box(1035,782,1044,817),box(1163,910,1172,945),box(729,827,743,836)]
sea=unary_union(S+br)
print(sea.geom_type,sea.area,len(getattr(sea,'interiors',[])))
if sea.geom_type=='MultiPolygon':
  for g in sea.geoms: print(g.bounds,g.area)
  sea=max(sea.geoms,key=lambda g:g.area)
def ring(r):
  c=[]
  for x,y in list(r.coords)[:-1]:
    q=(round(x),round(y))
    if not c or c[-1]!=q:c.append(q)
  return 'M'+' L'.join(f'{x},{y}' for x,y in c)+' Z'
d=' '.join([ring(sea.exterior)]+[ring(i) for i in sea.interiors])
print([Polygon(i).bounds for i in sea.interiors])
def line(p):return 'M'+' L'.join(f'{x},{y}' for x,y in p)
open('scratch/sea.txt','w').write(d)
import json;json.dump({'nw':line(NW),'ne':line(NE),'se':line(SE),**{k:line(v) for k,v in BK.items()}},open('scratch/coast.json','w'))
