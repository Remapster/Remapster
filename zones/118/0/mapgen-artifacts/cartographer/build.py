import json,pickle,re,sys
import shapely
from shapely.geometry import shape,box,LineString,Point,Polygon,MultiLineString
from shapely.ops import unary_union,linemerge,substring
from lxml import etree
land,strip,sea=pickle.load(open('scratch/m.pkl','rb'))
d=json.load(open('walkable.geojson'))
W=unary_union([shape(x['geometry']).buffer(0) for x in d['features'] if x['properties']['piece'] not in(2,3,7)])
W=W.difference(Polygon([(700,660),(764,660),(764,727.5),(756,729),(700,729)]))   # the Shakrami cave
big=lambda g:max(getattr(g,'geoms',[g]),key=lambda p:p.area)
# narrow ways, a clear strip each
ways=[([(710,1191),(721,1197),(731,1207),(735,1215)],13),([(448,859),(474,861),(484,863),(498,848),(508,834)],13),
 ([(552,838),(562,851),(572,856)],13),([(808,746),(822,757),(834,770),(850,775)],13),([(888,762),(903,755),(918,742),(930,738)],13),
 ([(1008,771),(1030,777),(1040,789)],13),([(800,1053),(813,1047),(822,1026)],13),([(866,1026),(884,1040),(898,1058)],13),
 ([(1152,1106),(1150,1120),(1165,1131),(1180,1143),(1184,1155)],13),([(1184,1182),(1168,1196),(1160,1214)],12),([(988,752),(1000,765)],13)]
wide=unary_union([LineString(p).buffer(w/2) for p,w in ways])
F=unary_union([W.buffer(3.5).buffer(-2.7),wide])
near=big(W).buffer(12)
coastext=land.intersection(sea.buffer(11)).intersection(near)
import pickle as pk
hi=None
F=unary_union([F,coastext.intersection(unary_union([strip.buffer(9),box(780,1200,1048,1234),box(1365,775,1404,822),box(715,1200,750,1234)]))])
F=unary_union([F,box(806,1205,1010,1230),box(1370,770,1391,914)])
F=unary_union([F]+[W.buffer(9).buffer(-9).intersection(b) for b in(box(810,1094,1050,1226),box(1286,806,1388,918))])
F=F.buffer(2.5).buffer(-4.5).buffer(2)
WESTX=box(464,820,522.5,890);MHX=box(1150,1142,1200,1182)
ctx=[big(F.intersection(b)) for b in(WESTX,MHX)]
F=F.difference(box(440,820,522.5,890)).difference(box(1145,1142,1205,1230))
F=big(F)
holes=[Polygon(r) for r in F.interiors if Polygon(r).area>30]
F=Polygon(F.exterior,[h.exterior for h in holes if h.area>30])
outpost=[(633,923),(646,923),(646,933),(633,933)]
def rnd(co):
    out=[]
    for x,y in co:
        p=(round(x),round(y))
        if not out or out[-1]!=p: out.append(p)
    return out
def ring(r,t=0.9):
    c=list(r.coords)
    # start far from anything: keep as is
    return rnd(LineString(c).simplify(t).coords)
ext=ring(F.exterior);ints=[ring(h.exterior) for h in holes if h.centroid.distance(Point(640,928))>8]
dd=lambda p,z=False:'M'+' L'.join(f'{x},{y}' for x,y in (p[:-1] if z else p))+('Z' if z else '')
fd=' '.join(dd(r,True) for r in [ext]+ints)
FP=Polygon(ext)
exec(open('scratch/mouths.py').read())
# traced
tr={}
for e in etree.parse('walls.svg').iter('{*}path'):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',e.get('d'))]
    if len(pts)>1: tr[e.get('id')]=LineString(pts+([pts[0]] if 'Z' in e.get('d') else []))
used=set();walls=[];n=[0]
skip={'wall-tbf0','wall-t83849','wall-t0541c','wall-td6f0b','wall-t2136c','wall-t7b5a6'}
CLIFF=['wall-tb4765','wall-tf6538','wall-t3c306','wall-te1134','wall-t96c40','wall-t232c6']
def area(p):
    x,y=p
    if y>1100 and 780<x<1050:return 'khoonta-bays'
    if x>1285 and 805<y<915:return 'mighoya-beach'
    if x<760 and y<960:return 'west-road' if y>845 or x<700 else 'north-hills'
    if y<900 and x<1052:return 'north-hills'
    if x<990 and y<1100 :return 'middle-mountains'
    if x<790:return 'west-hollow'
    if x>1040 and x<1300 and y>1055:return 'mhaura-mountains'
    return 'east-coast' if x>1290 else 'plains'
