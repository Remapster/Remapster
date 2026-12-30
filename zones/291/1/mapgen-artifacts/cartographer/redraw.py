# bamboo-walls: new wall lines from the remark, joined to rivers/bridges/ruin/rock; floor = the faces they close. From scratch/before.svg
import sys,re
sys.path.insert(0,'scratch')
from lines import L
from shapely.geometry import *
from shapely.ops import unary_union,polygonize
s=open('scratch/before.svg').read()
GONE='ledge-t986ab ledge-t22664 ledge-tf42b8 ledge-ta3891 ledge-t051b2 ledge-t972f4 ledge-t62b08 ledge-t1e2a1 ledge-t2c2c2 ledge-tc5340 ledge-t8ab9a ledge-t3cdd0 ledge-te820c ledge-t63ed2 ledge-t82b98 ledge-td3881 ledge-tcf340'.split()
for i in GONE: s,n=re.subn(rf'<polyline id="{i}"[^>]*/>\n','',s); assert n==1,i
s=s.replace('points="1394,1107 1397,1093 1403,1085 1409,1081 1424,1082"','points="1394,1107 1397,1093 1403,1085 1409,1081 1414,1081 1424,1082"')
s=s.replace('points="1380,1055 1387,1055"','points="1377,1055 1387,1055"').replace('points="1397,1055 1404,1055"','points="1397,1055 1410,1055"')
i5=L['5'].index((755,833))
L['5'].remove((845,944))
i5-=1
l5=L['5'][1:i5-1]+[(769,827),(757,835),(751,826),(766,815)]+L['5'][i5+2:-1]
N={
'north':[(821,673)]+L['1'][1:-1]+[(1258,660)],
'east':L['2'],
'middle':[(1258,737)]+L['3'][1:-3]+[(915,840)],
'ruin-west':[(915,861),(927,859)],
'southeast':[(977,893)]+L['4'][1:-1]+[(854,1083)],
'clearings':[(854,1031)]+l5+[(769,690)],
'strip':[(731,679),(728,673),(727,663)]+L['6'][:-1]+[(810,670)],
'j6':[(1286,743),(1290,735),(1302,735),(1309,745)],
'thicket-j6':[(1309,745),(1325,748),(1325,852),(1321,853),(1311,825),(1311,800),(1317,795),(1302,787),(1302,760),(1309,755),(1309,745)],
'shrine-west':[(1342,967)]+L['8'][1:]+[(1370,1062),(1370,1070),(1372,1077)],
'west-outer':[(839,1063)]+L['9o'][1:-1]+[(683,1219)],
'west-inner':[(693,1219)]+L['9i'][1:-1]+[(810,1130)],
'thicket-f8':[(839,1073),(820,1073),(842,1087)],
'south-west':[(683,1238)]+L['10w'][2:-1]+[(779,1538)],
'south-east':[(736,1234)]+L['10e'][1:-1]+[(789,1538)],
'thicket-e11':L['10t'],
}
def ext(p,d=1.5):
    if p[0]==p[-1]: return p
    def e(a,b):
        import math; l=math.dist(a,b); return (a[0]+(a[0]-b[0])/l*d,a[1]+(a[1]-b[1])/l*d)
    return [e(p[0],p[1])]+p+[e(p[-1],p[-2])]
old=[LineString([tuple(map(float,q.split(','))) for q in m.split()]) for m in re.findall(r'<polyline[^>]*points="([^"]*)"',s)]
faces=list(polygonize(unary_union(old+[LineString(ext(p)) for p in N.values()]+[LineString([(1388,1107),(1396,1107)])])))
SEED=[(1100,690),(860,700),(890,880),(930,880),(790,790),(780,696),(1300,900),(1278,725),(1330,780),(1390,1000),(1392,1090),(1392,1058),(825,1068),(720,1060),(816,1090),(688,1300),(720,1242),(750,1455),(784,1541),(760,672),(1055,640),(1306,810),(860,1068),(688,1221),(688,1236),(841,1068),(1276,700),(1255,716),(970,890)]
pick=[f for f in faces if any(f.contains(Point(q)) for q in SEED)]
print('missing',[q for q in SEED if not any(f.contains(Point(q)) for f in faces)])
for f in sorted(faces,key=lambda f:-f.area):
    print(round(f.area),[round(v) for v in f.representative_point().coords[0]],'FLOOR' if f in pick else '-')
fl=unary_union(pick)
def ring(r):
    o=[]
    for x,y in r.coords[:-1]:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return 'M'+' L'.join(f'{x} {y}' for x,y in o)+' Z'
gs=[g for g in getattr(fl,'geoms',[fl]) if g.area>4]
print('parts',[(round(g.area),[round(v) for v in g.bounds],len(g.interiors)) for g in gs])
d0=re.search(r'id="floor-100"[^>]* d="([^"]*)"',s)[1]
sub=[m for m in re.findall(r'M[^Z]*Z',d0)]
def bb(m):
    n=[float(v) for v in re.findall(r'[\d.]+',m)]; return min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2])
print('old parts',[bb(m) for m in sub])
south=[m for m in sub if bb(m)[1]>1545]; assert len(south)==1
d=' '.join([ring(r) for g in gs for r in [g.exterior,*g.interiors] if Polygon(r).area>4]+south)
s=s.replace(d0,d)
new=''.join(f'<polyline id="wall-{k}" class="rm-s-wall" data-layer="walls" points="{" ".join(f"{x},{y}" for x,y in v)}"/>\n' for k,v in zip(range(67,99),N.values()))
a=s.index('<g id="bamboo-forest"'); b=s.index('</g>',a); s=s[:b]+new+s[b:]
open('out/drawing.svg','w').write(s)
for k,n in zip(range(67,99),N): print(k,n)
