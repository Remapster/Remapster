import re,json
from shapely.geometry import Polygon,Point
p='out/drawing.svg';s=open(p).read()
def dof(i): return re.search(rf'id="{i}"[^>]* d="([^"]+)"',s)[1]
def setd(i,d):
    global s
    s,n=re.subn(rf'(id="{i}"[^>]* d=")[^"]+',lambda m:m[1]+d,s);assert n==1,i
def rep(i,a,b):
    d=dof(i);assert d.count(a)==1,(i,a,d.count(a));setd(i,d.replace(a,b))
def after(i,new):
    global s
    m=re.search(rf'<path id="{i}"[^>]*/>',s);s=s[:m.end()]+'\n'+new+s[m.end():]
for v in ('wall-964','floor-30','floor-31','wall-960','wall-961','wall-962','wall-963'): assert f'id="{v}"' not in s,v
# F001
fl=dof('floor-1');i=[r for r in fl.split('Z') if '727,665' in r];assert len(i)==1;print([m for m in re.findall(r'(?:\S+ ){2}L727,665(?: \S+){3}',fl)],re.findall(r'(?:\S+ ){2}L731,663(?: \S+){3}',fl))
rep('floor-1','727,665','727,668');rep('floor-1','731,663','734,664')
rep('floor-6','L725,665 L727,665 L731,663','L727,668 L734,664')
rep('wall-tf6c5e','M727,665','M727,668');rep('wall-22','M731,663','M734,664')
setd('wall-813','M727,668 L721,660 L717,650 L716,636 L717,633 L721,630 L723,630 L728,634 L725,646 L726,654 L731,660 L734,664')
# F002
boxes=[(779,648,798,670),(834,651,856,670),(834,610,853,632),(776,674,798,693),(853,622,863,638),(754,674,767,688),(770,693,786,703),(846,641,862,651),(769,642,779,658)]
def spline(q):
    n=len(q);o=[]
    for i in range(n):
        a,b,c,d=q[i-1],q[i],q[(i+1)%n],q[(i+2)%n]
        for t in [k/8 for k in range(8)]:
            o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return Polygon(o).buffer(0)
rings=[r.strip() for r in dof('floor-1').split('Z') if r.strip()]
from shapely.geometry import box as Bx,LineString
P={}
for k,r in enumerate(rings):
    q=Polygon([tuple(map(int,t.split(','))) for t in re.findall(r'\d+,\d+',r)])
    if q.area<700 and any(Bx(*b).contains(q.centroid) for b in boxes): P[k]=q
SM={k:spline(list(q.exterior.coords)[:-1]).union(q) for k,q in P.items()}
for k in P:
    for m in P:
        if k<m and SM[k].distance(SM[m])<6: print('gap',[round(z) for z in SM[k].centroid.coords[0]],[round(z) for z in SM[m].centroid.coords[0]],round(P[k].distance(P[m]),1),round(SM[k].distance(SM[m]),1))
import itertools
n=0;done={}
for k,q in P.items():
    want=SM[k].buffer(1)
    near=[SM[m] for m in P if m!=k and SM[m].distance(SM[k])<5]
    # keep to this pond's side of the middle between it and its neighbour
    def ok(pt):
        d=SM[k].distance(Point(pt));return all(o.distance(Point(pt))>=d+.7 for o in near)
    c=[]
    ring=want.simplify(.1).exterior
    for i in range(int(ring.length/3.2)):
        x,y=ring.interpolate(i*ring.length/int(ring.length/3.2)).coords[0]
        best=None
        for t in itertools.product((int(x),int(x)+1),(int(y),int(y)+1)):
            if not ok(t): continue
            d=SM[k].distance(Point(t)) if not SM[k].contains(Point(t)) else -SM[k].exterior.distance(Point(t))
            sc=abs(d-1.15)+.3*Point(t).distance(Point(x,y))
            if best is None or sc<best[0]: best=(sc,t)
        if best and best[1] not in c: c.append(best[1])
    N=Polygon(c)
    if not N.is_valid: N=max(getattr(N.buffer(0),'geoms',[N.buffer(0)]),key=lambda g:g.area)
    N=N.union(q).simplify(.15)
    c=[(round(x),round(y)) for x,y in N.exterior.coords[:-1]]
    if Polygon(c).exterior.is_ccw!=q.exterior.is_ccw: c=c[::-1]
    done[k]=Polygon(c);rings[k]='M'+' L'.join(f'{x},{y}' for x,y in c);n+=1
    print('pond',round(q.area),'wanted',round(want.area),'got',round(N.area),'edge line hidden',round(want.difference(done[k]).area,1),'points',len(c),done[k].is_valid)
