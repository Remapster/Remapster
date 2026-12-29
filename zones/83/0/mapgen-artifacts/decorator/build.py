import json,re,math
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
sea=open('scratch/sea.txt').read(); C=json.load(open('scratch/coast.json'))
G={}
def add(a,x):G.setdefault(a,[]).append(x)
def ln(p,z=False):return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
add('coast',f'<path id="water-inlet" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{sea}"/>')
for k,i in (('nw','coast-northwest'),('ne','coast-northeast'),('se','coast-southeast')):
  add('coast',f'<path id="{i}" data-layer="decorations" class="rm-s-decoration" data-unreached="1" d="{C[k]}"/>')
for k in sorted(C):
  if k.startswith('bank'): add('river-camp' if k[-1] in '567' else 'west-bank',f'<path id="{k}" data-layer="decorations" class="rm-s-decoration" d="{C[k]}"/>')
# springs and lake: the fill runs to the wall, the edge only where floor meets water
lud=[(658,590),(669,592),(685,591),(695,594),(708,593),(719,602),(719,612),(712,622),(691,626),(687,629),(686,634),(690,654)]
add('ludiwa-spring',f'<path id="water-ludiwa" data-layer="water" class="rm-f-pond" d="{ln(lud+[(684,658),(667,657),(654,646),(652,627),(656,614),(654,596)],True)}"/>')
add('ludiwa-spring',f'<path id="edge-ludiwa" data-layer="water" class="rm-s-water_edge" d="{ln(lud)}"/>')
lakew=[(849,1358),(849,1342),(845,1327),(841,1325),(832,1327),(827,1326),(818,1319),(818,1309),(826,1298),(837,1297),(850,1292),(851,1286),(847,1268),(851,1257),(850,1245),(856,1235),(859,1234),(874,1231),(890,1235),(908,1231),(919,1235),(931,1234),(941,1240),(943,1243),(945,1260),(940,1276)]
lakee=[(943,1283),(945,1290),(941,1303),(943,1315),(935,1326),(923,1327),(910,1332),(909,1338),(912,1352),(911,1358)]
isl=[(920,1276),(917,1264),(910,1259),(908,1255),(903,1254),(879,1260),(877,1264),(872,1267),(870,1271),(875,1296),(887,1306),(891,1306),(913,1300),(915,1296),(921,1292),(923,1283)]
bot=[(908,1359),(896,1358),(884,1361),(873,1357),(852,1359)]
add('lake-jaroia',f'<path id="water-jaroia" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{ln(lakew+lakee+bot,True)} {ln(isl,True)}"/>')
add('lake-jaroia',f'<path id="edge-jaroia" data-layer="water" class="rm-s-water_edge" d="{ln(lakew)} {ln(lakee)} {ln(isl)}"/>')
mem=[(846,1562),(849,1578),(845,1591),(847,1603),(838,1614),(829,1615),(819,1607),(817,1595),(812,1582),(806,1581),(797,1583),(786,1574),(786,1564),(793,1555),(810,1551),(823,1555),(835,1554)]
add('memjar-spring',f'<path id="water-memjar" data-layer="water" class="rm-f-pond" d="{ln(mem,True)}"/>')
add('memjar-spring',f'<path id="edge-memjar" data-layer="water" class="rm-s-water_edge" d="{ln(mem,True)}"/>')
def st(a,id,s,x,y,ax,ay,w,h,layer,sc=1,mir=False,extra=''):
  f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
  m=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
  add(a,f'<use id="{id}" href="#rm-{s}" data-layer="{layer}" x="{f(x-ax*sc)}" y="{f(y-ay*sc)}" width="{f(w*sc)}" height="{f(h*sc)}"{m}{extra}/>')
for a,i,x,y in (('lake-jaroia','tower-nashrons-fist',893,1286),('east-fort','tower-east-fort',1368,761),('southwest-fort','tower-southwest-fort',554,1425),('coast','lighthouse',1574,670)):
  st(a,i,'tower',x,y,15,32,30,34,'landmarks')
st('ludiwa-spring','tower-ludiwa','tower',835.5,618.5,15,32,30,34,'landmarks',.9)
for a,i,x,y,r in (('ludiwa-spring','drop-ludiwa',817,698,-30),('southwest-fort','drop-southwest-fort',579,1519,-90),('southeast-vale','drop-southeast',1140,1433,45)):
  add(a,f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-28.6:.2f}" y="{y-13.65:.2f}" width="72.8" height="26" transform="rotate({r} {x} {y})"/>')
exec(open('scratch/trees.py').read())
fl=[]
for m in re.finditer(r'<path[^>]*data-layer="(?:floor-L0)"[^>]*d="([^"]*)"',open('drawing.svg').read()):
  r=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in m[1].split('Z') if s.strip()]
  fl.append(Polygon(r[0],r[1:]).buffer(0))
F=unary_union(fl).buffer(.6)
for n,a,x,y,k,mi in T: st(a,f'tree-{n}','tree',x,y,22,50,44,52,'decorations',k,bool(mi))
s=open('scratch/decor0.svg').read()
for a,v in G.items():
  s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',s); assert n==1,a
open('out/decor.svg','w').write(s)
