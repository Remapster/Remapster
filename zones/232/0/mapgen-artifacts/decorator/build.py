import json,re,sys
sys.path.insert(0,'.')
from shapely.geometry import shape,box
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
W=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
P={}
def add(area,s): P.setdefault(area,[]).append(s)
def rect(area,id,x0,y0,x1,y1,layer='decorations',cls='rm-f-paper rm-s-decoration'):
    add(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>')
n={}
def ln(area,fl,x0,y0,x1,y1):
    n[fl]=n.get(fl,0)+1
    f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    add(area,f'<line id="stair-{fl}-{n[fl]}" data-layer="stairs" class="rm-s-stair" x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}"/>')
D='airship-docks'
add(D,'<path id="water.docks" data-layer="water" class="rm-f-water" d="'+open('scratch/water.d').read().strip()+'"/>')
rect(D,'agency',973,723,1044,800,'landmarks','rm-f-building rm-s-building')
for y in range(667,693,5): ln(D,'avenue-north',934,y,976,y)
for y in range(872,898,5): ln(D,'avenue-south',934,y,976,y)
for x in (1026,1031,1036): ln(D,'pier',x,683,x,700)
for x in range(1025,1062,5): ln(D,'pier-yard',x,700,x,715)
for y in range(1012,1034,5): ln(D,'jetty',1027,y,1046,y)
for x in range(922,947,5): ln(D,'jetty-west',x,384,x,397)
for x in range(977,1000,5): ln(D,'jetty-east',x,435,x,448)
G='gallery'
for y in (1130,1135,1140,1145,1150): ln(G,'curve',1152,y,1165,y)
def along(p,t):
    import math
    L=[math.dist(a,b) for a,b in zip(p,p[1:])];s=t*sum(L)
    for a,b,l in zip(p,p[1:],L):
        if s<=l+1e-9: return a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l
        s-=l
def fan(area,fl,a,b,k,first=0):
    for i in range(first,k+1): ln(area,fl,*along(a,i/k),*along(b,i/k))
fan(G,'curve',[(1152,1156),(1149,1163),(1140,1167),(1132,1167)],[(1165,1157),(1165,1158),(1163,1168),(1157,1177),(1148,1183),(1139,1184),(1132,1184)],9)
for x in (1089,1094,1099): ln(G,'landing',x,1167,x,1178)
for x in range(932,960,5): ln('west-way','west-corridor',x,1243,x,1264)
def diag(area,fl,a,b,ax,bx,k):  # treads between two parallel edges
    for i in range(k+1):
        t=i/k; ln(area,fl,a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,ax[0]+(bx[0]-ax[0])*t,ax[1]+(bx[1]-ax[1])*t)
diag('west-way','west-hall',(809,1177),(789,1196),(823,1190),(803,1209),5)
E='east-way'
for x in range(1197,1223,5): ln(E,'east-corridor',x,1053,x,1072)
for y in range(1098,1124,5): ln(E,'east-bend',1258,y,1278,y)
for x in range(1186,1213,5): ln(E,'east-lower',x,1181,x,1202)
diag(E,'east-hall',(1279,1189),(1296,1206),(1266,1203),(1283,1219),4)
fan(E,'magicmart',[(1290,1126),(1298,1123),(1303,1114)],[(1290,1139),(1300,1137),(1309,1130),(1314,1122),(1315,1112)],8)
A='auction-square'
for x in range(985,1016,5): ln(A,'terrace-west',x,1325,x,1344)
for x in range(1123,1154,5): ln(A,'terrace-east',x,1325,x,1344)
for r,o in (('368',0),('367',64 if False else 65)):
    x0=1011+o;x1=1062+(64 if o else 0)
    add('room-'+r,f'<path id="ramp-{r}" data-layer="decorations" data-sub-area="{r}" class="rm-s-decoration" d="M{1025+o},1195 L{x1},1195 M{x0},1211 L{1048+o},1211"/>')
cand=[('avenue',960,y,973,y+10) for y in (564,629,705,820,909,974)]
cand+=[('dock-north',x,1038,x+10,1049) for x in (936,1000,1064,1128)]
cand+=[('dock-south',x,1125,x+10,1138) for x in (936,1000,1064,1128)]
cand+=[('auction',x,1243,x+10,1256) for x in (1000,1064,1128)]+[('auction',974,1282,986,1292),('auction',1153,1282,1165,1292)]
for i,(k,*b) in enumerate(cand):
    c=box(*b).buffer(-2); fr=W.intersection(c).area/c.area
    print(k,b,'walkable %.2f'%fr)
    if fr<.4:
        if k=='dock-south': b[3]=1136 if b[0]==936 else 1131
        if k=='auction':
            if b[1]==1243: b[1]=1246
            elif b[0]==974: b[0]=976
            else: b[2]=1162
        rect(A if k=='auction' else D,f'pillar-{i+1}',*b)
add(D,'<circle id="barrel-1" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="962" cy="721" r="3.5"/>')
add(D,'<circle id="barrel-2" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="969" cy="720" r="3.5"/>')
add(D,'<path id="agency-rope" data-layer="decorations" class="rm-s-decoration" d="M1018,802 L1018,814"/>')
s=open('decor.svg').read()
for a,l in P.items():
    s,k=re.subn(r'(<g id="%s"[^>]*>\n)'%re.escape(a),lambda m:m[1]+'\n'.join(l)+'\n',s); assert k==1,a
open('out/decor.svg','w').write(s)
