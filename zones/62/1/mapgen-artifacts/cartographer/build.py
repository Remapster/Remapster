# Builds out/drawing.svg. Tunnels: the edge of the rock floor (halls trim), eased; chasms, great halls and crossings: points read off the pictures.
import re,numpy as np
from scipy import ndimage as nd
from shapely.geometry import Polygon,MultiPolygon,LineString,Point,box,shape
from shapely.ops import unary_union,linemerge,nearest_points
from shapely.affinity import translate
H=np.load('scratch/halls.npz'); L=np.load('scratch/lower.npz')
def P(s): return [tuple(map(float,p.split(','))) for p in s.split()]
def poly(s): return Polygon(P(s)).buffer(0)
def px(x0,y0,x1,y1): return slice(int(y0*2),int(y1*2)),slice(int(x0*2),int(x1*2))
def topoly(m):
    bs=[]
    for y in np.flatnonzero(m.any(1)):
        d=np.diff(np.r_[0,m[y].astype(np.int8),0]); a=np.flatnonzero(d==1); b=np.flatnonzero(d==-1)
        bs+=[box(i/2,y/2,j/2,y/2+.5) for i,j in zip(a,b)]
    return unary_union(bs)
def polys(g): return [g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    if g.geom_type=='LinearRing': return [LineString(g.coords)]
    return [l for q in getattr(g,'geoms',[]) for l in lines(q)]
def ease(g,r=1.6,tol=1.1,minhole=40):
    g=g.buffer(r).buffer(-2*r).buffer(r)          # nooks and bumps under 2r go
    out=[]
    for p in polys(g):
        if p.area<60: continue
        q=Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>minhole]).simplify(tol)
        out.append(q)
    return rnd(unary_union(out))
def rnd(g):
    def r(c):
        o=[]
        for x,y in c:
            p=(round(x),round(y))
            if not o or o[-1]!=p:o.append(p)
        return o
    return unary_union([Polygon(r(p.exterior.coords),[r(h.coords) for h in p.interiors if len(set(r(h.coords)))>2]).buffer(0) for p in polys(g)])

# --- hand-read shapes -------------------------------------------------------
chE=poly('''1334,580 1342,584 1347,594 1350,606 1353,620 1356,634 1357,645 1355,656 1357,669 1362,669 1362,681 1355,683 1357,692 1360,702 1359,711
 1356,722 1354,732 1357,742 1355,752 1360,764 1359,773 1355,786 1353,794 1362,797 1362,810 1357,817 1360,828 1360,838 1356,850 1354,862 1354,875 1356,890 1357,905
 1354,918 1351,930 1346,944 1339,955 1334,957 1326,953 1321,942 1316,930 1314,920 1317,908 1322,896 1321,882 1317,872 1315,862 1316,850 1319,838
 1322,826 1318,821 1308,820 1308,810 1316,811 1314,803 1315,795 1319,782 1321,770 1318,756 1315,744 1313,736 1315,726 1313,724 1313,711 1319,713 1321,705
 1320,697 1317,686 1314,675 1314,664 1320,654 1322,646 1322,634 1319,622 1315,610 1316,598 1320,590 1326,583''')
chW=poly('''1162,899 1170,902 1176,912 1181,925 1180,938 1176,948 1173,957 1174,967 1178,976 1181,985 1182,994 1180,1004 1176,1013 1174,1024 1177,1036
 1181,1046 1182,1056 1180,1067 1178,1080 1176,1090 1176,1100 1180,1112 1181,1122 1177,1134 1173,1146 1174,1158 1178,1170 1181,1184 1179,1196 1172,1208 1162,1212
 1152,1207 1148,1194 1145,1180 1141,1166 1139,1152 1142,1140 1143,1129 1142,1123 1138,1121 1138,1112 1143,1112 1143,1108 1139,1100 1136,1088 1138,1078 1142,1066 1143,1054
 1139,1040 1136,1028 1137,1016 1142,1004 1145,994 1144,984 1141,974 1139,962 1142,946 1146,932 1148,918 1152,906 1157,900''')
