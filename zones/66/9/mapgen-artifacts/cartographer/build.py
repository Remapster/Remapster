import json,re
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiLineString
from shapely.ops import unary_union,linemerge,nearest_points
W=json.load(open('walkable.geojson'))
main=[f for f in W['features'] if f['properties']['piece']==0][0]['geometry']['coordinates']
R=lambda p:(int(round(p[0])),int(round(p[1])))
ext=Polygon(main[0]); island=Polygon([h for h in main[1:] if Polygon(h).area>2000][0])
# the floor stops at the cut of each passage
clip=unary_union([box(600,600,1400,1500)]).difference(unary_union([
 box(720,960,750,970),box(820,1105,832,1135),box(915,1344,940,1355),box(1088,1235,1095,1262),box(1170,1024,1200,1030)]))
ext=ext.intersection(clip)
if ext.geom_type!='Polygon': ext=max(ext.geoms,key=lambda g:g.area)
# no floor behind the hut's hangings, two bumps in the south cliff
for b in (box(1030,1068,1041,1078),box(1071,1064,1081,1078)):
    cut=b.intersection(ext)
    line=LineString([(1030,1066),(1037,1071),(1043,1074)]) if b.bounds[0]<1050 else LineString([(1070,1074),(1075,1070),(1082,1065)])
    c=line.coords
    below=Polygon(list(c)+[(c[-1][0],1090),(c[0][0],1090)])
    ext=ext.difference(below)
    if ext.geom_type!='Polygon': ext=max(ext.geoms,key=lambda g:g.area)
def simp(p,t):
    r=[R(q) for q in p.simplify(t).exterior.coords]
    o=[r[0]]
    for q in r[1:]:
        if q!=o[-1]: o.append(q)
    return Polygon(o).buffer(0)
floor=simp(ext,1.0); isl=simp(island,1.0)
pool=Polygon([(1113,650),(1118,650),(1132,653),(1135,656),(1136,660),(1143,670),(1138,675),(1135,681),(1129,685),(1123,683),(1112,668)])
shore=[(1117,650),(1117,656),(1122,664),(1120,672),(1120,679),(1123,683),(1129,685)]
poolp=Polygon(shore+[(1135,681),(1138,675),(1143,670),(1136,660),(1135,656),(1132,653)])
rim=unary_union([floor.difference(poolp),poolp.buffer(0.01)]).buffer(0)
if rim.geom_type!='Polygon': rim=max(rim.geoms,key=lambda g:g.area)
flo=floor.difference(poolp)
if flo.geom_type!='Polygon': flo=max(flo.geoms,key=lambda g:g.area)
rimI=[R(q) for q in rim.simplify(0.4).exterior.coords]
rimI=[q for i,q in enumerate(rimI) if i==0 or q!=rimI[i-1]]
rimP=Polygon(rimI)
CUT={'736':((736,960),'h'),'833':((832,1120),'v'),'928':((928,1344),'h'),'1086':((1088,1248),'v'),'1184':((1184,1024),'h')}
def oncut(a,b):
    for (c,d) in CUT.values():
        k=1 if d=='h' else 0; o=1-k
        if abs(a[k]-c[k])<=1 and abs(b[k]-c[k])<=1 and abs(a[o]-c[o])<10 and abs(b[o]-c[o])<10: return True
    return False
# walls: the rim without the cuts
segs=[(rimI[i],rimI[i+1]) for i in range(len(rimI)-1)]
start=next(i for i,s in enumerate(segs) if oncut(*s))
segs=segs[start:]+segs[:start]
walls=[];cur=[];ends=[]
for a,b in segs:
    if oncut(a,b):
        ends.append((a,b))
        if cur: walls.append(cur); cur=[]
    else:
        if not cur: cur=[a]
        cur.append(b)
