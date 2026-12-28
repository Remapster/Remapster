import json,math,re
from shapely.geometry import shape,Polygon,LineString,Point,MultiLineString
from shapely.ops import linemerge,unary_union
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
base=open('scratch/base.svg').read()
g=json.load(open('walkable.geojson'))['features']
shores={ # tip to tip
'north':P('954,948 964,943 974,941 985,943 1002,943 1011,939 1021,935 1031,938 1042,938 1053,935 1062,937 1072,940 1084,943 1094,948'),
'east':P('1196,1050 1203,1062 1206,1074 1210,1087 1206,1097 1206,1110 1210,1120 1206,1130 1206,1142 1210,1152 1206,1162 1203,1176 1196,1190'),
'west':P('820,1082 813,1092 810,1104 806,1116 810,1128 810,1144 806,1152 810,1162 810,1176 806,1185 810,1199 813,1212 820,1222'),
'southA':P('986,1324 995,1330 1008,1334 1018,1337 1024,1337 1034,1335 1049,1335 1056,1337 1062,1337 1072,1334 1085,1330 1094,1324'),
'southB':P('986,1364 995,1358 1008,1354 1018,1351 1024,1351 1034,1353 1049,1353 1056,1351 1062,1351 1072,1354 1084,1357 1094,1364')}
TOL=1.5
def ring(r,sh):
    c=list(r.simplify(TOL).coords)[:-1]
    for s in sh:
        i=min(range(len(c)),key=lambda i:math.dist(c[i],s[0])); c=c[i:]+c[:i]
        j=min(range(len(c)),key=lambda i:math.dist(c[i],s[-1]))
        # which side is the water: the arc closer to the shore's middle
        m=s[len(s)//2]
        d1=min((math.dist(p,m) for p in c[1:j]),default=1e9); d2=min((math.dist(p,m) for p in c[j+1:]),default=1e9)
        if d1<d2: land=c[j:]+c[:1]; new=land[1:-1]; land=[s[-1]]+[p for p in new if math.dist(p,s[-1])>3 and math.dist(p,s[0])>3]+[s[0]]; c=land[:-1]+[tuple(p) for p in s[:-1]]
        else: new=c[1:j]; land=[s[0]]+[p for p in new if math.dist(p,s[0])>3 and math.dist(p,s[-1])>3]+[s[-1]]; c=land[:-1]+[tuple(p) for p in s[::-1][:-1]]
    return [(round(x),round(y)) for x,y in c]
F0=shape(g[0]['geometry']);F1=shape(g[1]['geometry'])
hole=[(round(x),round(y)) for x,y in LineString(F0.interiors[0].coords).simplify(TOL).coords]
S=Polygon(ring(F0.exterior,[shores[k] for k in('north','east','southA','west')]),[hole])
B=Polygon(ring(F1.exterior,[shores['southB']]))
print('valid',S.is_valid,B.is_valid,'area lost/gained',S.area-F0.area,B.area-F1.area)
Tc=[(1072,1008),(976,1008),(1072,1296),(1008,1296),(912,1200),(912,1264),(1168,1168),(1136,1200),(1136,1232),(1040,1232),(1136,1040),(1168,1072),(1136,1264),(1008,1264),(912,1040),(848,1200),(912,1136)]
H=5; tun=[];rest=S
for c in Tc:
    best=None
    for a in range(0,180,5):
        u=(math.cos(math.radians(a)),math.sin(math.radians(a)));n=(-u[1],u[0])
        q=Polygon([(c[0]+s*H*u[0]+t*60*n[0],c[1]+s*H*u[1]+t*60*n[1]) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))])
        t=S.intersection(q); t=min(getattr(t,'geoms',[t]),key=lambda z:z.distance(Point(c)))
        ms=[t.boundary.intersection(LineString([q.exterior.coords[i],q.exterior.coords[i+1]]).buffer(.01)).length for i in(1,3)]
        if best is None or max(ms)<best[0]: best=(max(ms),a,t,ms)
    t=best[2]; a=math.radians(best[1]);u=(math.cos(a),math.sin(a))
    pp=[((round(x),round(y)),abs(abs((x-c[0])*u[0]+(y-c[1])*u[1])-H)<.05) for x,y in t.exterior.coords[:-1]]
    ends=[p for p,e in pp if e]; pp=[p for p,e in pp if e or min(math.dist(p,q) for q in ends)>2.3]
    t=Polygon(list(dict.fromkeys(pp))); print(c,best[1],[round(m,1) for m in best[3]],list(t.exterior.coords)[:-1])
    a=math.radians(best[1]);u=(math.cos(a),math.sin(a))
    tun.append((c,t,u)); rest=rest.difference(best[2].buffer(.02))
pieces=sorted([p for p in rest.geoms if p.area>20],key=lambda p:-p.area)
tv=[p for _,t,_ in tun for p in t.exterior.coords]
def R(co):
    o=[]
    for x,y in co:
        q=min(tv,key=lambda p:math.dist(p,(x,y)))
        q=q if math.dist(q,(x,y))<2.4 else (round(x),round(y))
        q=(int(q[0]),int(q[1]))
        if not o or o[-1]!=q: o.append(q)
    return o