# great hall: the same rock in both places, 512 px east and 384 px south of each other
hall=poly('''950,470 958,480 973,487 990,487 1002,483 1013,480 1024,488 1034,489 1052,487 1066,488 1075,494 1081,505 1085,516 1084,524 1088,534 1092,536 1092,552 1088,554
 1083,560 1083,570 1084,578 1080,588 1072,594 1060,597 1048,598 1036,606 1026,602 1020,597 1002,596 985,598 973,599 958,606 950,616''')
poolN='973,487 966,497 957,502 954,508 952,517 957,521 963,528 965,535 981,538 1000,536 1010,537 1019,545 1026,548 1032,546 1042,537 1058,537 1070,536 1078,530 1085,520'
poolS='973,599 963,591 957,583 953,576 955,569 963,565 969,560 972,554 986,552 1003,551 1013,558 1022,563 1033,563 1042,558 1052,552 1066,551 1075,553 1083,560'
def sh(s,dx,dy): return [(x+dx,y+dy) for x,y in P(s)]
# north crossing: upper tunnel U over lower tunnel D
U=poly('1262,733 1265,734 1271,734 1277,730 1281,723 1286,714 1290,710 1295,708 1303,708 1313,711 1319,713 1320,718 1315,726 1313,724 1296,717 1292,726 1289,738 1271,744 1262,744')
Dw=P('1273,680 1274,700 1273,707 1277,717 1283,721 1293,728 1302,728 1315,724'); De=P('1288,680 1289,700 1292,711 1298,714 1306,714 1313,713 1319,714')
D=Polygon(Dw+De[::-1]).buffer(0)

# --- base -------------------------------------------------------------------
rock=H['rock'].copy(); lava=H['lava']
s=px(1150,845,1246,945); rock[s]=L['rock'][s]; rock[px(1225,858,1246,883)]=False; rock[px(1229,850,1246,883)]=H['rock'][px(1229,850,1246,883)]     # south crossing: the lower tunnel only
for b in [(1312,570,1361,958),(1120,890,1182,1108),(1138,1100,1182,1216),(1262,690,1313,732),(1289,700,1313,732)]: rock[px(*b)]=False
rock[px(1262,728,1313,748)]=False
for dx,dy in((0,0),(512,384)): rock[px(970+dx,470+dy,1092+dx,534+dy)]=False; rock[px(970+dx,554+dy,1092+dx,612+dy)]=False
rock[px(1312,960,1376,994)]=False; rock[px(1312,1054,1376,1088)]=False   # alcoves behind the rock
rock[px(1024,770,1025,840)]=False
lab,n=nd.label(nd.binary_closing(lava,iterations=1)); ob=nd.find_objects(lab); pools=[]
for i,o in enumerate(ob):
    m=lab[o]==i+1; a=m.sum()/4
    if not 60<a<2500: continue
    y0,x0=o[0].start/2,o[1].start/2; y1,x1=o[0].stop/2,o[1].stop/2; cx,cy=(x0+x1)/2,(y0+y1)/2
    if any(box(925+dx,440+dy,1125+dx,645+dy).contains(Point(cx,cy)) for dx,dy in((0,0),(512,384))) or chE.contains(Point(cx,cy)) or chW.contains(Point(cx,cy)): continue
    f=np.zeros_like(lava); f[o]=nd.binary_fill_holes(m); 
    ring=nd.binary_dilation(f[max(o[0].start-6,0):o[0].stop+6,max(o[1].start-6,0):o[1].stop+6],iterations=3)
    r=(rock|f)[max(o[0].start-6,0):o[0].stop+6,max(o[1].start-6,0):o[1].stop+6]
    if (ring&~r).sum()>12: continue
    pools.append(topoly(f)); rock|=f
