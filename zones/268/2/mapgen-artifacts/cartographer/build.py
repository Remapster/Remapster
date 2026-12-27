import re
from shapely.geometry import LineString, Polygon
T={}
for m in re.finditer(r'<path id="wall-(t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    T[m[1]]=[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[2])]
R=lambda i:T[i][::-1]
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
def simp(p): return [(int(x),int(y)) for x,y in LineString(p).simplify(1.0).coords]
def sub(i,old,new):
    o,n=P(old),P(new); k=T[i].index(o[0]); assert T[i][k:k+len(o)]==o,(i,old); T[i][k:k+len(o)]=n
sub('t09b0e','855,734 866,722 869,723 883,723 887,722 899,737','852,738 858,729 867,724 885,724 893,729 899,737')
sub('t5cdca','943,789 946,793 948,794 946,798 951,806','943,789 948,796 951,806')
sub('taa6fb','1052,728 1042,738 1044,741 1044,758','1052,728 1044,738 1044,758')
sub('t541a6','934,1157 929,1158 920,1147','936,1157 929,1155 920,1147')
sub('t541a6','818,1171 823,1170 832,1180','818,1171 825,1173 832,1180')
W,E=(979,1213),(1093,1211)
a=T['t541a6']; k=a.index((979,1191)); a=[W]+a[k:]
a=[q for p in a for q in (P('742,1221 730,1216') if p==(738,1222) else [p])]
# each: id, points; the next one starts at the last point of the one before
outer=[('wall-t541a6',a+P('816,1026 822,1018')),
('wall-ta1fd0',R('ta1fd0')[1:]+P('818,836 832,834')),
('wall-t09b0e',T['t09b0e']+P('1002,772 1026,769')),
('wall-taa6fb',R('taa6fb')+P('1109,815')),
('wall-t14b4a',R('t14b4a')+P('1237,1010')),
('wall-t2143b',R('t2143b')+P('1172,1142 1161,1155')),
('wall-t5a587',T['t5a587']+P('1138,1172 1118,1174 1105,1176')),
('wall-t87905',R('t87905')[:-1]+[E])]
inner=[('wall-tb7634',T['tb7634']+P('1081,854 1080,846')),
('wall-t5cdca',R('t5cdca')),
('wall-t71602',R('t71602')+P('917,1064 917,1080 920,1095')),
('wall-tff3b9',R('tff3b9')+P('1026,1022 1027,996 1021,986 1014,982')),
('wall-tacf41',T['tacf41']+P('1033,978 1042,990'))]
shore=P('979,1213 983,1212 987,1211 992,1217 996,1222 1007,1222 1024,1228 1031,1226 1045,1219 1052,1221 1061,1225 1077,1222 1082,1216 1086,1211 1093,1211')
basin=[('wall-tac795',P('979,1213 976,1221 972,1237 972,1247 979,1255 979,1269 982,1276 988,1282 997,1286 1014,1286 1022,1292 1025,1302 1038,1307 1043,1320 1043,1333 1046,1340')),
('wall-t825cc',P('1051,1346 1061,1350 1084,1348 1090,1353 1100,1352 1109,1356 1119,1356 1127,1349 1136,1349 1145,1356 1154,1356 1163,1352 1178,1351')),
('wall-t7ac4f',P('1192,1349 1203,1350 1211,1346 1218,1340 1221,1333 1220,1314 1212,1302')),
('wall-t75014',P('1203,1298 1191,1298 1183,1292 1174,1292 1165,1295 1154,1295 1150,1297')),
('wall-t48459',P('1140,1299 1122,1298 1113,1291 1110,1281 1098,1277 1093,1264 1094,1255 1099,1247 1100,1238 1097,1225 1093,1211'))]
def chain(c,close=False):
    out=[];prev=c[-1][1][-1] if close else None
    for i,p in c:
        p=([prev] if prev and prev!=p[0] else [])+p; p=simp(p); out.append((i,p)); prev=p[-1]
    return out
outer,inner,basin=chain(outer),chain(inner,True),chain(basin)
ring=lambda c:[q for _,p in c for q in p[:-1]]
isl=simp(T['td44d1']+T['td44d1'][:1])
shore=simp(shore)
d=lambda p,z=False:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
o=ring(outer)+shore[::-1][:-1]; n=ring(inner)
poly=Polygon(o,[n,isl]); print('valid',poly.is_valid,'area',poly.area/2.56, 'points',len(o)+len(n)+len(isl))
w=lambda i,p,z=False:f'  <path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p,z)}"/>'
s=open('drawing.svg').read().replace('</svg>','')
s+='<g id="caves" data-name="Caves">\n  <path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="'+' '.join(d(p,True) for p in (o,n,isl[:-1]))+'"/>\n'
s+='\n'.join([w(*x) for x in outer+inner]+[w('wall-td44d1',isl[:-1],True),w('wall-1',shore)])+'\n</g>\n'
s+='<g id="south-basin" data-name="South basin">\n'+'\n'.join(w(*x) for x in basin)+'\n</g>\n</svg>\n'
open('out/drawing.svg','w').write(s)
import json
from shapely.geometry import shape
f=shape(json.load(open('walkable.geojson'))['features'][0]['geometry']).buffer(0)
for g in sorted(getattr(f.difference(poly.buffer(1.5)),'geoms',[]),key=lambda g:-g.area)[:8]: print('walk outside',round(g.area),g.bounds)
for g in sorted(getattr(poly.difference(f.buffer(2)),'geoms',[]),key=lambda g:-g.area)[:10]: print('floor extra',round(g.area),g.bounds)
