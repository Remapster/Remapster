# Round r1: lava becomes pits (F006), wall-43 goes (F003). Edits scratch/r0.svg into out/drawing.svg, other ids unchanged.
import sys; sys.path.insert(0,'scratch')
from pits import *
s=open('scratch/r0.svg').read()
def rock(g,close,opn,mn,tol):
    x0,y0,x1,y1=[int(v) for v in g.bounds]; m=H['rock'][px(x0-2,y0-2,x1+2,y1+2)]
    m=nd.binary_closing(m,iterations=close) if close else m; m=nd.binary_opening(m,iterations=opn) if opn else m
    q=translate(topoly(m),x0-2,y0-2).intersection(g.buffer(-3.5)); o=[]
    for p in polys(q.buffer(-.7).buffer(.7)):
        p=Polygon(p.exterior)
        if p.area>=mn: o+= [z for z in polys(rnd(p.simplify(tol))) if z.area>5]
    return o
SLOPE=[(1077,518),(1050,491),(983,492),(1076,568),(972,589),(1588,902),(1495,876),(1588,952),(1551,982)]
rk={}
for n,g in PIT.items():
    if n.startswith('chasm'): rk[n]=[]; continue
    big=n.startswith('great')
    r=rock(g,3,2,30,1.1) if big else rock(g,0,0,6,.5) if g.area>240 and g.area<550 else []
    r=[z for z in r if not any(z.distance(Point(q))<4 and z.area<230 for q in SLOPE)]
    if not big: r=[z for z in r if z.distance(g.boundary)>3.2]
    rk[n]=r; print(n,[(round(z.centroid.x),round(z.centroid.y),round(z.area)) for z in r])
HAND={'great-hall-north-1':['990,516 993,522 999,524 1005,520 1000,517','1024,512 1029,510 1031,514 1029,519 1031,525 1037,527 1044,526 1045,529 1039,533 1032,535 1026,532 1023,525','1037,506 1043,508 1052,519 1050,524 1045,522 1038,514'],
'great-hall-north-2':['974,561 980,560 980,567 985,573 993,573 994,578 990,582 981,582 979,575 974,571','986,557 995,557 1001,560 1000,565 996,565 990,561','1019,574 1023,568 1031,568 1031,576 1034,584 1040,587 1046,585 1052,575 1057,571 1056,566 1048,564 1050,560 1056,558 1063,562 1067,570 1068,580 1064,589 1050,593 1040,597 1033,595 1029,588 1022,586'],
'great-hall-east-1':['1546,877 1557,877 1560,886 1566,896 1563,908 1558,913 1547,916 1530,914 1525,910 1538,903 1547,903 1552,897 1551,889 1546,885','1570,885 1575,878 1582,878 1586,884 1584,891 1577,894 1571,891','1494,893 1500,891 1505,893 1511,901 1510,905 1506,905 1500,898','1484,911 1489,908 1495,913 1503,913 1507,909 1511,910 1510,914 1500,917 1490,917'],
'great-hall-east-2':['1549,952 1553,950 1556,956 1561,958 1569,957 1573,951 1576,955 1574,961 1564,966 1556,963 1550,958','1525,960 1531,957 1540,955 1545,957 1543,963 1535,962 1531,966 1532,973 1527,974 1524,968']}
for k_,v_ in HAND.items(): rk[k_]=[poly(q) for q in v_]
def stone(x,y): return Polygon([(x-2,y-2),(x+2,y-2),(x+2,y+2),(x-2,y+2)])
rk[[n for n,g in PIT.items() if g.contains(Point(1343,1008))][0]]=[stone(1347,1002),stone(1338,1008)]
rk[[n for n,g in PIT.items() if g.contains(Point(1345,1040))][0]]=[stone(1341,1046),stone(1350,1040)]
for n in rk: print(n,[(round(z.distance(PIT[n].boundary),1),PIT[n].contains(z)) for z in rk[n]])
E_={m[1]:m for m in re.finditer(r'<path id="([^"]+)"([^>]*) d="([^"]*)"([^>]*)/>',s)}
def geom(d_): 
    c=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d_)]
    return LineString(c+([c[0]] if 'Z' in d_ else []))