# the two pools of the bridge chamber, their far rim is the wall
rock=nd.binary_closing(rock,iterations=3)
base=topoly(rock)
base=unary_union([p for p in polys(base) if p.area>150]).buffer(-.5)
base=ease(base)
mouth=poly('1177,1067 1187,1070 1187,1083 1177,1080')
A=unary_union([base,U,mouth,chE,chW,hall,translate(hall,512,384)]).buffer(.6,join_style=2).buffer(-.6,join_style=2)
A=rnd(Polygon) if False else rnd(A)
# --- cuts at exits and passages: (line, box of the way past, seed inside the map) ---------------------------------
cuts={'z1q0':((1187,1680,1187,1712),(1187,1686,1222,1712)),'z1q2':((940,1795,985,1795),(940,1795,1000,1828)),'z1q4':((1827,655,1827,690),(1827,655,1862,695)),
 'z1q8':None,'z1qa':((1070,894,1105,894),(1070,862,1108,894)),'z1qc':((815,1149,850,1149),(815,1112,855,1149)),'z1qe':((675,910,675,945),(675,905,712,950)),'z1qg':((430,1405,465,1405),(437,1372,470,1405))}

# --- the map's own floor and the ways past ---------------------------------------------------------------------------
cut8=1245
ctx={}
up=np.zeros_like(rock); s_=px(1222,850,1268,884); up[s_]=H['rock'][s_]
c8=ease(topoly(nd.binary_closing(up,iterations=2)).buffer(-.5))
own=A
for k,v in cuts.items():
    if v: b=box(*v[1])
    else: continue
    g=[p for p in polys(own.intersection(b))]; ctx[k]=max(g,key=lambda p:p.area)
kill=[box(1187,1560,1240,1720),box(940,1795,1030,1840),box(1827,650,1880,745),box(1060,840,1160,894),box(760,1100,850,1149),box(675,905,725,1000),box(380,1360,470,1405)]
for b in kill: own=own.difference(b)
ctx['z1q8']=max(polys(unary_union([own.intersection(box(1238,845,cut8,884)),c8.intersection(box(1222,850,1238.5,884))])),key=lambda p:p.area)
own=own.difference(box(1226.5,850,cut8,884))
own=own.difference(box(1200,858,cut8,882).difference(box(1200,858,1225,882))) if False else own
# passages: the data stops at a straight edge
ctx['p62-2-west']=Polygon([(192,855),(224,855),(224,873),(192,873)])
ctx['p62-2-mid']=Polygon([(672,855),(704,855),(704,873),(672,873)])
ctx['p62-2-north']=Polygon([(896,407),(928,407),(928,425),(896,425)])
ctx['p62-2-hall']=Polygon([(960,727),(992,727),(992,745),(960,745)])
own=rnd(own); own=unary_union([p for p in polys(own) if p.area>400])
def ends(x0,x1,y0,y1):
    g=[l.bounds for l in lines(own.boundary.intersection(box(x0,y0,x1,y1)))]
    return g
# --- walls -------------------------------------------------------------------------------------------------------------
gaps=[LineString([(224,850),(224,880)]),LineString([(672,850),(672,880)]),LineString([(928,402),(928,430)]),LineString([(992,727),(992,745)])]
gaps+=[LineString([v[0][:2],v[0][2:]]) for v in cuts.values() if v]+[LineString([(cut8,850),(cut8,885)])]

ownD=unary_union([own,D])
b=ownD.boundary
for g in gaps: b=b.difference(g.buffer(1.6,cap_style=2))
def join(g):
    g=linemerge(g) if g.geom_type!='LineString' else g
    return lines(g)
nat=join(b)
def LS(s): return LineString(P(s))
def onto(l,g,r=9):          # both ends of l onto the outline g
    c=list(l.coords)
    for i in(0,-1):
        q=g.interpolate(g.project(Point(c[i])))
        if q.distance(Point(c[i]))<r: c[i]=(round(q.x),round(q.y))
    return LineString(c)
