import json,re,numpy as np,contourpy,math
from PIL import Image
from scipy import ndimage as N
from shapely.geometry import *
from shapely.ops import unary_union,linemerge,substring
from shapely import affinity
S=2
def load(t):
    s=json.load(open(f"heightmap.{t}.json"));lo,hi=s["height"]["min"],s["height"]["max"]
    im=np.array(Image.open(f"heightmap.{t}.webp"));return lo+im[...,0]/255*(hi-lo),im[...,3]>0,s
hs,as_,ss=load("surface");hb,ab,_=load("burrows")
def poly(mask,sig=1.0):
    f=N.gaussian_filter(mask.astype(float),sig)
    g=contourpy.contour_generator(z=f,fill_type="OuterOffset").filled(0.5,9)
    out=[]
    for p,o in zip(*g):
        r=[(p[a:b]+.5)/S for a,b in zip(o[:-1],o[1:])]
        out.append(Polygon(r[0],r[1:]).buffer(0))
    return unary_union(out)
def parts(g): return [q for q in getattr(g,"geoms",[g]) if not q.is_empty]
# bridges: axis ends beyond both banks, half width
BR={"b1":((742.5,1040),(742.5,1064),0),}
# --- plateau outer edge
from PIL import ImageDraw
rock=Image.new("L",(4096,4096));d=ImageDraw.Draw(rock)
for n in ss["notfloor"]:
    for i,r in enumerate(n["px"] if isinstance(n["px"][0][0],list) else [n["px"]]):
        p=Polygon(r)
        if i==0 and p.area<1200: d.polygon([(x*S,y*S) for x,y in r],fill=1)
rock=np.array(rock)>0
rock=N.binary_dilation(rock,iterations=3)
hill=as_&(N.gaussian_filter(hs,1)>4.6)&~rock
hill|=~as_
hill=N.binary_closing(np.pad(hill,20,constant_values=True),iterations=5)[20:-20,20:-20]
hill=N.binary_opening(hill,iterations=4)
l,n=N.label(hill);c=np.bincount(l.ravel());hill=np.isin(l,[i for i in range(1,n+1) if c[i]>20000])
ground=max(parts(poly(~hill,1.5)),key=lambda q:q.area)
ground=Polygon(ground.exterior,[r for r in ground.interiors if Polygon(r).area>2000])
# --- mud
mud=as_&(N.gaussian_filter(hs,1)<1.1)
bars=[(733,1044,752,1060),(1181,917,1200,933),(1436,918,1457,934),(1242,986,1258,1012),(1370,986,1386,1012),(680,1226,704,1262),(889,1110,904,1192),(790,1225,876,1282)]
bm=np.zeros_like(mud)
for x0,y0,x1,y1 in bars: bm[y0*S:y1*S,x0*S:x1*S]=1
mud|=bm&N.binary_dilation(ab&(hb<0.6),iterations=2)
mud=N.binary_opening(N.binary_closing(mud,iterations=7),iterations=6)
M=[q for q in parts(poly(mud,1.2)) if q.area>1500]
M=[Polygon(q.exterior,[r for r in q.interiors if Polygon(r).area>45]) for q in M]
def rnd(g,tol):
    def ring(r):
        q=[(round(x),round(y)) for x,y in LinearRing(r).simplify(tol).coords]
        o=[q[0]]
        for a in q[1:]:
            if a!=o[-1]: o.append(a)
        return o
    return Polygon(ring(g.exterior),[ring(r) for r in g.interiors if len(ring(r))>3]).buffer(0)
M=[rnd(q,1.2) for q in M];G=rnd(ground,1.0)
print("mud",[(round(q.area),[round(v) for v in q.bounds],len(q.interiors)) for q in M]);print("ground",G.bounds,len(G.exterior.coords),[Polygon(r).bounds for r in G.interiors])
# --- cut west
W=614;W2=574
MU=unary_union(M);land=G.difference(MU)
inn=box(W,0,2048,2048);west=box(W2,600,W,1100)
# --- rooms
R={"_430":(708,956),"_431":(772,772),"_432":(836,892),"_433":(1020,772),"_434":(708,1156),"_435":(644,1404),"_436":(764,1404),"_437":(1020,1340),"_438":(1020,1092),"_439":(1084,1156),"_43a":(1156,836),"_43b":(1156,1084),"_43c":(1220,708),"_43d":(1340,708),"_43e":(1312,892),"_43f":(1312,1096)}
D={"_430":(726,938),"_431":(790,790),"_432":(854,874),"_433":(1002,790),"_434":(726,1174),"_435":(662,1386),"_436":(746,1386),"_437":(1002,1322),"_438":(1002,1110),"_439":(1066,1174),"_43a":(1174,854),"_43b":(1174,1066),"_43c":(1238,726),"_43d":(1322,726),"_43e":(1312,914),"_43f":(1312,1070)}
rooms={}
for k,(cx,cy) in R.items():
    dx,dy=D[k][0]-cx,D[k][1]-cy
    if dx and dy:
        sx,sy=(1 if dx>0 else -1),(1 if dy>0 else -1)
        octa=[(9,4),(9,-4),(4,-9),(-4,-9),(-9,-4),(-9,4),(-4,9),(4,9)];u=(1,1)
    else:
        sx,sy=1,(1 if dy>0 else -1);e=7 if k=="_43e" else 9;f=3
        octa=[(3,e),(f+1,e),(e,4),(e,-4),(4,-e),(-4,-e),(-e,4-8),(-e,4),(-f-1,e),(-3,e)];u=(0,1)
    pt=lambda p,t:(cx+sx*(p[0]+u[0]*t),cy+sy*(p[1]+u[1]*t))
    def ray(p):
        l=LineString([pt(p,0),pt(p,40)]);h=l.intersection(MU.boundary)
        q=min(parts(h),key=lambda q:q.distance(Point(pt(p,0))));return (round(q.x),round(q.y))
    rooms[k]=[ray(octa[0])]+[pt(p,0) for p in octa]+[ray(octa[-1])]
