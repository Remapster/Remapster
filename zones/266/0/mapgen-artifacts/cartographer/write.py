import sys;sys.path.insert(0,'scratch')
from exp import *
from shapely.geometry import MultiPolygon
from shapely.strtree import STRtree
W=np.load('scratch/W.npy')[::2,::2]
pol=list(polygonize(unary_union([LineString(c) for c in ls+closure])))
def mask(p):
    m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m);d.polygon(list(p.exterior.coords),fill=1)
    for h in p.interiors:d.polygon(list(h.coords),fill=0)
    return np.asarray(m)>0
def at(x,y):return next(p for p in pol if p.contains(Point(x,y)))
water_=[p for p in pol if wm[mask(p)].mean()>.5]
pits=[at(831,802),at(992,815),at(639,995),at(1407,1186)]
rocks=[at(914,917),at(784,1142),at(584,940),at(1334,968),at(833,1129),at(1342,1308)]
outer=[at(1587,1038)]
nofloor=water_+pits+rocks+outer
fl=[p for p in pol if not any(p is q for q in nofloor)]
reach=[p for p in fl if W[mask(p)].mean()>.35]
G={'woh-gates-approach':(330,800),'northwest-terraces':(690,770),'shaft-terrace':(850,800),'north-plateau':(1120,800),'northeast-terraces':(1420,700),'dho-gates-approach':(1680,860),'west':(570,1150),'southwest':(650,1450),'west-camps':(890,1370),'east-camps':(1140,1360),'river-falls':(990,1100),'lower-gorge':(1020,1580),'east':(1440,1150),'southeast':(1420,1480),'covered-ways':(0,0),'exits':(0,0)}
def grp(g):
    q=g.interpolate(.5,True) if g.geom_type=='LineString' else g.representative_point()
    return min(list(G)[:14],key=lambda k:(G[k][0]-q.x)**2+(G[k][1]-q.y)**2)
el={k:[] for k in G}
def D(cs,z=False):return 'M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in cs)+(' Z' if z else '')
n=[0,0,0]
def floor(k,p,cls,layer,extra=''):
    n[0]+=1;ps_=p.geoms if hasattr(p,'geoms') else [p]
    d=' '.join(D(r.coords[:-1],True) for q in ps_ for r in [q.exterior,*q.interiors])
    el[k].append(f'<path id="floor-{n[0]}" class="{cls}" data-layer="{layer}" fill-rule="evenodd" d="{d}"/>'.replace('"/>','"'+extra+'/>'))
for p in fl:
  if p.area>20:
    lo=unary_union([box(900,1612,1150,1700),box(1383,500,1440,596)])
    q=p.intersection(lo);r_=p.difference(lo)
    floor(grp(p),r_,'rm-f-floor_field','floor-L0')
    if q.area>200:floor('exits',q,'rm-f-floor_field','context',' data-covered="no"')
# traced ids
tr=[(m.group(1),LineString([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m.group(2))])) for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',open('walls.svg').read())]
used=set();ru=unary_union(reach);items=[]
# fuse lines into long ones where only two meet
MV={(292,719):(289,719),(298,714):(302,716),(1676,719):(1682,717),(1685,723):(1695,721)}
ls=[[MV.get(p,p) for p in c] for c in ls]
pr=unary_union([p.exterior for p in pits])
net_=unary_union([LineString(c) for c in ls]).difference(pr.buffer(.6))
low=box(900,1612,1150,1700);top=box(1383,500,1440,596)
net_=net_.difference(low.intersection(box(900,0,995,2000)).union(low.intersection(box(1055,0,1150,2000)))).difference(box(1400,500,1440,596)).difference(box(1387,500,1440,563))
for a,b in(((936,1174),(948,1161)),((1053,1174),(1038,1162)),((1071,1282),(1072,1294)),((1231,1228),(1242,1244))):
    net_=net_.difference(LineString([a,b]).buffer(6,cap_style=2))
net_=[g for g in getattr(net_,'geoms',[net_])]
mer=linemerge(net_)
for p in pits:
    c=list(p.exterior.coords);best=(0,None)
    for i,t in tr:
        k=t.intersection(p.exterior.buffer(9)).length
        if k>best[0] and k>.6*t.length:best=(k,i)
    i=best[1]
    if i:used.add(i)
    else:n[1]+=1;i=f'wall-{n[1]}'
    un=' data-unreached="1"' if p.contains(Point(992,815)) else ''
    el[grp(p)].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D(c[:-1],True)}" data-pit="1"{un}/>')