out=ownD.boundary
# drops beside the walks: name, line, ends to the wall
EC=['1322,652 1320,660 1321,668 1350,668 1351,660 1355,656','1317,686 1323,690','1323,690 1321,682 1322,676 1348,676 1351,684','1351,684 1355,683',
 '1323,690 1328,700 1327,710 1324,720 1321,728 1323,733 1347,733 1349,728 1350,718 1353,706 1351,696 1351,684',
 '1316,860 1321,852 1326,842 1328,830 1325,816 1321,808 1320,798 1323,786 1326,776 1327,765 1324,752 1322,742 1323,739 1347,739 1351,748 1353,762 1351,774 1350,786 1347,796 1346,804 1348,812 1352,820 1353,832 1352,845 1350,857 1349,866 1354,875']
WC=['1145,994 1146,1006 1142,1022 1145,1038 1147,1048 1151,1052 1172,1052 1172,1042 1168,1032 1167,1024 1170,1012 1174,998 1174,984 1172,976 1177,974',
 '1172,1059 1151,1059 1147,1064 1145,1076 1142,1088 1145,1100 1147,1112','1143,1110 1147,1112','1147,1112 1150,1117 1173,1117 1174,1109','1174,1109 1180,1110',
 '1174,1109 1170,1098 1168,1086 1172,1072 1174,1064 1172,1059','1142,1137 1147,1129 1150,1123 1173,1123 1172,1132 1176,1138']
def sn(s,free=()):          # only an end within 3 px of the wall is put on it
    l=LS(s); return onto(l,out,3.2)
led=[('chasm-east',sn(s)) for s in EC]+[('chasm-west',sn(s)) for s in WC]
led+=[('chasm-west',LS('1180,1067 1178,1080'))]
hw=[]
for a,dx,dy in(('great-hall-north',0,0),('great-hall-east',512,384)):
    for q in(poolN,poolS): led.append((a,onto(LineString(sh(q,dx,dy)),out,7)))
# chamber and the end of the loop under it: a drop of 20 yalm
tip=min((c for p in polys(ownD) for h in p.interiors for c in h.coords),key=lambda c:Point(c).distance(Point(1590,687))); print('tip',tip)
led.append(('north-east',onto(LS(f'{tip[0]:.0f},{tip[1]:.0f} 1593,700 1592,711 1598,719 1604,724 1609,727'),out,7)))
BIG=[LS('1141,787 1144,779 1153,774 1160,776 1165,783 1174,780 1179,785 1178,794 1175,804 1169,809 1161,809 1155,804 1154,799 1158,797 1163,802 1168,800 1169,794 1159,791 1156,786 1149,785 1146,790 1141,787'),
 LS('511,1049 512,1043 522,1042 530,1045 534,1053 538,1060 536,1065 530,1066 529,1072 532,1081 526,1083 520,1081 510,1079 503,1071 503,1063 508,1058 513,1060 510,1065 510,1070 514,1073 518,1071 520,1064 527,1060 528,1052 523,1048 511,1049')]
for p in pools:
    if p.area>550: continue
    q=rnd(p.buffer(1.2).buffer(-1.2).simplify(1.0)); q=max(polys(q),key=lambda t:t.area); led.append((None,LineString(q.exterior.coords)))
led+=[(None,l) for l in BIG]
# the crossing tunnels
vis=lines(U.boundary.intersection(D.buffer(-.4)).difference(box(1311,700,1330,740)))
led+=[('chasm-east',LineString([tuple(map(round,c)) for c in l.coords])) for l in vis if l.length>4]
hid=[]
for side in(Dw,De):
    l=LineString(side).intersection(U.buffer(.3))
    hid+=[LineString([tuple(map(round,c)) for c in k.coords]) for k in lines(l) if k.length>4]
