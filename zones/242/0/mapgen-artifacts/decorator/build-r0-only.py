import math,re
dr=open('drawing.svg').read()
def pts(id):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%id,dr).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
C=(1024,1228)
def hit(poly,a):
    dx,dy=math.sin(a),-math.cos(a);best=None
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]):
        ex,ey=x2-x1,y2-y1;den=dx*ey-dy*ex
        if abs(den)<1e-9: continue
        wx,wy=x1-C[0],y1-C[1]
        t=(wx*ey-wy*ex)/den;s=(wx*dy-wy*dx)/den
        if t>0 and -1e-6<=s<=1+1e-6 and (best is None or t<best): best=t
    return C[0]+best*dx,C[1]+best*dy
outer=pts('wall-t76693')
inner=pts('wall-tcef30')+pts('wall-t1fadc')
st=['<path id="stair-1" class="rm-s-stair" data-layer="stairs" d="M817,943 L761,858"/>']
for k in range(1,400):
    a=math.radians(-36-0.75*k)
    if abs(math.degrees(a)+270)<.1: break
    (x,y),(u,v)=hit(inner,a),hit(outer,a)
    st.append('<path id="stair-%d" class="rm-s-stair" data-layer="stairs" d="M%.1f,%.1f L%.1f,%.1f"/>'%(k+1,x,y,u,v))
# past the cut: on to y 1184 between wall-2 and wall-3
n=len(st)
for k in range(8):
    a=math.radians(-270-0.75*k)
    (x,y),(u,v)=hit([(1379,1229),(1377,1180)],a),hit([(1478,1229),(1477,1170)],a)
    if min(y,v)<1187: break
    st.append('<path id="stair-%d" class="rm-s-stair" data-layer="stairs" d="M%.1f,%.1f L%.1f,%.1f"/>'%(n+1+k,x,y,u,v))
def box(id,p,fill='rm-f-paper'):
    d='M'+' L'.join('%d,%d'%q for q in p)+' Z'
    r='<path id="%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="%s"/>'%(id,d)
    if fill!='rm-f-paper':
        r+='\n<path id="%s-crop" data-layer="decorations" class="%s" d="%s"/>'%(id,fill,d)
    return r
def bed(id,x,y,r):
    return '<circle id="%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="%d" cy="%d" r="%d"/>\n<circle id="%s-crop" data-layer="decorations" class="rm-f-vegetation rm-s-decoration" cx="%d" cy="%d" r="%d"/>'%(id,x,y,r,id,x,y,r-6)
def tree(i,x,y,k):
    return '<use id="tree-%d" data-layer="decorations" href="#rm-tree" x="%.1f" y="%.1f" width="%.1f" height="%.1f"/>'%(i,x-22*k,y-50*k,44*k,52*k)
def arc(id,d): return '<path id="%s" data-layer="landmarks" class="rm-s-detail" d="%s"/>'%(id,d)
V='rm-f-vegetation'
hall=[
 arc('mound-west-course','M674,1207 L684,1212 L689,1228 L684,1244 L675,1249'),
 arc('mound-south-west-course','M764,1463 L772,1460 L782,1465 L791,1476 L790,1490'),
 arc('mound-south-course','M1003,1580 L1010,1569 L1024,1564 L1038,1569 L1045,1580'),
 arc('mound-south-east-course','M1259,1492 L1257,1477 L1266,1463 L1276,1460 L1285,1464'),
 arc('root-north','M1224,1155 C1252,1118 1290,1108 1312,1090 C1330,1075 1358,1075 1376,1090 C1398,1108 1416,1130 1430,1149'),
 arc('root-fork','M1273,1190 Q1298,1152 1342,1150 Q1360,1152 1369,1168'),
 '<ellipse id="root-trunk" data-layer="landmarks" class="rm-s-detail" cx="1343" cy="1112" rx="25" ry="20"/>',
 box('stone-1',[(1184,1130),(1228,1126),(1199,1150)]),
 box('stone-2',[(1200,1196),(1227,1227),(1178,1227),(1185,1208)]),
 box('stone-3',[(1229,1254),(1278,1227),(1279,1241),(1232,1266)]),
 box('crate-1',[(1191,1050),(1206,1038),(1214,1047),(1199,1060)]),
 box('crate-2',[(928,1272),(938,1280),(928,1296),(918,1287)])]
T=[(894,1069,1),(1254,1055,1.05),(803,1181,.95),(1130,1201,1),(785,1303,1.05),(908,1316,1),(1264,1323,.95),(1148,1398,1.05),(919,1436,.95)]
hall+=[tree(i+1,x,y+18,k) for i,(x,y,k) in enumerate(T)]
ter=[
 arc('mound-north-course','M1002,718 L1006,729 L1015,737 L1024,739 L1033,737 L1042,729 L1046,718'),
 arc('mound-north-east-course','M1371,854 L1364,866 L1367,881 L1380,889 L1400,885'),
 box('planter-1',[(879,950),(919,950),(919,962),(879,962)],V),
 box('planter-2',[(1125,949),(1166,949),(1166,962),(1125,962)],V),
 box('planter-3',[(932,983),(943,979),(957,1015),(946,1019)],V),
 box('planter-4',[(1036,1276),(1050,1277),(1048,1318),(1034,1316)],V),
 box('planter-5',[(1414,920),(1425,916),(1443,946),(1432,951)],V),
 box('planter-6',[(1441,964),(1451,960),(1467,994),(1456,999)],V),
 box('planter-7',[(1472,1011),(1482,1008),(1495,1042),(1484,1046)],V),
 bed('bed-1',965,756,25),bed('bed-2',1083,749,24),bed('bed-3',1221,896,25),
 box('chest-1',[(1472,1083),(1509,1075),(1513,1097),(1478,1106)]),
 box('chest-2',[(1497,1105),(1513,1101),(1518,1124),(1506,1127)])]
s=open('decor.svg').read()
for g,l in(('hall',hall),('terrace',ter),('winding-stairs',st)):
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s);print(len(st),st[-1])
