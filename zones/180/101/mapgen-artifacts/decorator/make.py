import math
C=(1013.5,882)
R=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def pol(r,s,deg):
    a=math.radians(deg);d=(math.cos(a),math.sin(a));t=(-d[1],d[0])
    return C[0]+d[0]*r+t[0]*s, C[1]+d[1]*r+t[1]*s
seg=lambda p,q:f"M{R(p[0])},{R(p[1])} L{R(q[0])},{R(q[1])}"
def stair(id,segs): return f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="{" ".join(segs)}"/>'
def poly(id,pts,close=True): return f'<path id="{id}" data-layer="decorations" class="rm-s-detail" d="M'+' L'.join(f'{R(x)},{R(y)}' for x,y in pts)+(' Z' if close else '')+'"/>'
def ell(id,c,r): return f'<circle id="{id}" data-layer="decorations" class="rm-s-detail" cx="{c[0]}" cy="{c[1]}" r="{r}"/>'
G={k:[] for k in('stands','arena','south-way','north-east-way','pillars')}
names={0:'east',120:'south-west',180:'west',240:'north-west',300:'north-east'}
for a,n in names.items():
    G['stands'].append(stair('stairs-'+n,[seg(pol(r,-7,a),pol(r,7,a)) for r in range(201,287,5)]))
pn={-90:'north',-30:'north-east',30:'south-east',90:'south',150:'south-west',210:'north-west'}
for a,n in pn.items():
    for s,side in((-1,'a'),(1,'b')):
        L=[]
        for r in range(202,284,5):
            e=23.5+6*(r-175)/110+2.5
            L.append(seg(pol(r,s*e,a),pol(r,s*42,a)))
        G['stands'].append(stair(f'stairs-pillar-{n}-{side}',L))
# broken south-east stair between its two cracks
crack=[(1100,1060),(1109,1059),(1113,1063),(1115,1072),(1121,1083),(1126,1090),(1133,1102),(1139,1115),(1146,1124),(1149,1134),(1141,1141),(1134,1136),(1128,1124),(1120,1116),(1121,1109),(1113,1103),(1112,1090),(1106,1076)]
right=[(1131,1070),(1136,1080),(1144,1089),(1152,1095),(1157,1101),(1158,1113),(1162,1123),(1172,1128)]
def rs(p):
    x,y=p[0]-C[0],p[1]-C[1];return x*.5+y*.8660254, -x*.8660254+y*.5
def at(pts,r):
    q=[rs(p) for p in pts]
    for (r0,s0),(r1,s1) in zip(q,q[1:]):
        if min(r0,r1)<=r<=max(r0,r1) and r0!=r1: return s0+(s1-s0)*(r-r0)/(r1-r0)
L=[]
for r in range(226,288,5):
    a,b=at(crack[2:10],r),at(right,r)
    if a is None or b is None: print('skip',r,a,b);continue
    L.append(seg(pol(r,a-2,60),pol(r,b+1,60)))
G['stands'].append(stair('stairs-south-east',L))
G['stands'].append(poly('crack-south-east',crack))
for i,p in enumerate([
 [(1137,1058),(1144,1060),(1143,1068),(1134,1073),(1131,1066)],
 [(1124,1152),(1131,1145),(1142,1148),(1135,1156),(1126,1158)],
 [(1170,1122),(1178,1119),(1183,1124),(1175,1131)]],1): G['stands'].append(poly(f'rubble-stand-{i}',p))
for i,p in enumerate([
 [(1087,1013),(1095,1016),(1093,1024),(1083,1031),(1079,1026),(1086,1022)],
 [(1105,1008),(1111,1002),(1117,1006),(1117,1014),(1107,1014)]],1): G['arena'].append(poly(f'rubble-gap-{i}',p))
def hexa(c,r): return [(c[0]+r*math.sin(math.radians(60*k)),c[1]-r*math.cos(math.radians(60*k))) for k in range(6)]
G['arena'].append(poly('floor-hexagon-0',hexa(C,14)))
for k in range(6): G['arena'].append(poly(f'floor-hexagon-{k+1}',hexa(pol(47,0,60*k),22.5)))
for k in range(6): G['arena'].append(poly(f'floor-hexagon-small-{k+1}',hexa(pol(64,0,30+60*k),8.5)))
G['arena']+=[poly('break-south-west',[(935,985),(949,960),(968,942),(965,970),(954,996)],False),
 poly('break-north-east',[(1085,775),(1079,796),(1064,816),(1078,801),(1095,782)],False),
 poly('break-north-west',[(926,788),(940,798),(952,790),(951,780),(949,771)],False),
 poly('break-north',[(978,796),(984,791),(998,786),(1002,797),(985,803)])]
# lower way: x on the upper wall
up=lambda x:(x,805+(x-1123)*(729-805)/(1254-1123))
G['north-east-way'].append(stair('stairs-lower-way',[seg((up(x)[0]+1,up(x)[1]+2),(up(x)[0]+12,up(x)[1]+20)) for x in(1212,1217,1222,1236,1241,1246)]))
G['north-east-way'].append(ell('round-floor-north-east',(1431.5,641),26))
G['south-way'].append(ell('round-floor-south',(1137.5,1567),26))
s=open('decor.svg').read()
for g,v in G.items():
    i=s.index('<g id="%s"'%g); j=s.index('>\n',i)+2
    s=s[:j]+''.join(x+'\n' for x in v)+s[j:]
open('out/decor.svg','w').write(s)
