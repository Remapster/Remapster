import math,re
P=lambda pts:' '.join(f'{x},{y}' for x,y in pts)
def D(p):
  o=f'M{p[0][0]} {p[0][1]}'
  for q in p[1:]: o+=f' L{q[0]} {q[1]}' if len(q)==2 else f' A{q[0]} {q[0]} 0 {q[1]} {q[2]} {q[3]} {q[4]}'
  return o
E=lambda q:q[-2:]
# rotunda: circle round (752,960), r 79, from (830,972) counter-clockwise to (765,1038)
a0=math.degrees(math.atan2(12,78)); a1=math.degrees(math.atan2(78,13))-360
n=24
arc=[(round(752+79*math.cos(math.radians(a0+(a1-a0)*i/n))),round(960+79*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
arc[0]=(830,972);arc[-1]=(765,1038)
arc=arc[::-1]                       # clockwise, like the rest
arc=[(765,1038),(79,1,1,830,972)]
br=[(930,903),(937,905),(944,904),(949,910),(958,914)]
nw=[(830,972),(867,1010),(930,1010)]
nb=[(930,1010)]+br+[(958,1010)]
wn=[(958,1010),(1021,1010),(1058,973)]
h1=[(1058,973),(1058,881),(1121,881)]
st=[(1121,881),(1121,827),(1130,824),(1144,823),(1151,826),(1151,881)]
h2=[(1151,881),(1214,881),(1214,973)]
en=[(1214,973),(1251,1010),(1314,1010)]
eb=[(1314,1010)]+[(x+384,y) for x,y in br]+[(1342,1107)]
e1=[(1342,1107),(1332,1119),(1328,1127),(1320,1137),(1315,1152),(1306,1155),(1302,1161),(1290,1166)]
es=[(1290,1166),(1251,1166),(1214,1203),(1214,1266)]
sb=[(1214,1266),(1282,1266),(1283,1271),(1288,1278),(1293,1280),(1296,1287),(1296,1294),(1214,1294)]
ss=[(1214,1294),(1116,1294)]
e2=[(1116,1294),(1110,1290),(1104,1280),(1104,1267),(1098,1254),(1090,1249),(1079,1250),(1059,1242)]
sw=[(1059,1242),(1059,1222),(84,0,1,1143,1138),(1148,1138)]
ring=[(1148,1138),(1185,1101),(1185,1075),(1148,1038),(1123,1038),(1086,1075)]
curve=[(1085,1088),(1083,1103),(1079,1117),(1072,1131),(1062,1142),(1051,1152),(1037,1159),(1013,1165)]
c1=[(1086,1075),(1086,1082),(84,0,1,1002,1166),(958,1166)]
bs=[(958,1166),(958,1273),(950,1270),(944,1271),(937,1266),(930,1262),(930,1166)]
c2=[(930,1166),(886,1166),(84,0,1,802,1082),(802,1075),(765,1038)]
order=[arc,nw,nb,wn,h1,st,h2,en,eb,e1,es,sb,ss,e2,sw,ring,c1,bs,c2]
rim=[order[0][0]]
for a,b in zip(order,order[1:]+order[:1]): assert E(a[-1])==b[0],(a[-1],b[0])
for s in order: rim+=s[1:]
W=lambda i,p,c='wall_built':(f'<polyline id="{i}" class="rm-s-{c}" data-layer="walls" points="{P(p)}"/>' if all(len(q)==2 for q in p) else f'<path id="{i}" class="rm-s-{c}" data-layer="walls" d="{D(p)}"/>')
pl=[(875,1083),(1003,1083)]
sq=lambda x,y:f'M{x} {y}H{x+10}V{y+10}H{x}Z'
patch=[('floor-earth-e',e1+[(1284,1154),(1278,1145),(1271,1133),(1274,1121),(1275,1106),(1279,1097),(1292,1094),(1307,1098),(1316,1101),(1328,1097),(1336,1100)]),
('floor-earth-ne',[(1238,1056),(1251,1062),(1257,1076),(1255,1096),(1245,1113),(1232,1111),(1220,1101),(1217,1086),(1223,1070)]),
('floor-earth-s',[(1148,1184),(1160,1193),(1161,1206),(1155,1218),(1144,1216),(1131,1204),(1136,1190)]),
('floor-earth-sw',e2+[(1074,1232),(1090,1228),(1103,1230),(1111,1234),(1117,1229),(1122,1230),(1120,1244),(1125,1266),(1126,1282)])]
import sys
G=[]
def g(i,n,*e):G.append(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>')
g('platform','Platform',f'<path id="floor-platform" class="rm-f-floor_built" fill-rule="evenodd" data-layer="floor-L0" d="{D(rim)} Z {sq(*pl[0])} {sq(*pl[1])}"/>',
 *[f'<polygon id="{i}" class="rm-f-floor_field" data-layer="floor-L0" points="{P(p)}"/>' for i,p in patch])
import json,subprocess
ids=re.findall(r'<(?:poly\w+|path|line)[^>]*>',open('walls.svg').read())
def tid(x,y):
  for t in ids:
    q=re.search(r'(?:points|d)="([^"]*)"',t)
    v=[float(k) for k in re.findall(r'-?[\d.]+',q[1])]
    if v and abs(min(v[::2])-x)<2 and abs(max(v[::2])-x-10)<2 and abs(min(v[1::2])-y)<2 and abs(max(v[1::2])-y-10)<2: return re.search(r'id="([^"]*)"',t)[1]
  return f'wall-pillar-{x}'
g('round-end','Round west end',W('wall-round',arc))
g('west-hall','West hall',W('wall-west-n1',nw),W('wall-west-n2',wn),W('wall-west-se',c1),W('wall-west-sw',c2),*[f'<path id="{tid(*p)}" class="rm-s-wall_built" data-layer="walls" d="{sq(*p)}"/>' for p in pl])
g('north-hall','North hall',W('wall-north-w',h1),W('wall-north-e',h2),W('wall-ramp-w',[(1121,881),(1121,908)]),W('wall-ramp-e',[(1151,881),(1151,908)]))
g('east-hall','East hall',W('wall-east-n',en),W('wall-east-edge',e1,'wall'),W('wall-east-s',es),W('wall-round-opening',ring))
g('south-hall','South hall',W('wall-south-w',sw),W('wall-south-edge',e2,'wall'),W('wall-south-s',ss))
g('broken-bridges','Broken bridges',W('wall-bridge-nw',nb),W('wall-bridge-n',st),W('wall-bridge-ne',eb),W('wall-bridge-sw',bs),W('wall-bridge-se',sb))
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(G)+'\n</svg>'))
s=open('out/drawing.svg').read()
tr={'wall-west-n2':'wall-t9952a','wall-north-e':'wall-t925f4','wall-east-s':'wall-tb8073','wall-east-n':'wall-teafe4'}
for t in ids:pass
import subprocess
out=subprocess.run([sys.executable,'svgq.py','traced','list'],capture_output=True,text=True).stdout
for x in (875,1003):
  for l in out.splitlines():
    m=re.match(r'(wall-t\w+).*bounds (\d+) (\d+) (\d+) (\d+)',l)
    if m:
      b=list(map(int,m.groups()[1:]))
      if abs(b[0]-x)<3 and abs(b[1]-1083)<3 and abs(b[2]-x-10)<3 and abs(b[3]-1093)<3: tr[f'wall-pillar-{x}']=m[1]
nf=nw_=0
def r(m):
  global nf,nw_
  k=m[1]
  if k.startswith('floor-'): nf+=1; return f' id="floor-{nf}"'
  if k in tr: return f' id="{tr[k]}"'
  if re.match(r'wall-t[0-9a-f]{5}$',k): return m[0]
  nw_+=1; return f' id="wall-{nw_}"'
s=re.sub(r'(?<=path|line)XX','',s)
s=re.sub(r' id="((?:floor|wall)-[^"]+)"',r,s)
open('out/drawing.svg','w').write(s)