print('closest',[round(done[a].distance(done[b]),1) for a in done for b in done if a<b and done[a].distance(done[b])<4])
assert n==9
setd('floor-1',' '.join(r+' Z' for r in rings))
# F004: the wall ends on both sides of the hut
fl=dof('floor-1');j=fl.index('888,1276');print(fl[j-20:j+40])
if '888,1276 L867,1274 L863,1272' in fl: rep('floor-1','888,1276 L867,1274 L863,1272','888,1276 L880,1275 L880,1278 L866,1278 L866,1274 L863,1272')
else: rep('floor-1','863,1272 L867,1274 L888,1276','863,1272 L866,1274 L866,1278 L880,1278 L880,1275 L888,1276')
a,b=dof('wall-2').split(' L867,1274 ');setd('wall-2',a+' L880,1275');
after('wall-2',f'<path id="wall-964" class="rm-s-wall" data-layer="walls" d="M866,1274 {b}"/>\n<path id="wall-960" class="rm-s-wall_built" data-layer="walls" d="M866,1270 L880,1270 L880,1278 L866,1278 Z"/>')
# F005
rings=[r.strip() for r in dof('floor-1').split('Z') if r.strip()]
h=[k for k,r in enumerate(rings) if '663,1564' in r];assert len(h)==1
q=[tuple(map(int,t.split(','))) for t in re.findall(r'\d+,\d+',rings[h[0]])]
H=[(652,1568),(661,1568),(661,1574),(652,1574)]
if Polygon(H).exterior.is_ccw!=Polygon(q).exterior.is_ccw: H=H[::-1]
S=lambda c:'M'+' L'.join(f'{x},{y}' for x,y in c)+' Z'
rings[h[0]]=S(H)[:-2];setd('floor-1',' '.join(r+' Z' for r in rings))
setd('wall-t7e819',S(H))
deck=[(644,1565),(647,1565),(647,1563),(663,1563),(667,1566),(670,1566),(670,1573),(667,1573),(663,1579),(647,1579),(647,1572),(644,1572)]
if Polygon(deck).exterior.is_ccw==Polygon(H).exterior.is_ccw: deck=deck[::-1]
after('wall-t7e819',f'<path id="floor-30" class="rm-f-floor_built" data-layer="floor-L0" d="{S(deck)} {S(H)}"/>\n<path id="wall-961" class="rm-s-wall_built" data-layer="walls" d="M647,1565 L647,1563 L663,1563 L667,1566"/>\n<path id="wall-962" class="rm-s-wall_built" data-layer="walls" d="M667,1573 L663,1579 L647,1579 L647,1572"/>')
# F006
setd('wall-902','M742,1718 L763,1718');setd('wall-915','M763,1727 L742,1727')
after('wall-902','<path id="floor-31" class="rm-f-floor_built" data-layer="floor-L0" d="M742,1718 L763,1718 L763,1727 L742,1727 Z"/>')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hut': e['text']='The wooden hut stands on a raised porch: laid floor with a built edge, open at the steps in the west (north end) and the east. House and porch are drawn 2 to 3 px larger north-south than in the data, so that floor shows between their lines. The house is closed: the data gives no floor inside that players reach. Its door is on the north side at 656,1568. The steps are plain floor.';e['applies_to']['box']=[643,1561,671,1581]
    if e['id']=='ponds': e['text']='The nine ponds are cut out of the floor, about 1 px wider than their shores, so that your thin edge line shows whole. Keep the ponds as they were: do not grow them to the holes. The shores of the stream between them are drawn.'
h=[e for e in h if e['id'] not in('hut-south-field','bridge-deck')]
h+=[{'id':'hut-south-field','for':['decorator','reviewer'],'text':'A second wooden hut, with its back in the cliff: a closed outline with no floor inside. A wooden stair leads down from its south front, about x 870 to 874, y 1278 to 1283; it is left as plain floor. The lean-to at its east side is left out.','applies_to':{'box':[864,1268,882,1284]}},
{'id':'bridge-deck','for':['decorator','reviewer'],'text':'The deck of the wooden bridge is laid floor. It is drawn 9 px wide instead of about 7 so that it stays open between its edges.','applies_to':{'box':[741,1716,764,1729]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