names=[('north-beach','North Beach',(1024,970)),('west-beach','West Beach',(828,1150)),('east-beach','East Beach',(1185,1120)),('south-beach','South Beach',(1040,1312)),('west-clearing','West Clearing',(880,1230)),
('north-west-clearing','North-west Clearing',(945,1024)),('upper-west-clearing','Upper West Clearing',(895,1090)),('inner-west-clearing','Inner West Clearing',(930,1165)),('south-west-clearing','South-west Clearing',(960,1280)),
('inner-south-clearing','Inner South Clearing',(1024,1250)),('inner-clearing','Inner Clearing',(1056,1200)),('north-east-clearing','North-east Clearing',(1105,1024)),('upper-east-clearing','Upper East Clearing',(1152,1056)),
('lower-east-clearing','Lower East Clearing',(1152,1184)),('east-notch-clearing','East Notch Clearing',(1122,1215)),('far-east-clearing','Far East Clearing',(1150,1246)),('south-east-clearing','South-east Clearing',(1105,1280))]
G={}
def add(a,n,x): G.setdefault(a,[n,[]])[1].append(x)
d=lambda c,z=False:'M'+' L'.join('%d,%d'%(x,y) for x,y in (c[:-1] if z else c))+(' Z' if z else '')
tr={m[0]:LineString(P(m[1].replace('M','').replace('L','').replace('Z',''))) for m in re.findall(r'id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read())}
used=set();cnt={'floor':0,'wall':0}
def nid(k): cnt[k]+=1; return '%s-%d'%(k,cnt[k])
def wall(a,n,c,cls='rm-s-wall'):
    L=LineString(c);b=L.buffer(3);best=None
    for k,t in tr.items():
        if k not in used and t.length>12 and t.intersection(b).length>.75*t.length and (best is None or t.length>best[0]): best=(t.length,k)
    if best: used.add(best[1]); i=best[1]
    else: i=nid('wall')
    add(a,n,'<path id="%s" class="%s" data-layer="walls" d="%s"/>'%(i,cls,d(c,c[0]==c[-1])))
sh_e={k:{frozenset((a,b)) for a,b in zip(s,s[1:])} for k,s in shores.items()}
allsh=set().union(*sh_e.values())
mouth=set()
for c,t,u in tun:
    co=[(int(x),int(y)) for x,y in t.exterior.coords]
    pr=lambda p:(p[0]-c[0])*u[0]+(p[1]-c[1])*u[1]
    ed=list(zip(co,co[1:])); mo=[e for e in ed if min(abs(pr(e[0])),abs(pr(e[1])))>H-1.2 and pr(e[0])*pr(e[1])>0]
    if len(mo)!=2: print('MOUTHS?',c,mo)
    mouth|={frozenset(e) for e in mo}
    add('tunnels','Tunnels','<path id="%s" class="rm-f-paper" data-layer="floor-L0" d="%s"/>'%(nid('floor'),d(co,True)))
    s=linemerge([LineString(e) for e in ed if e not in mo])
    for l in getattr(s,'geoms',[s]): add('tunnels','Tunnels','<path id="%s" class="rm-s-trail" data-layer="walls" d="%s"/>'%(nid('wall'),d([(int(x),int(y)) for x,y in l.coords])))
for p in pieces+[B]:
    if p is B: a,n='south-islet','South Islet'
    else:
        a,n,q=min(names,key=lambda z:p.distance(Point(z[2]))); 
        if not p.contains(Point(q)): print('NAME?',a,p.centroid)
    if p.interiors: print('INTERIOR',a)
    co=R(p.exterior.coords)
    add(a,n,'<path id="%s" class="rm-f-floor_field" data-layer="floor-L0" d="%s"/>'%(nid('floor'),d(co,True)))
    s=[LineString(e) for e in zip(co,co[1:]) if frozenset(e) not in mouth and frozenset(e) not in allsh]
    s=linemerge(s) if len(s)>1 else s[0]
    for l in getattr(s,'geoms',[s]): wall(a,n,[(int(x),int(y)) for x,y in l.coords])
def line(a,n,c,cls='rm-s-wall'): add(a,n,'<path id="%s" class="%s" data-layer="walls" d="%s"/>'%(nid('wall'),cls,d(c,c[0]==c[-1])))
s=shores['north']; line('north-beach','',s[:4]); line('north-beach','',s[4:])
line('west-beach','',shores['west']);line('east-beach','',shores['east'])
line('south-beach','',shores['southA'],'rm-s-water_edge');line('south-islet','',shores['southB'],'rm-s-water_edge')
j=P('985,943 990,938 990,921 994,921 994,915 1001,915 1001,926 996,926 996,938 1002,943')
add('jetty','Jetty','<path id="%s" class="rm-f-floor_built" data-layer="floor-L1" d="%s"/>'%(nid('floor'),d(j+[j[0]],True)))
line('jetty','Jetty',j,'rm-s-wall_built')
exec(open('scratch/coastlines.py').read())
for c in coast: line('coast','Coast',P(c))
for c in isles: line('isles','Isles',P(c))
o=''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(k,v[0],'\n'.join(v[1])) for k,v in G.items())
open('out/drawing.svg','w').write(base.replace('</svg>',o+'</svg>'))
print(cnt,len(used),'traced ids')