def add(pts,ident=None,ar=None,cls='rm-s-wall',layer='walls',un=False):
    if len(pts)<2 or (len(pts)==2 and pts[0]==pts[1]):return
    mid=pts[len(pts)//2]
    if ident is None or ident in used: 
        n[0]+=1;ident=f'wall-{n[0]}'
    used.add(ident)
    walls.append((ar or area(mid),ident,cls,layer,dd(pts),un))
def split(pts):
    """a line in pieces that keep the ids of the traced lines along them"""
    lab=[]
    for a,b in zip(pts,pts[1:]):
        m=Point((a[0]+b[0])/2,(a[1]+b[1])/2)
        best=min(((l.distance(m),i) for i,l in tr.items() if i not in skip and i not in CLIFF),default=(99,0))
        lab.append(best[1] if best[0]<4.5 else None)
    runs=[]
    for i,l in enumerate(lab):
        if runs and runs[-1][0]==l: runs[-1][2]=i+1
        else: runs.append([l,i,i+1])
    L=lambda r:LineString(pts[r[1]:r[2]+1]).length
    while len(runs)>1:
        k=min(range(len(runs)),key=lambda i:L(runs[i]))
        if L(runs[k])>=24:break
        j=k-1 if k and (k==len(runs)-1 or L(runs[k-1])>=L(runs[k+1])) else k+1
        a,b=sorted((k,j));l=runs[j][0] or runs[k][0]
        runs[a:b+1]=[[l,runs[a][1],runs[b][2]]]
        i=0
        while i<len(runs)-1:
            if runs[i][0]==runs[i+1][0]: runs[i][2]=runs[i+1][2];del runs[i+1]
            else:i+=1
    return [(r[0],pts[r[1]:r[2]+1]) for r in runs]
# the outer edge, open at exits
openings=[box(515,815,523.4,850),box(1140,1141,1200,1150)]
g=LineString(ext).difference(unary_union([Polygon([(755,718),(769,718),(769,735),(755,735)])]+openings+MOUTHS))
g=linemerge(g) if g.geom_type!='LineString' else g
order=sorted(getattr(g,'geoms',[g]),key=lambda l:-l.length)
for l in order:
    p=rnd(l.coords)
    if l.length<4:continue
    for i,q in sorted(split(p),key=lambda s:-LineString(s[1]).length): add(q,i)
for r in ints:
    if Polygon(r).area<700:
        i=min(tr,key=lambda i:tr[i].hausdorff_distance(LineString(r)))
        add(r,i if tr[i].distance(Point(r[0]))<6 and i not in CLIFF else None,'rocks')
    else:
        for i,q in split(r): add(q,i)
# the outpost: a built block
add(outpost+[outpost[0]],min(tr,key=lambda i:tr[i].hausdorff_distance(LineString(outpost))),'west-road','rm-s-wall_built')
# cliffs over the beaches
def T(i,clip=None,pre=[],post=[],t=0.9):
    l=tr[i].simplify(t)
    if clip is not None:
        l=l.intersection(clip); l=linemerge(l) if l.geom_type!='LineString' else l; l=big2(l)
    return pre+rnd(l.coords)+post
def big2(l): return max(getattr(l,'geoms',[l]),key=lambda q:q.length)
exec(open('scratch/hand.py').read())
# the outer lands: strips nobody reaches and the coast
FB=FP.buffer(0)
cut=unary_union([box(440,440,1700,527),box(1100,1390,1290,1450),box(1098,1280,1140,1335),box(1225,1280,1266,1332)])
cut2=unary_union([box(440,440,1700,527),box(1120,1390,1286,1450)])
out=strip.difference(FB.buffer(6)).difference(cut).difference(box(448,448,608,1500))
out=out.intersection(sea.buffer(46))
isl=[]
for p in getattr(out,'geoms',[out]):
    p=big(p.buffer(-3).buffer(3)) if not p.buffer(-3).is_empty else p
    if p.area<250: continue
    q=p.buffer(5).intersection(land)   # out to the coast
    q=unary_union([p,q.intersection(sea.buffer(9))]).buffer(2).buffer(-4).buffer(2)
    isl.append(Polygon(big(q).exterior))
outer=[]
coast=land.boundary.intersection(sea.buffer(.6)).difference(cut2).intersection(box(604,527,1640,1460))
islw=[]
for p in isl:
    r=ring(p.exterior,1.2);outer.append(r)
json.dump([outer],open('scratch/outer.json','w'))
b=unary_union([LineString(r) for r in outer]+[LineString(ext)])
rest=coast.simplify(.4)
rest=linemerge(rest) if rest.geom_type!='LineString' else rest
sb=sea.buffer(5)
for r in outer:
    l=LineString(r)
    on=l.intersection(sb);inn=l.difference(sb)
    if inn.length<14: add(r,None,'outer-lands');continue
    for part,un in((on,False),(inn,True)):
        part=linemerge(part) if part.geom_type=='MultiLineString' else part
        for s in getattr(part,'geoms',[part]):
            s=rnd(s.coords)
            if len(s)>1: add(s,None,'outer-lands',un=un)
rest=rest.difference(unary_union([b.buffer(6),box(795,1090,1047,1229),box(1285,790,1395,916)]))
rest=linemerge(rest) if rest.geom_type!='LineString' else rest
vs=[p for r in outer+[ext] for p in r]
for l in getattr(rest,'geoms',[rest]):
    if l.length<2:continue
    p=rnd(l.simplify(1.2).coords)
    for e in(0,-1):
        q=min(vs,key=lambda v:Point(v).distance(Point(p[e])))
        if Point(q).distance(Point(p[e]))<13:
            if e==0:p=[q]+p
            else:p=p+[q]
    print('coast rest',p[0],p[-1],round(l.length))
    add(p,None,'outer-lands')
add(SOUTH,None,'outer-lands')
from shapely.ops import nearest_points
allr=[ext]+outer
for i,a in enumerate(allr):
    for bb in allr[i+1:]:
        best=min(((Point(p).distance(Point(q)),p,q) for p in a for q in bb),key=lambda t:t[0])
        if 2<best[0]<16 : print('join',best);add([best[1],best[2]],None,'outer-lands')
small=[Polygon(r) for r in big(W).interiors]
for h in small:
    if 30<h.area<60 and h.centroid.distance(FP.boundary)>9 and not(h.bounds[2]-h.bounds[0]>14 or h.bounds[3]-h.bounds[1]>14):
        r=rnd(big(h.buffer(-1.2).buffer(1.2)).simplify(.7).exterior.coords)
        i=min((i for i in tr if i not in used),key=lambda i:tr[i].hausdorff_distance(LineString(r)))
        add(r,i if tr[i].hausdorff_distance(LineString(r))<4 else None,'rocks');print('rock',r[0],i)

# write
s=open('drawing.svg').read();head=s[:s.rindex('</svg>')]
g={}
g.setdefault('floors',[]).append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{fd}"/>')
k=2
for r in outer:
    g.setdefault('outer-lands',[]).append(f'<path id="floor-{k}" class="rm-f-floor_field" data-layer="floor-L0" d="{dd(r,True)}"/>');k+=1
for ar,cl,ly,p in PIECES:
    g.setdefault(ar,[]).append(f'<path id="floor-{k}" class="{cl}" data-layer="{ly}" d="{dd(p,False)}Z"/>');k+=1
for ar,i,c,ly,dp,un in walls:
    g.setdefault(ar,[]).append(f'<path id="{i}" class="{c}" data-layer="{ly}"'+(' data-unreached="1"' if un else '')+f' d="{dp}"/>')
names={'khoonta-bays':'Southern bays'}
open('out/drawing.svg','w').write(head+'\n'.join(f'<g id="{a}" data-name="{names.get(a,a.replace("-"," ").capitalize())}">\n'+'\n'.join(v)+'\n</g>' for a,v in g.items())+'\n</svg>\n')
print(len(walls),'walls',len(ext),'ext',[ (round(Polygon(r).area),r[0]) for r in ints],len(outer))
