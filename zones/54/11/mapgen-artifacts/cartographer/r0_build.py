import re,sys
from shapely.geometry import Polygon,box
P='out/drawing.svg'; s=open(P,encoding='utf-8',newline='').read()
def pts(t): return [(int(a),int(b)) for a,b in re.findall(r'\((\d+),(\d+)\)',t)]
def d(p,z=''): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
def getd(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"/>'%re.escape(i),s)[1]
def setd(i,n):
    global s; o=getd(i); k=s.index('id="%s"'%i); e=s.index('/>',k)
    s=s[:k]+s[k:e].replace(o,n)+s[e:]
def rep(i,a,b):
    o=getd(i); assert o.count(a)==1,(i,a); setd(i,o.replace(a,b))
def after(i,new):
    global s; k=s.index('id="%s"'%i); e=s.index('/>',k)+2; nl=s[e:s.index('<',e)]; s=s[:e]+''.join(nl+n for n in new)+s[e:]
def rm(i):
    global s; n=len(s); s=re.sub(r'<path id="%s"[^>]*/>\r?\n'%i,'',s); assert len(s)<n
# landing-hollow
NEW='L989,1228 L985,1236 L975,1243 L969,1238 L967,1230 L973,1220'
rep('wall-t6fefa','L989,1228 L987,1234 L984,1235 L981,1233 L979,1226 L980,1225 L980,1224 L982,1224 L980,1222',NEW)
rep('floor-5','L989,1228 L987,1234 L984,1235 L981,1233 L979,1226 L980,1225 L980,1224 L982,1224 L980,1222 L976,1223',NEW)
rep('floor-20','M962,1234 L973,1231 L972,1220','M962,1234 L968,1233 L967,1230 L973,1220')
# F012
rep('floor-26','L1266,1121 L1266,1124 L1272,1129 L1274,1136 L1273,1139 Z','L1265,1123 L1272,1129 L1274,1136 L1272,1142 Z')
# north-east-land-unreached: the traced id stays on the lower piece, the upper one gets .1
W='<path id="%s" class="rm-s-wall" data-layer="walls" data-unreached="1" d="%s"/>'
o=getd('wall-tf47cf'); a,b=o.split(' L1285,714 '); setd('wall-tf47cf',a+' L1285,714'); after('wall-tf47cf',[W%('wall-tf47cf.1','M1285,714 '+b)])
o=getd('wall-t13adb'); a,b=o.split(' L1266,711 '); setd('wall-t13adb','M1281,692 L1266,711 '+b); after('wall-t13adb',[W%('wall-t13adb.1',a+' L1281,692')])
for i in('wall-td4929','wall-t9bd5f','wall-tc1dce','wall-t80fca','wall-20'):
    t='<path id="%s" class="rm-s-wall" data-layer="walls" '%i; assert t in s; s=s.replace(t,t+'data-unreached="1" ')
# neighbour-caves
import json
t=[r for r in json.load(open('cartographer.feedback.json'))['remarks'] if r['id'].startswith('neighbour')][0]['text']
L={int(m[1]):pts(m[2]) for m in re.finditer(r'Line (\d): ((?:\(\d+,\d+\) ?)+)',t)}
for k,v in L.items(): print(k,len(v),v[0],v[-1])
A=Polygon(L[1]+L[2]); B=Polygon(L[3]+L[4]+L[5]); print(A.is_valid,B.is_valid,A.area,B.area)
A=A-box(720,950,752,965)-box(720,1076,752,1090)-box(827,1040,840,1070)
B=B-box(1040,1285,1068,1298)-box(1141,1360,1150,1390)
def out(g):
    assert g.geom_type=='Polygon' and not g.interiors,g.geom_type
    r=[]
    for q in g.exterior.coords[:-1]:
        q=(round(q[0]),round(q[1]))
        if not r or r[-1]!=q: r.append(q)
    return r
F='<path id="%s" class="rm-f-floor_field" data-layer="context" d="%s"/>'
i=L[2].index((832,1062)); l2a,l2b=L[2][:i+1],L[2][i+1:]
l1=[(731,959)]+L[1][1:-1]+[(730,1082)]
l2a=[(743,1082)]+l2a[1:-1]+[(833,1062)]; l2b=[(833,1052)]+l2b[1:-1]+[(743,959)]
l3=L[3]; l4=L[4][:-1]+[(1147,1382)]; l5=[(1147,1369)]+L[5][1:]
after('floor-23',[F%('floor-29',d(out(A),1)),W%('wall-65',d(l1)),W%('wall-66',d(l2a)),W%('wall-67',d(l2b))])
after('floor-25',[F%('floor-30',d(out(B),1)),W%('wall-68',d(l3)),W%('wall-69',d(l4)),W%('wall-70',d(l5))])
for n in ['floor-21','floor-22','floor-23','floor-24']+(['floor-25'] if 'drop25' in sys.argv else []): rm(n)
for n in ('floor-29','floor-30','wall-65','wall-70'): assert s.count('id="%s"'%n)==1,n
open(P,'w',encoding='utf-8',newline='').write(s)