# --- stairs: outer side, inner side (from the mud up to the end), way past
ST=[([(725,977),(725,970),(732,956),(743,950),(751,948),(765,948),(771,952),(783,963),(785,970),(785,975)],[(738,977),(738,970),(744,964),(757,961),(761,962),(766,967),(771,970),(773,975)],(0,32)),
([(981,879),(981,886),(988,900),(999,906),(1009,908),(1021,908),(1038,894),(1041,886),(1041,881)],[(994,880),(995,887),(1001,893),(1007,895),(1014,895),(1022,889),(1027,886),(1029,881)],(0,-32)),
([(1387,785),(1387,778),(1380,764),(1369,758),(1359,756),(1347,756),(1330,770),(1327,778),(1327,783)],[(1374,784),(1373,777),(1367,771),(1361,769),(1354,769),(1346,775),(1341,778),(1339,783)],(0,32)),
([(1455,1067),(1462,1067),(1476,1060),(1482,1049),(1484,1039),(1484,1027),(1470,1010),(1462,1007),(1457,1007)],[(1456,1054),(1463,1053),(1469,1047),(1471,1042),(1471,1034),(1465,1026),(1462,1021),(1457,1018)],(-32,6))]
def quad(a,b,w): # bar from a to b, width w
    return LineString([a,b]).buffer(w/2,cap_style=2)
BR=[quad((733,1052.5),(753,1052.5),7),quad((1178,924.5),(1203,924.5),7),quad((1434,925.5),(1459,925.5),7),quad((1250,986),(1250,1012),6),quad((1378,986),(1378,1012),6),quad((697,1225),(688,1265),6),quad((896.5,1106),(896.5,1196),7),quad((784,1282),(882,1228.2),7)]
bars=[]
for b in BR:
    c=b.intersection(MU.buffer(1.5,join_style=2));c=max(parts(c),key=lambda q:q.area);c=c.minimum_rotated_rectangle
    bars.append(Polygon([(round(x),round(y)) for x,y in c.exterior.coords]))
    print("bridge",list(bars[-1].exterior.coords)[:4])
barU=unary_union(bars)
rings=[LineString(r.coords) for q in M for r in [q.exterior,*q.interiors]]
def rot(l,cut): # start a closed ring inside an opening, so no seam is left
    if l.coords[0]!=l.coords[-1]:return l
    for i,c in enumerate(l.coords):
        if Point(c).within(cut): return LineString(list(l.coords[i:])+list(l.coords[1:i+1]))
    return l
stopen=[]
for o,i,_ in ST:
    ext=lambda l:(l[0][0]+(l[0][0]-l[1][0])*.0,l[0][1])
    stopen.append(Polygon([*o[:2],*i[:2][::-1]]).buffer(3.2,join_style=2))
walls=[];hidden=[]
half=unary_union([box(W,0,2048,2048),box(0,1030,2048,2048)])
roomopen=[]
for k,l in rooms.items():
    roomopen.append(Polygon([l[0],l[1],l[-2],l[-1]]).convex_hull)
def lines(g):
    g=linemerge(g) if g.geom_type=="MultiLineString" else g
    return [q for q in parts(g) if q.geom_type=="LineString" and q.length>1.5]
R2={}
for r in rings:
    w=r.intersection(half)
    for s in stopen: w=w.difference(s)
    for k,l in rooms.items():
        a,b=Point(l[0]),Point(l[-1])
        if max(r.distance(a),r.distance(b))<2.5:
            c=a.x+b.x,a.y+b.y;m=Point(c[0]/2,c[1]/2)
            w=w.difference(m.buffer(a.distance(b)/2+.4))
    hidden+=lines(w.intersection(barU)); walls+=lines(w.difference(barU))
