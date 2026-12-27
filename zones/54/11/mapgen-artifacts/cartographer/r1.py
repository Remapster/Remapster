import re,sys,shapely
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union,linemerge
f='out/drawing.svg'; s=open(f).read()
G=lambda g:list(getattr(g,'geoms',[g])) if not g.is_empty else []
def rings(d): return [[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',p)] for p in d.split('M')[1:]]
def get(i): return re.search(rf'<path id="{re.escape(i)}"[^>]* d="([^"]+)"/>',s)
def pth(rs,closed): return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in r)+(' Z' if closed else '') for r in rs)
def setd(i,d):
  global s; m=get(i); s=s[:m.start(1)]+d+s[m.end(1):]
def after(i,new):
  global s; m=get(i); s=s[:m.end()]+'\n'+new+s[m.end():]
COL={'wall-61':('wall-27',[(684,878),(689,876),(694,879),(697,885),(695,890),(688,892),(683,889),(681,883)]),
 'wall-t36e8f':('wall-tb98fa',[(915,795),(921,794),(924,797),(920,801),(917,801)]),
 'wall-62':('wall-tb98fa',[(927,789),(931,787),(935,790),(933,794),(928,793)]),
 'wall-63':('wall-t11871',[(717,1383),(721,1381),(724,1385),(722,1389),(717,1388)]),
 'wall-64':('wall-ta5fce',[(845,1447),(849,1445),(852,1449),(850,1454),(845,1452)])}
allc=unary_union([Polygon(p) for _,p in COL.values()])
for m in list(re.finditer(r'<path id="(floor-\d+)"[^>]*data-layer="floor-L0"[^>]* d="([^"]+)"',s)):
  rs=rings(m[2]); P=Polygon(rs[0],rs[1:])
  if not P.intersects(allc): continue
  hit=[Polygon(p) for _,p in COL.values() if Polygon(p).intersects(P)]
  Q=P.difference(unary_union(hit)); parts=sorted(G(Q),key=lambda g:-g.area); print(m[1],[round(g.area) for g in parts])
  Q=parts[0]; setd(m[1],pth([list(r.coords)[:-1] for r in [Q.exterior,*Q.interiors]],True))
for i,(a,p) in COL.items(): after(a,f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{pth([p],True)}"/>')
# the pool's shore stops at the new column
r=rings(get('wall-t46bce')[1])[0]
cut=LineString(r).difference(Polygon(COL['wall-61'][1]).buffer(.6)); ps=[g for g in G(linemerge(cut) if cut.geom_type!='LineString' else cut) if g.length>3]
setd('wall-t46bce',pth([list(ps[0].coords)],False))
for k,g in enumerate(ps[1:],1): after('wall-t46bce',f'<path id="wall-t46bce.{k}" class="rm-s-wall" data-layer="walls" d="{pth([list(g.coords)],False)}"/>')
# crumb at the plank
d=get('floor-5')[1]; assert 'L1180,884 L1175,885 L1178,889' in d or 'L1178,889 L1175,885 L1180,884' in d
setd('floor-5',d.replace(' L1180,884 L1175,885 L',' L').replace('L1175,885 L1180,884 ',''))
setd('floor-28','M762,729 L728,729 L728,743 L762,743 Z')
# the ways to 54/10 fade out inland, so that the shore meets their solid part
setd('floor-26','M1275,1140 L1292,1151 L1304,1158 L1341,1176 L1348,1166 L1320,1155 L1296,1139 L1271,1125 L1266,1121 L1266,1124 L1272,1129 L1274,1136 L1273,1139 Z')
setd('floor-27','M1331,1216 L1330,1200 L1327,1186 L1306,1186 L1305,1200 L1302,1216 L1303,1216 L1329,1216 Z')
setd('wall-60','M1304,1158 L1293,1163 L1291,1176 L1289,1186 L1294,1200 L1302,1217')
open(f,'w').write(s)