if cur: walls.append(cur)
print('cuts',ends)
out=[]
G={}
def add(area,xml): G.setdefault(area,[]).append(xml)
def d(pts,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
def ring(p):
    r=[R(q) for q in p.exterior.coords][:-1]; return d(r,True)
n=[0]
LED=[]
def wall(area,pts,cls='rm-s-wall',layer='walls',kind='wall',extra='',close=False):
    if kind=='ledge' and layer=='walls' and not close and extra=='' and area!='rim': LED.append((area,pts)); return
    n[0]+=1
    add(area,f'<path id="{kind}-{n[0]}" class="{cls}" data-layer="{layer}"{extra.rstrip()} d="{d(pts,close)}"/>')
mound=[(1117,915),(1123,915),(1130,922),(1130,931),(1127,935),(1120,938),(1111,938),(1108,935),(1108,931),(1113,925),(1114,918)]
trees=[(918,895),(1153,897),(1139,963),(1023,974),(1086,1020),(955,1217)]
def trunk(c):
    x,y=c; return [(x-1,y-4),(x+2,y-3),(x+4,y),(x+3,y+3),(x,y+4),(x-3,y+2),(x-4,y-1)]
fr=[R(q) for q in flo.simplify(0.3).exterior.coords][:-1]
sub=[d(fr,True),d([R(q) for q in isl.exterior.coords][:-1],True),d(mound,True)]+[d(trunk(t),True) for t in trees]
add('floor',f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(sub)}"/>')
for w in walls: wall('rim',w)
wall('rim',[R(q) for q in isl.exterior.coords][:-1],close=True)
wall('rim',shore,kind='ledge')
wall('north-yard',mound,close=True)
for t in trees: wall('south-yard' if t[1]>1150 else 'north-yard',trunk(t),close=True)
# corner tile, as it lies in a north-east corner
E1=[(-15,-20),(-14,-6),(-13,0),(-5,12),(-2,13),(25,13)]
E2=[(-19,-20),(-20,-8),(-23,-1),(-25,0)]
E3=[(-25,0),(-19,3),(-18,14),(-16,18),(-13,19),(1,20)]
E4=[(1,20),(25,19)]
PH=[(-24,-2),(-12,-2),(-12,-20),(-24,-20)]
PV=[(4,11),(4,22),(25,22),(25,11)]
rot={0:lambda x,y:(x,y),90:lambda x,y:(-y,x),180:lambda x,y:(-x,-y),270:lambda x,y:(y,-x)}
tiles=[((992,864),0),((1184,864),0),((1056,1184),0),((864,864),270),((1056,864),270),((928,1184),270),
 ((864,928),180),((928,992),180),((992,1056),180),((928,1248),180),((1184,992),90),((1120,1056),90),((1056,1248),90)]
rimP=rimP.difference(isl); rl=unary_union([LineString(rimI),isl.exterior])
def fit(pts,tol=1.5):
    # end on the rim: cut what lies past it, keep the part with the most in the floor
    g=LineString(pts).intersection(rimP)
    if g.geom_type!='LineString': g=max(g.geoms,key=lambda q:q.length)
    c=[R(q) for q in g.coords]
    for i in (0,-1):
        if Point(c[i]).distance(rl)<tol:
            c[i]=R(nearest_points(rl,Point(c[i]))[0].coords[0])
    return [q for i,q in enumerate(c) if i==0 or q!=c[i-1]]
planks=[]
for (c,a) in tiles:
    area='south-yard' if c[1]>1150 else 'north-yard'
    T=lambda L:[(c[0]+rot[a](*p)[0],c[1]+rot[a](*p)[1]) for p in L]
    for E in (E1,E2,E3,E4): wall(area,fit(T(E)),kind='ledge')
    for P in (PH,PV):
        # the plank lies against the wall: one edge line, on the open side
        q=T(P); inner=q[:2]
        g=Polygon(q).intersection(rimP)
        if g.geom_type!='Polygon': g=min(g.geoms,key=lambda k:k.distance(LineString(inner)))
        q=[R(k) for k in g.simplify(0.5).exterior.coords][:-1]; planks.append(q)
        add(area,f'<path id="floor-{10+len(planks)}" class="rm-f-floor_built" data-layer="floor-L1" d="{d(q,True)}"/>')
        wall(area,[R(k) for k in T([(-25,0),(-22,-2),(-13,-2)] if P is PH else [(4,13),(4,20),(1,20)])],cls='rm-s-wall_built')
N=[
 [(884,863),(897,864),(906,863),(919,872),(924,872),(933,868)],
 [(940,874),(947,873),(952,870),(957,864),(967,864)],
 [(993,884),(992,909),(989,916),(986,926),(987,930),(991,934),(1000,934),(1009,927),(1039,928),(1044,931),(1053,934),(1058,934),(1062,930),(1062,920),(1055,912),(1056,889)],
 [(1076,863),(1089,864),(1098,863),(1111,872),(1116,872),(1125,868)],
 [(1132,874),(1139,873),(1144,870),(1149,864),(1159,864)],
 [(1185,884),(1184,906),(1183,915),(1188,928),(1184,950),(1184,967)],
 [(1164,993),(1139,993),(1133,990),(1127,989),(1123,986),(1118,986),(1114,991),(1114,1001),(1121,1008),(1120,1031)],
 [(1100,1057),(1079,1057),(1066,1048),(1059,1048),(1054,1050)],
 [(1044,1046),(1037,1046),(1033,1048),(1027,1056),(1017,1056)],
 [(991,1036),(992,1011),(998,994),(994,987),(990,986),(983,986),(976,993),(953,992)],
 [(927,972),(927,952),(929,943),(934,932),(934,929),(930,923),(926,922),(918,922),(912,929),(889,928)],
 [(863,908),(863,898),(864,889)],
 [(941,918),(947,925),(947,928),(943,935),(938,942),(934,951),(927,959)],
 [(1005,982),(1011,989),(1011,992),(1007,999),(1002,1004),(998,1015),(992,1022)],
 [(992,898),(987,907),(984,911),(982,917),(976,925),(973,930),(978,937)],
 [(1026,927),(1034,932),(1045,938),(1049,943),(1057,947),(1062,944),(1066,941)],
 [(1112,978),(1117,972),(1127,977),(1131,982),(1138,984),(1149,993)],
 [(1117,908),(1108,903),(1100,905),(1095,911),(1098,918),(1098,925),(1095,939),(1096,948),(1100,950),(1105,948)],
]
S=[
 [(948,1183),(961,1184),(970,1183),(983,1192),(988,1192),(997,1188)],
 [(1004,1195),(1011,1194),(1016,1190),(1021,1184),(1031,1184)],
 [(1057,1204),(1056,1223)],
 [(1036,1249),(1008,1249),(1002,1254)],
 [(953,1248),(969,1249),(973,1252),(982,1255)],
 [(927,1228),(928,1209)],
]
for L in N: wall('north-yard',L,kind='ledge')
wall('north-yard',[(1104,915),(1108,909),(1127,908),(1135,915),(1141,924),(1140,931),(1132,943),(1126,948),(1103,948),(1098,940),(1103,925)],kind='ledge',close=True)
for L in S: wall('south-yard',fit(L,5),kind='ledge')
B1=[(928,944),(964,944),(969,939),(976,939),(987,928),(992,933),(981,944),(981,951),(976,956),(969,956),(964,951),(927,951)]
B2=[(1062,930),(1087,955),(1091,955),(1094,958),(1094,962),(1119,987),(1114,992),(1088,966),(1076,978),(1076,983),(1072,987),(1065,987),(1061,983),(1061,977),(1065,973),(1071,973),(1083,961),(1057,935)]
for i,B in enumerate((B1,B2)):
    add('bridges',f'<path id="floor-{i+2}" class="rm-f-floor_built" data-layer="floor-L1" d="{d(B,True)}"/>')
for L in (B1[0:5],B1[5:],B2[0:6],B2[6:]): wall('bridges',L,cls='rm-s-wall_built')
over=unary_union([Polygon(q) for q in planks]+[Polygon(B1),Polygon(B2)])
def parts(g):
    return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='LineString']