hid+=[LS('1180,1067 1172,1066'),LS('1178,1080 1169,1082')]
# gates in brick walls
gates=[]
for x,y,w in [(768,1472,6),(992,1376,6),(864,1248,6),(1024,1152,6),(608,1056,6),(448,1024,6),(576,960,6),(960,448,6),(960,640,6),(800,1376,5.6),(608,1312,5.6),(608,1120,5.6),(1568,608,6)]:
    best=None
    for dx,dy in((1,0),(0,1)):
        ch=[l for l in lines(own.intersection(LineString([(x-45*dx,y-45*dy),(x+45*dx,y+45*dy)]))) if l.distance(Point(x,y))<1]
        if ch and(best is None or ch[0].length<best[0]): best=(ch[0].length,ch[0].bounds,dx)
    ln,B,h=best; r=w*.8; print('gate',x,y,'way',round(ln),'opening',round(2*r))
    for p,q in(((B[0],B[1]),(x-r,y) if h else (x,y-r)),((B[2],B[3]),(x+r,y) if h else (x,y+r))):
        p=tuple(map(round,p)); q=tuple(map(round,q))
        if Point(p).distance(Point(q))>=2: gates.append(LineString([p,q]))
# faces of the chasms and halls, for the upper floors
from shapely.ops import polygonize
def faces(area,ls):
    g=ownD.intersection(area).buffer(0); cutl=[]
    for l in ls:
        cutl.append(l)
        for e in(l.coords[0],l.coords[-1]):
            q=nearest_points(g.boundary,Point(e))[0]
            if 0<q.distance(Point(e))<8: cutl.append(LineString([e,(q.x+(q.x-e[0])*.3,q.y+(q.y-e[1])*.3)]))
    return [p.buffer(.05,join_style=2) for p in polys(g.difference(unary_union(cutl).buffer(.05)))]
E1=[l for a,l in led if a=='chasm-east']; W1=[l for a,l in led if a=='chasm-west']
fE=faces(chE,E1); fW=faces(chW,W1)
def at(fs,pts): return unary_union([f for f in fs if any(f.buffer(.2).contains(Point(p)) for p in pts)])
floors=[]
upE=at(fE,[(1335,736)]); loE=at(fE,[(1335,672)]); upW=at(fW,[(1160,1055)]); loW=at(fW,[(1160,1120)])
print('faces',[(round(f.representative_point().x),round(f.representative_point().y),round(f.area)) for f in fE+fW])
Ubar=U.intersection(box(1276,700,1320,745))
floors.append(('chasm-east','floor-L2',unary_union([upE,Ubar]).difference(box(0,0,1,1)))); floors.append(('chasm-east','floor-L1',loE)); floors.append(('chasm-west','floor-L2',upW)); floors.append(('chasm-west','floor-L1',loW))
for a,dx,dy in(('great-hall-north',0,0),('great-hall-east',512,384)):
    ls=[l for n,l in led if n==a]; f=faces(translate(hall,dx,dy),ls)
    floors.append((a,'floor-L1',at(f,[(960+dx,544+dy)])))
# --- groups -------------------------------------------------------------------------------------------------------------
AR=[('chasm-east','Eastern chasm',(1312,570,1362,960)),('chasm-west','Western chasm',(1130,890,1187,1216)),('great-hall-north','Northern lava hall',(925,440,1095,615)),('great-hall-east','Eastern lava hall',(1437,825,1607,1000)),
 ('west-caves','Western caves',(200,820,720,1130)),('south-west','South-western tunnels',(330,1130,725,1480)),('south-caves','Southern caves',(725,1300,1230,1860)),('middle','Middle tunnels',(725,840,1130,1300)),
 ('bridge-chamber','Bridge chamber',(1185,850,1460,1100)),('north-tunnels','Northern tunnels',(840,390,1312,870)),('north-east','North-eastern tunnels',(1362,560,1900,1100))]
def area(l):
    p=l.interpolate(.5,normalized=True)
    for k,_,b in AR:
        if box(*b).covers(p): return k
    return min(AR,key=lambda a:box(*a[2]).distance(p))[0]
