import re
from shapely.geometry import Polygon,LineString,Point
P=lambda s:[tuple(map(int,a.split(','))) for a in s.split()]
s=open('drawing.svg').read()
get=lambda i:re.search(rf'<path id="{i}"[^>]* d="([^"]*)"',s)[1]
pts=lambda d:[tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',d)]
D=lambda r,z='':'M'+' L'.join(f'{x},{y}' for x,y in r)+z
B={k:P(v) for k,v in {
'H-5':'980,627 990,627 1000,622 1004,617 1004,604 997,598 987,595',
'H-6':'1035,724 1037,734 1041,747 1056,747 1062,742 1068,731',
'I-8':'1194,1011 1182,1010 1171,1005 1170,992 1175,986 1187,982',
'G-8':'853,1034 865,1036 875,1041 875,1056 870,1060 859,1064',
'H-9':'1013,1194 1011,1184 1005,1170 990,1170 985,1175 979,1188',
'J-11':'1286,1362 1290,1372 1296,1387 1311,1387 1317,1382 1325,1371',
'I-11':'1146,1362 1141,1373 1134,1387 1119,1387 1113,1382 1106,1371',
'H-11':'993,1435 1002,1439 1006,1445 1002,1451 988,1458',
'G-12':'903,1491 906,1502 912,1515 928,1515 934,1510 941,1499',
'F-12':'809,1547 799,1549 787,1553 787,1570 792,1575 804,1579'}.items()}
ROCK=[P(r) for r in '''818,812 828,812 834,824 833,830 824,840 817,836 814,824
588,1207 598,1214 601,1223 597,1236 591,1237 582,1226 580,1216 582,1210
619,1187 623,1191 623,1200 618,1210 611,1210 606,1203 606,1195 610,1190
1117,1185 1124,1189 1125,1197 1123,1204 1117,1207 1107,1208 1104,1203 1108,1191
1084,1201 1091,1201 1097,1209 1100,1216 1099,1230 1090,1235 1080,1228 1076,1220 1077,1212
1025,1414 1029,1418 1030,1427 1024,1438 1017,1438 1012,1427 1015,1419
850,816 855,817 857,822 854,826 849,826 846,821
811,846 815,847 818,851 815,856 811,855 808,851
621,1171 626,1171 627,1176 623,1181 619,1179 618,1174
1180,1174 1185,1175 1187,1179 1183,1183 1178,1182 1176,1178
1074,1188 1079,1189 1080,1193 1076,1198 1072,1197 1070,1193'''.split('\n')]
def seg(r,p):
    n=len(r); return min(range(n),key=lambda i:LineString([r[i],r[(i+1)%n]]).distance(Point(p)))
def bump(ring,b):
    n=len(ring); i,j=seg(ring,b[0]),seg(ring,b[-1])
    d=lambda i,p:LineString([ring[i],ring[(i+1)%n]]).distance(Point(p))
    assert d(i,b[0])<3 and d(j,b[-1])<3,(b,d(i,b[0]),d(j,b[-1]))
    LR=LineString(ring+ring[:1]); 
    if (LR.project(Point(b[-1]))-LR.project(Point(b[0])))%LR.length>LR.length/2: b=b[::-1]; i,j=j,i
    # drop vertices i+1..j
    gone=[ring[k%n] for k in range(i+1,j+1 if j>=i else j+1+n)] if i!=j else []
    keep=[ring[k%n] for k in range((j+1),i+1+(n if i<j or i==j else 0))] if i!=j else ring[i+1:]+ring[:i+1]
    r=b+keep; r=[q for k,q in enumerate(r) if q!=r[k-1]]
    return r,gone
rings=[pts(x) for x in get('floor-1').split('Z') if x.strip()]
for k,b in B.items():
    n=min(range(len(rings)),key=lambda n:LineString(rings[n]+rings[n][:1]).distance(Point(b[0]))+LineString(rings[n]+rings[n][:1]).distance(Point(b[-1])))
    rings[n],gone=bump(rings[n],b); print(k,'ring',n,'replaces',gone)
area=lambda r:sum(x*v-u*y for (x,y),(u,v) in zip(r,r[1:]+r[:1]))/2
sg=area(rings[1])
for r in ROCK: rings.append(r if area(r)*sg>0 else r[::-1])
W={i:pts(get(i)) for i in re.findall(r'<path id="(wall-\w+)"',s)}
def sub(i,a,new,b):   # replace in wall i everything between vertices a and b (kept; None = the end)
    w=W[i]; x=w.index(a) if a else -1; y=w.index(b) if b else len(w); assert x<y,(i,x,y)
    W[i]=w[:x+1]+new+w[y:]
r=lambda k:B[k][::-1]
sub('wall-t9e843',(987,573),r('H-5'),(979,631))
sub('wall-t22ee6',(1070,731),r('H-6')[:-1],(1035,724))
sub('wall-t83c24',(1195,1012),B['I-8'],(1189,976))
sub('wall-t44f28',(859,1070),r('G-8'),(853,1032))
sub('wall-te38a1',(1015,1194),B['H-9'],(978,1189))
sub('wall-t5e9ca',None,B['J-11'][:1],(1277,1361))
sub('wall-td4658',(1330,1371),r('J-11'),None)
sub('wall-t51adc',(1099,1371),r('I-11'),None)
sub('wall-tc9bd4',None,B['I-11'][:1],(1154,1362))
sub('wall-t51adc',None,r('H-11'),(992,1432))
sub('wall-td6113',(988,1468),B['H-11'][-1:],None)
sub('wall-td6113',(903,1491),B['G-12'][1:],(942,1499))
sub('wall-t6b13b',(805,1586),r('F-12'),None)
sub('wall-t86c85',None,B['F-12'][:1],(812,1540))
def put(i,d):
    global s
    s,n=re.subn(rf'(<path id="{i}"[^>]* d=")[^"]*"',lambda m:m[1]+d+'"',s); assert n==1
old=open('drawing.svg').read()
put('floor-1',' '.join(D(x,' Z') for x in rings))
for i,w in W.items(): 
    if D(w)!=re.search(rf'id="{i}"[^>]* d="([^"]*)"',old)[1].replace(' Z',''): put(i,D(w,' Z' if i in('wall-t22ee6','wall-t7b468') else ''))
new='\n'.join(f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d="{D(x," Z")}"/>' for n,x in enumerate(ROCK,1))
k=s.index('</g>',s.index('id="sand-chambers"')); s=s[:k]+new+'\n'+s[k:]
R=[Polygon(x) for x in rings]; assert all(x.is_valid for x in R)
F=R[0]
for h in R[1:]: assert R[0].contains(h),h.bounds; assert abs(F.intersection(h).area-h.area)<1e-6; F=F.difference(h)
print('floor parts',1 if F.geom_type=='Polygon' else len(F.geoms),'bnd',max(LineString(w+(w[:1] if i in('wall-t22ee6','wall-t7b468') else [])).difference(F.boundary.buffer(.1)).length for i,w in W.items()))
for h in ROCK: print(Polygon(h).bounds,'nearest wall px',round(min(Polygon(h).distance(q.exterior) for q in R if q.exterior.coords[0] not in h),1))
open('out/drawing.svg','w').write(s)