outer=lines(LineString(G.exterior.coords).intersection(half))
def ir(l):
    o=[]
    for x,y in l.coords:
        p=(round(x),round(y))
        if not o or o[-1]!=p:o.append(p)
    return o
walls=[ir(l) for l in walls];hidden=[ir(l) for l in hidden]
hidden=[l for l in hidden if len(l)>1]
walls=[l for l in walls if len(l)>1]
ends=lambda:[p for l in walls if l[0]!=l[-1] for p in (l[0],l[-1])]
def near(p,lim):
    e=min(ends(),key=lambda q:math.dist(p,q));d=math.dist(p,e)
    if d>lim: print("far end",p,e,d);return p
    return e
rooms2={}
for k,l in rooms.items():
    rooms2[k]=[near(l[0],5)]+l[1:-1]+[near(l[-1],5)]
sides=[];stf=[];ctx=[]
for o,i,(vx,vy) in ST:
    o=[near(o[0],9)]+o[1:];i=[near(i[0],9)]+i[1:]
    sides+=[o,i];stf.append(o+i[::-1]);e=o[-1],i[-1]
    ctx.append([e[0],(e[0][0]+vx,e[0][1]+vy),(e[1][0]+vx,e[1][1]+vy),e[1]])
print("outer",len(outer),"walls",len(walls),"hidden",len(hidden))
def P(l,close=False):
    c=close or l[0]==l[-1]
    if l[0]==l[-1]:l=l[:-1]
    return "M"+" L".join(f"{int(x)},{int(y)}" for x,y in l)+("Z" if c else "")
def PP(g): return " ".join(P(ir(LineString(r.coords)),True) for q in parts(g) if q.geom_type=="Polygon" and q.area>4 for r in [q.exterior,*q.interiors])
n={"floor":0,"wall":0}
def el(kind,layer,cls,dd,extra=""):
    n[kind]+=1;return f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}"{extra} d="{dd}"/>'
F="rm-f-floor_field";g={}
import os
if os.environ.get("CUT"): land=land.difference(unary_union([Polygon(l) for l in ctx+(stf if os.environ["CUT"]=="2" else [])]))
g["plateau","Plateau"]=[el("floor","floor-L0",F,PP(land.intersection(half)))]+[el("wall","walls","rm-s-wall",P(ir(l))) for l in outer]
names=[("mud-north-west","Mud ways, north-west"),("mud-east","Mud ways, east"),("mud-south","Mud flats, south")]
for q,nm in zip(M,names):
    e=g[nm]=[el("floor","floor-L0",F,PP(q.intersection(half)))]
    for L,lay in((walls,"walls"),(hidden,"walls-hidden")):
        e+=[el("wall",lay,"rm-s-wall",P(l)) for l in L if LineString(l).distance(q)<3 and min(M,key=lambda z:z.distance(LineString(l).interpolate(.5,True))) is q]
g["bridges","Bridges"]=[]
for b in bars:
    c=ir(LineString(b.exterior.coords))[:4]
    if math.dist(c[0],c[1])<math.dist(c[1],c[2]): c=c[1:]+c[:1]
    g["bridges","Bridges"]+=[el("floor","floor-L1","rm-f-floor_built",P(c,True))]
    for e in(c[:2],c[2:]):
        e=[near(p,5) for p in e];g["bridges","Bridges"]+=[el("wall","walls","rm-s-wall_built",P(e))]
g["burrows","Burrows"]=[el("floor","interiors","rm-s-room",P(l)) for l in rooms2.values()]
g["stairs-down","Stairways to map 15"]=[el("floor","floor-L0","rm-f-paper",P(l,True)) for l in stf]+[el("wall","walls","rm-s-trail",P(l)) for l in sides]+[el("floor","context",F,P(l,True),' data-covered="yes"') for l in ctx]
nw=min((l for l in outer),key=lambda l:0)
oe=[p for l in outer for p in (ir(l)[0],ir(l)[-1]) if p[0]==W];print("hill ends",oe)
top=min(oe,key=lambda p:p[1]);bot=max(oe,key=lambda p:p[1])
band=Polygon([top,(W2,top[1]-14),(W2,bot[1]+10),bot])
mb=MU.intersection(band);pl=band.difference(MU)
g["way-to-pashhow","Way to Pashhow Marshlands"]=[el("floor","context",F,PP(q)) for q in [*parts(pl),*parts(mb)] if q.area>20]
for q in M:
    for l in lines(LineString(q.exterior.coords).intersection(band)): g["way-to-pashhow","Way to Pashhow Marshlands"].append(el("wall","walls","rm-s-wall",P(ir(l))))
t=open("drawing.svg").read();t=t[:t.index("</defs>")+7]
for (i,nm),e in g.items(): t+=f'\n<g id="{i}" data-name="{nm}">\n'+"\n".join(e)+"\n</g>"
open("out/drawing.svg","w").write(t+"\n</svg>\n")