for l in sorted(mer.geoms,key=lambda l:-l.length):
    if l.length<4:continue
    buf=l.buffer(10);best=(0,None)
    for i,t in tr:
        if i in used:continue
        k=t.intersection(buf).length
        if k>.6*t.length and k>best[0]:best=(k,i)
    if best[1]:used.add(best[1]);i=best[1]
    else:n[1]+=1;i=f'wall-{n[1]}'
    c=list(l.coords);cl=c[0]==c[-1];e=''
    if cl:
        pp=Polygon(c)
        if any(pp.symmetric_difference(q).area<60 for q in pits):e=' data-pit="1"'
    if l.intersection(ru.buffer(3)).length<.3*l.length:e+=' data-unreached="1"'
    el[grp(l)].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D(c[:-1] if cl else c,cl)}"{e}/>')
def line(k,cs,cls='rm-s-trail',layer='walls',extra=''):
    n[1]+=1;el[k].append(f'<path id="wall-{n[1]}" class="{cls}" data-layer="{layer}" d="{D(cs)}"{extra}/>')
floor('east-camps',Polygon([(1098,1223),(1147,1223),(1147,1250),(1098,1250)]),'rm-f-floor_built','floor-L0')
riv=unary_union(water_)
C1o="938,1172 928,1160 934,1144 934,1138 926,1136 919,1126 919,1118 924,1108 930,1097 943,1090 950,1083 966,1083 983,1091 990,1085 1010,1082 1034,1083 1050,1097 1058,1103 1064,1118 1064,1126 1057,1136 1050,1137 1052,1147 1057,1156 1057,1164 1050,1171"
C1i="947,1162 938,1157 944,1146 943,1134 936,1129 935,1110 941,1105 950,1097 956,1100 968,1101 980,1108 990,1100 1003,1093 1020,1099 1031,1100 1040,1100 1048,1108 1050,1120 1046,1130 1041,1134 1040,1146 1046,1157 1039,1163"
C2a="1071,1293 1094,1293 1109,1299 1120,1293 1131,1285 1146,1291 1160,1292 1172,1286 1187,1273 1190,1262 1190,1243 1200,1232 1186,1214 1184,1202 1192,1194 1190,1172 1198,1160 1210,1162 1230,1162 1243,1172 1240,1186 1231,1195 1229,1208 1238,1222 1232,1229"
C2b="1070,1283 1082,1277 1096,1276 1108,1283 1118,1279 1135,1274 1156,1277 1168,1278 1175,1270 1180,1262 1176,1248 1179,1232 1178,1212 1175,1195 1175,1182 1184,1164 1197,1152 1208,1147 1224,1147 1244,1158 1257,1175 1257,1190 1243,1204 1249,1218 1247,1230 1241,1243"
for a,b in((C1o,C1i),(C2a,C2b)):
    a_,b_=a,b;a,b=ps(a),ps(b);q=Polygon(a+b[::-1]).buffer(0).difference(riv)
    q=MultiPolygon([g for g in getattr(q,'geoms',[q]) if g.area>40]) 
    floor('covered-ways',q,'rm-f-paper','floor-L0');
    if a_==C1o:
        i,j=a.index((919,1118)),a.index((930,1097));k,m_=a.index((1050,1097)),a.index((1064,1118))
        line('covered-ways',a[:i+1]);line('covered-ways',[(935,1096)]+a[j+1:k]+[(1046,1094)]);line('covered-ways',a[m_:])
        i,j=b.index((935,1110)),b.index((950,1097));k,m_=b.index((1031,1100)),b.index((1048,1108))
        line('covered-ways',b[:i+1]);line('covered-ways',b[j:k+1]);line('covered-ways',b[m_:])
    else:line('covered-ways',a);line('covered-ways',b)
L46=L46.replace('288,718','289,719');R46=R46.replace('302,717','302,716');R17=R17.replace('1695,720','1695,721')
for a,b in((L46,R46),(L17,R17)):
    a,b=ps(a),ps(b);floor('exits',Polygon(a+b[::-1]).buffer(0),'rm-f-paper','floor-L0');line('exits',a);line('exits',b)
floor('exits',Polygon(ps("218,606 220,596 227,583 243,573 256,571 256,586 240,585 238,592 227,602 228,606")),'rm-f-paper','context',' data-covered="yes"')
floor('exits',Polygon(ps("1736,640 1744,641 1744,634 1757,622 1754,606 1760,586 1776,574 1792,571 1792,586 1777,588 1763,602 1766,609 1764,628 1754,641 1741,650 1736,650")),'rm-f-paper','context',' data-covered="yes"')
for c in("923,1077 929,1077 932,1106 925,1106","1053,1077 1060,1077 1057,1106 1050,1106","783,1031 783,1024 815,1024 815,1031"):
    c=ps(c);floor('river-falls',Polygon(c),'rm-f-floor_built','floor-L1')
    line('river-falls',[c[0],c[3]],'rm-s-wall_built');line('river-falls',[c[1],c[2]],'rm-s-wall_built')
s=open('drawing.svg').read().replace('</svg>','')
for k,v in el.items():
    if v:s+=f'<g id="{k}" data-name="{k.replace("-"," ").capitalize()}">\n'+'\n'.join(v)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n');print({k:len(v) for k,v in el.items()},'traced ids',len(used))