# --- traced ids ---------------------------------------------------------------------------------------------------------
TR={}
for m in re.finditer(r'<path ([^>]*)/>',open('walls.svg').read()):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1])); TR[a['id']]=LineString([tuple(map(float,c.split(','))) for c in re.findall(r'[\d.-]+,[\d.-]+',a['d'])])
used=set(); n=[0]
def split(l):
    c=list(l.coords); lab=[]
    for p,q in zip(c,c[1:]):
        s=LineString([p,q]); best=None
        for t,g in TR.items():
            if g.distance(s)<3:
                o=s.intersection(g.buffer(3)).length/max(s.length,.1)
                o-=.02*g.hausdorff_distance(s)/100
                if best is None or o>best[0]: best=(o,t)
        lab.append(best[1] if best and best[0]>.6 else None)
    runs=[]
    for i,t in enumerate(lab):
        if runs and(runs[-1][0]==t or t is None): runs[-1][2]=i+1
        elif runs and runs[-1][0] is None: runs[-1][0]=t; runs[-1][2]=i+1
        else: runs.append([t,i,i+1])
    m=[]
    for r in runs:          # short runs go to the one before
        if m and LineString(c[r[1]:r[2]+1]).length<25: m[-1][2]=r[2]
        else: m.append(r)
    if len(m)>1 and LineString(c[m[0][1]:m[0][2]+1]).length<25: m[1][1]=m[0][1]; m=m[1:]
    return [(t,c[i:j+1]) for t,i,j in m]
def ident(t,kind='wall'):
    if t and t not in used:
        used.add(t); return t.replace('wall-t','ledge-t') if kind=='ledge' else t
    n[0]+=1; return f'{kind}-{n[0]}'
def d(c): 
    c=[(round(x),round(y)) for x,y in c]; c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
    z=len(c)>3 and c[0]==c[-1]; 
    return 'M'+' L'.join(f'{x},{y}' for x,y in (c[:-1] if z else c))+(' Z' if z else '')
def dp(g): return ' '.join(d(r.coords) for p in polys(g) for r in [p.exterior,*p.interiors])
G={k:[] for k,_,_ in AR}; k=0
def fl(a,layer,g,cls='rm-f-floor_field',extra=''):
    global k; k+=1; G[a].append(f'<path id="floor-{k}" class="{cls}" data-layer="{layer}" fill-rule="evenodd" d="{dp(g)}"{extra}/>')
RE=box(1140,300,2000,870)
if __name__=='__main__':
    for p in polys(rnd(ownD)): fl(area(LineString([p.representative_point(),p.representative_point().buffer(1).exterior.coords[0]])),'floor-L0',p)
    for a,l,g in sorted(floors,key=lambda f:f[1]): fl(a,l,rnd(g))
    for q_,c in ctx.items(): fl(area(LineString(c.exterior.coords)),'context',rnd(c),extra=' data-covered="yes"' if q_=='z1q8' else '')
    for l in nat:
        if l.length<4: continue
        for t,c in split(l): G[area(LineString(c))].append(f'<path id="{ident(t)}" class="rm-s-wall" data-layer="walls" d="{d(c)}"/>')
    for a,l in led:
        s=split(l); t=max(s,key=lambda r:LineString(r[1]).length)[0]
        G[a or area(l)].append(f'<path id="{ident(t,"ledge")}" class="rm-s-wall" data-layer="walls" d="{d(l.coords)}"/>')
    for l in hid: G[area(l)].append(f'<path id="{ident(None)}" class="rm-s-wall" data-layer="walls-hidden" d="{d(l.coords)}"/>')
    for l in gates: G[area(l)].append(f'<path id="{ident(None)}" class="rm-s-wall_built" data-layer="walls" d="{d(l.coords)}"/>')
    head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
    open('out/drawing.svg','w').write(head+''.join(f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(G[a])+'\n</g>\n' for a,nm,_ in AR)+'</svg>\n')
    print([round(p.area) for p in polys(ownD)],'floors',[(a,l,round(g.area)) for a,l,g in floors],'walls',len(nat),'hid',[d(h.coords) for h in hid],[d(v.coords) for v in vis])
