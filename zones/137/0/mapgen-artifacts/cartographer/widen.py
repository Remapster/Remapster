import re,sys,math
from shapely.geometry import Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,linemerge,substring
import shapely
src=__import__('subprocess').check_output(['git','show','a3fb37f:drawing.svg'],text=True)
t=src
def d(i): return re.search(r'id="%s"[^>]* d="([^"]*)"'%i,t).group(1)
def pts(s): return [tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',s)]
def P(i): return Polygon(pts(d(i))).buffer(0)
def setd(i,s):
    global t
    t=re.sub(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+s,t)
def rm(i):
    global t
    t,n=re.subn(r'<path id="%s"[^\n]*\n'%i,'',t); assert n==1,i
def fmt(c,closed): 
    c=[(round(x),round(y)) for x,y in c]
    if closed and c[0]==c[-1]: c=c[:-1]
    o=[c[0]]
    for q in c[1:]:
        if q!=o[-1]: o.append(q)
    return 'M'+' L'.join('%d,%d'%q for q in o)+(' Z' if closed else '')
def rnd(g): 
    g=Polygon([(round(x),round(y)) for x,y in g.exterior.coords]).buffer(0)
    return max(g.geoms,key=lambda q:q.area) if g.geom_type!='Polygon' else g
def tube(cl,n):
    L=cl.length; o=[]; T=16
    for k in range(int(L)+1):
        e=min(k if n not in(52,61) else 99, L-k)
        o.append(cl.interpolate(k).buffer(min(6.3,1.5+4.8*e/T)))
    return unary_union([unary_union([o[i],o[i+1]]).convex_hull for i in range(len(o)-1)])
old={n:P('wall-%d'%n) for n in range(50,63)}
new={}
for n in list(range(52,61))+[61,62]:
    g=old[n]; x0,y0,x1,y1=g.bounds; m=[]
    y=y0+.5
    while y<y1:
        c=g.intersection(LineString([(0,y),(2000,y)]))
        if not c.is_empty: m.append(((c.bounds[0]+c.bounds[2])/2,y))
        y+=1
    k=3; m=[(sum(q[0] for q in m[max(0,i-k):i+k+1])/len(m[max(0,i-k):i+k+1]),m[i][1]) for i in range(len(m))]
    cl=LineString(m); a=0 if n in(52,61) else 6
    tb=tube(cl,n)
    tb=tb.intersection(shapely.box(0,y0-(9 if n in(52,61) else 0),2000,y1))
    w=unary_union([g,tb])
    # soften hooks, simplify
    w=w.buffer(-1.2).buffer(1.2); w=max(w.geoms,key=lambda q:q.area) if w.geom_type!='Polygon' else w
    w=unary_union([w,tb])
    new[n]=rnd(Polygon(w.exterior).simplify(.9))
new[50]=old[50]
p=pts(d('wall-51')); p=[(550,950)]+[q for q in p if q not in((543,952),(548,952),(549,948))]; new[51]=Polygon(p)
F=[Polygon(pts(s)) for s in re.split(r'(?=M)',d('floor-1')) if s.strip()]
# subpath 0 the outer ring, the rest holes
holes=[h for h in F[1:] if h.bounds[0]>705]
FF=F[0]; 
fill=unary_union([FF]+[old[n] for n in old]+[Polygon([(542,947),(551,947),(551,956),(542,956)])]).buffer(.6,join_style=2).buffer(-.6,join_style=2)
fill=Polygon(max(fill.geoms,key=lambda q:q.area).exterior if fill.geom_type!='Polygon' else fill.exterior)
# keep the ground's own vertices
allp=unary_union(list(new.values()))
G=fill.difference(allp)
G=max(G.geoms,key=lambda q:q.area) if G.geom_type!='Polygon' else G
ring=[(round(x),round(y)) for x,y in G.exterior.coords]
own=set(pts(d('floor-1')))
def ins(n,q):
    c=list(new[n].exterior.coords)[:-1]
    if q in [(int(a),int(b)) for a,b in c]: return
    b=min(range(len(c)),key=lambda i:LineString([c[i],c[(i+1)%len(c)]]).distance(Point(q)))
    c.insert(b+1,q); new[n]=Polygon(c)
# shared junctions: where an outline wall meets a pit
W={'wall-%d'%i:pts(d('wall-%d'%i)) for i in(13,14,16,17,19,20,23,33,35)}
keepL={}
for i,q in W.items():
    l=LineString(q); r=l.difference(unary_union([new[n].buffer(.7) for n in new if n not in(50,51)]))
    parts=[g for g in (r.geoms if hasattr(r,'geoms') else [r]) if g.length>3]
    print(i,[round(g.length) for g in parts],round(l.length)); 
    assert parts,i
    pc=[]
    for g in parts:
        c=[(round(a),round(b)) for a,b in g.coords]
        for e in(0,-1):
            n=min(new,key=lambda n:new[n].distance(Point(c[e])))
            if new[n].distance(Point(c[e]))<2 and c[e] not in ((550,891),(549,998),(568,896),(568,993)): ins(n,c[e]); print('  join',i,c[e],n)
        pc.append(c)
    keepL[i]=pc
# south-east crevice (F003): west side exactly on wall-23
new[93]=Polygon([(693,1043),(704,1052),(704,1060),(700,1067),(699,1072),(687,1072),(688,1061),(691,1058),(692,1053),(687,1043)])
allp=unary_union([new[n] for n in new])
G=fill.difference(unary_union([new[n] for n in new if n!=93]))
parts=list(G.geoms) if hasattr(G,'geoms') else [G]; parts.sort(key=lambda q:-q.area); print('floor parts',[round(q.area,1) for q in parts])
G=parts[0]
def cl(r):
    c=[(round(x),round(y)) for x,y in r.coords]; return c
sub=[cl(G.exterior)]+[cl(h) for h in G.interiors if Polygon(h).area>9]+[[*h.exterior.coords] for h in holes]
setd('floor-1',' '.join(fmt(s,True) for s in sub))
for n in range(51,63): setd('wall-%d'%n,fmt(new[n].exterior.coords,True))
for i in ['wall-%d'%k for k in(15,18,21,22,24,25,26,27,29,30,31,32,34)]+['wall-tdb616.1']: rm(i)
for i,pc in keepL.items():
    if i=='wall-23': continue
    assert len(pc)==1,(i,pc); setd(i,fmt(pc[0],False))
q=pts(d('wall-23')); s=keepL['wall-23'][0]; print('w23 start',q[:3],s[:3]); 
setd('wall-23',fmt(s,False)) 
def add(after,l):
    global t
    t=re.sub(r'(<path id="%s"[^\n]*\n)'%after,lambda m:m.group(1)+l+'\n',t)
add('wall-62','<path id="wall-93a" class="rm-s-wall" data-layer="walls" data-pit="1" d="%s"/>'.replace('wall-93a','wall-94')%fmt(new[93].exterior.coords,True))
add('ledge-t03a73','<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="M1168,1074 L1178,1075 L1190,1078"/>')
r82=[(753,1021),(755,1015),(761,1011),(774,1016),(779,1022),(782,1036),(775,1046),(760,1048),(757,1066),(745,1075),(736,1079),(726,1077),(717,1066),(713,1058),(714,1050),(724,1042),(741,1045),(750,1036)]
setd('wall-82',fmt(r82,True))
lo=[(849,1095),(858,1109),(866,1110),(875,1120),(872,1132),(878,1141),(875,1150),(878,1163),(871,1174),(848,1172),(830,1175),(811,1162),(809,1153)]
up=[(809,1087),(811,1080),(822,1075),(844,1077),(853,1076)]
setd('wall-83',fmt(lo,False))
add('wall-83','<path id="wall-95" class="rm-s-wall" data-layer="walls" data-unreached="1" d="%s"/>'%fmt(up,False))
setd('wall-74',d('wall-74').replace('M1146,689','M1150,692')); setd('wall-85',d('wall-85').replace('L1124,1261','L1120,1258'))
w=LineString(pts(d('wall-23')))
print('82 clear',w.distance(LineString(r82)),'83 low',w.distance(LineString(lo)),'up',w.distance(Point(853,1076)),w.distance(LineString(up[:4])))
assert 'id="wall-94"' not in src and 'id="ledge-1"' not in src and 'id="wall-95"' not in src
ks=sorted(new)
print('gaps',[(a,b,round(new[a].distance(new[b]),1),round((old[a].distance(old[b]) if a in old and b in old else -1),1)) for a in ks for b in ks if a<b and new[a].distance(new[b])<14])
for n in ks:
    m=new[n].buffer(-5.4); print(n,new[n].is_valid,[round(v) for v in new[n].bounds],len(new[n].exterior.coords),'core',m.geom_type,round(m.area))
lo60=max(new[60].exterior.coords,key=lambda q:q[1]); hi57=min(new[57].exterior.coords,key=lambda q:(q[1],abs(q[0]-lo60[0]))); print('neck',lo60,hi57)
add('wall-60','<path id="ledge-2" class="rm-s-wall" data-layer="walls" d="%s"/>'%fmt([lo60,hi57],False))
open('out/drawing.svg','w').write(t)