F006="ledge-t1b996 ledge-ted70b ledge-25 ledge-t493ce ledge-t00687 ledge-tbbed6 ledge-td0920 ledge-t9e573 ledge-27 ledge-28 ledge-29 ledge-30 ledge-36 ledge-37 ledge-tc9c6d ledge-38 ledge-t516d5 ledge-39 ledge-t587ec ledge-t2c4ba ledge-t7e5ad ledge-t2361f ledge-t09814 ledge-t8dc6c ledge-t2cb82 ledge-34 ledge-35 ledge-t31e65 ledge-t2bcd1 ledge-tada1e ledge-32 ledge-33 ledge-tfc0b8 ledge-t19189 ledge-t99390".split()
hold={i:geom(E_[i][3]) for i in F006}; taken={}
for n,g in PIT.items():
    c=[(l.intersection(g.boundary.buffer(1.5)).length,i) for i,l in hold.items() if i not in taken.values()]
    taken[n]=max(c)[1]
print(taken,'unused',set(F006)-set(taken.values()))
allpit=unary_union([g.boundary for g in PIT.values() if g.area>1000]).buffer(1.3)
nx=max(int(x) for x in re.findall(r'id="(?:wall|ledge)-(\d+)"',s))
new=s; cutlog=[]
for i,m in E_.items():
    a=m[0]; g=geom(m[3]) if 'floor' not in i else None
    if i in F006: new=new.replace(a+'\n',''); continue
    if i=='wall-43': new=new.replace(a+'\n',''); continue
    if 'data-layer="floor-L0"' in a:
        rings=[Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',r)]) for r in a.split(' d="')[1].split('Z') if ',' in r]
        rings.sort(key=lambda r:-r.area); f=Polygon(rings[0].exterior,[r.exterior.coords for r in rings[1:]]).buffer(0).difference(unary_union(list(PIT.values()))).difference(box(1340.9,994,1347.1,996.1))
        f=unary_union([p for p in polys(f) if p.area>30]); new=new.replace(a,re.sub(r' d="[^"]*"',f' d="{dp(rnd(f))}"',a)); print('floor parts',[round(p.area) for p in polys(f)]); continue
    if 'data-layer="walls"' in a and g is not None and 'wall_built' not in a and g.intersects(allpit):
        k=[]
        rest=join(g.difference(allpit)) if g.difference(allpit).length else []
        rest=[l for l in rest if l.length>2.5]
        if sum(l.length for l in rest)>g.length-4 and len(rest)==1: continue     # only an end lies on the pit
        rest.sort(key=lambda l:-l.length); o=[]
        for j,l in enumerate(rest):
            l=LineString([(q.x,q.y) if (q:=min((Point(v) for p in PIT.values() for v in p.exterior.coords),key=lambda v:v.distance(Point(c)))).distance(Point(c))<2.2 and k_ in(0,len(l.coords)-1) else c for k_,c in enumerate(l.coords)])
            if j: nx+=1
            o.append(f'<path id="{i if j==0 else f"wall-{nx}"}" class="rm-s-wall" data-layer="walls" d="{d(l.coords)}"/>')
        cutlog.append((i,len(o))); new=new.replace(a+'\n',''.join(q+'\n' for q in o))
print('cut',cutlog)
for n,g in PIT.items():
    ar=next((k for k in('chasm-east','chasm-west','great-hall-north','great-hall-east') if n.startswith(k)),None) or area(LineString(g.exterior.coords))
    D_=' '.join(d(r.exterior.coords) for r in [g,*rk[n]])
    new=new.replace(f'<g id="{ar}" ',f'@@{ar}@@',1); j=new.index('</g>',new.index(f'@@{ar}@@'))
    new=new[:j]+f'<path id="{taken[n]}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{D_}"/>\n'+new[j:]; new=new.replace(f'@@{ar}@@',f'<g id="{ar}" ')
open('out/drawing.svg','w').write(new)