for area,pts in LED:
    L=LineString(pts)
    for lay,g in (('walls',L.difference(over)),('walls-hidden',L.intersection(over))):
        for p in parts(g):
            c=[R(q) for q in p.coords]; c=[q for i,q in enumerate(c) if i==0 or q!=c[i-1]]
            if len(c)>1 and p.length>(1.5 if lay=='walls-hidden' else 3.3): wall(area,c,kind='ledge',layer=lay,extra=' ')
# floor past the passages
D={'736':(0,40),'833':(-40,0),'928':(0,40),'1086':(40,0),'1184':(0,40)}
for a,b in ends:
    m=((a[0]+b[0])/2,(a[1]+b[1])/2)
    k=min(CUT,key=lambda k:Point(CUT[k][0]).distance(Point(m)))
    dx,dy=D[k]
    q=[a,b,(b[0]+dx,b[1]+dy),(a[0]+dx,a[1]+dy)]
    if Point(a).distance(Point(b))<5: print('short cut',a,b); continue
    add('passages',f'<path id="floor-{40+list(CUT).index(k)}" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="{d(q,True)}"/>')
src=open('drawing.svg').read()
names={'floor':'Floor','rim':'Caves and outer walls','north-yard':'North yard','south-yard':'South yard','bridges':'Wooden bridges','passages':'Passages'}
body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(G[k])+'\n</g>\n' for k in names)
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))
print('points in rim',len(rimI),'walls',len(walls))
