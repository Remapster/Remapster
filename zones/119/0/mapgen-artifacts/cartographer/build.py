# r0 only: r1 edited out/drawing.svg by hand (F001, F003); running this undoes it
# Builds out/drawing.svg: floor and cliffs from the walkable floor, ledges by hand.
import json,re
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiLineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union,linemerge
g=json.load(open('walkable.geojson'))
fs=[shape(f['geometry']).buffer(0) for f in g['features']]
main=max((p for f in fs for p in getattr(f,'geoms',[f])),key=lambda p:p.area)
raw=[Polygon(r) for r in main.interiors]
# real rock islands only; the thin holes are ledges, the Spine or clutter
isl=[q for q in raw if q.area>1000 and 2*q.area/q.length>10]
fl=Polygon(main.exterior,[q.exterior for q in isl])
fill=[Polygon([(596,933),(630,933),(700,934),(768,942),(768,954),(700,954),(640,953),(632,981),(592,982),(596,970),(612,966),(612,950),(592,944)]), # Spine's west end and its bank
      Polygon([(505,726),(516,724),(552,788),(540,796),(528,776),(512,748)]),
      Polygon([(1255,1000),(1277,1000),(1277,1090),(1303,1099),(1301,1118),(1258,1116)])]  # the second bone
fl=unary_union([fl]+fill)
def smooth(p,a=3,b=1.5): return p.buffer(a).buffer(-a-b).buffer(b)
fl=smooth(fl)
fl=max(getattr(fl,'geoms',[fl]),key=lambda p:p.area)
W=4.5
op=fl.buffer(-W).buffer(W)
nar=[c for c in getattr(fl.difference(op),'geoms',[]) if c.area>3]
parts=list(getattr(op,'geoms',[op]))
wide=[]
for c in nar:
    if sum(c.distance(p)<.05 for p in parts)>=2 or c.intersection(op.buffer(.1)).area and len([1 for x in getattr(c.buffer(.2).intersection(op.boundary),'geoms',[]) if x.length>1.5])>=2:
        wide.append(c); print('narrow way widened',[round(v) for v in c.bounds])
fl=unary_union([fl]+[c.buffer(2.6) for c in wide]).buffer(1).buffer(-1)
fl=Polygon(fl.exterior,[r for r in fl.interiors if Polygon(r).area>200])
def rnd(p): return Polygon([(round(x),round(y)) for x,y in p.exterior.coords],[[(round(x),round(y)) for x,y in r.coords] for r in p.interiors])
# the way past each exit
zt=unary_union([f for f in fs if f.bounds[0]>1555 and f.bounds[1]<460 and f.bounds[3]<530]+[box(0,0,0,0)])
cut={'sauromugue-champaign':box(480,430,560,494),'tahrongi-canyon':Polygon([(753,1521),(840,1521),(840,1608)]),
     'zitah':Polygon([(1517,401),(1651,535),(1517,535)]),'castle-oztroja':box(1486,1040,1540,1072)}
piece=[p for f in fs for p in getattr(f,'geoms',[f]) if p.intersects(box(1558,446,1614,522)) and p.area>300 and p.area<5000]
print('zitah piece',[[round(v) for v in p.bounds] for p in piece])
full=unary_union([fl]+[Polygon([(1550,497),(1556,517),(1580,511),(1604,493),(1613,472),(1613,452),(1591,452),(1593,475),(1582,486),(1564,498)])]+[box(1486,1052,1534,1060)])
full=full.buffer(1.5).buffer(-1.5)
full=max(getattr(full,'geoms',[full]),key=lambda p:p.area)
full=rnd(full.simplify(2.1)).buffer(0)
full=max(getattr(full,'geoms',[full]),key=lambda p:p.area)
B=unary_union(list(cut.values())+[box(700,1521,840,1610),box(1517,430,1660,535)])
def one(p,k=None):
    p=max(getattr(p,'geoms',[p]),key=lambda q:q.area); return rnd(p)
m=one(full.difference(B))
ctx={}
for k,b in cut.items():
    q=[p for p in getattr(full.intersection(b),'geoms',[full.intersection(b)]) if p.distance(m)<2]
    ctx[k]=one(max(q,key=lambda p:p.area))
ctx['tahrongi-canyon']=one(ctx['tahrongi-canyon'].intersection(Polygon([(753,1521),(840,1521),(840,1608)])))
near=unary_union([c.buffer(1.6) for c in ctx.values()])
def merge(l):
    l=linemerge(l) if l.geom_type!='LineString' else l
    return list(getattr(l,'geoms',[l]))
outer=[l for l in merge(LineString(m.exterior.coords).difference(near)) if l.length>5]
outer=[LineString([(round(x),round(y)) for x,y in l.coords]) for l in outer]
# traced ids
TR=[]
for t in re.finditer(r'<path id="wall-(t\w+)"([^>]*?) d="([^"]+)"',open('walls.svg').read()):
    pt=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',t[3])]
    TR.append((t[1],LineString(pt)))
TR.sort(key=lambda t:-t[1].length); used=set()
def tid(l,kind):
    b=l.buffer(5)
    for i,t in TR:
        if i not in used and t.length>14 and t.intersection(b).length>.75*t.length: used.add(i); return f'{kind}-{i}'
    tid.n+=1; return f'{kind}-{tid.n}'
tid.n=0
def D(c,close=False):
    c=[(int(x),int(y)) for x,y in c]
    if close: c=c[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if close else '')
G={}
def add(a,s): G.setdefault(a,[]).append(s)
def wall(a,l,kind='wall',close=False): add(a,f'<path id="{tid(l,kind)}" class="rm-s-wall" data-layer="walls" d="{D(l.coords,close)}"/>')
mo=orient(m)
add('mountains','<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="%s"/>'%' '.join([D(mo.exterior.coords,True)]+[D(r.coords,True) for r in mo.interiors]))
for l in outer: wall('mountains',l)
for r in m.interiors: wall('mountains',LineString(r.coords),close=True)
for n,(k,c) in enumerate(ctx.items(),2):
    x=' data-covered="yes"' if k=='castle-oztroja' else ''
    add(k,f'<path id="floor-{n}" class="{"rm-f-paper" if x else "rm-f-floor_field"}" data-layer="context"{x} d="{D(orient(c).exterior.coords,True)}"/>')
L=json.load(open('scratch/ledges.json'))
for a,ls in L.items():
    for l in ls: wall(a,LineString(l),'ledge')
# road banks too steep to walk up, 24 px and longer
if ROAD:=True:
  for q in raw:
    if q.length/2>=24 and 2*q.area/q.length<1.3 and q.bounds[0] > 0 and not (533<q.bounds[0]<536 and q.bounds[1]>770):
        r=max((q.exterior,),key=lambda r:r.length); c=list(r.coords)[:-1]
        i,j=max(((i,j) for i in range(len(c)) for j in range(i)),key=lambda t:Point(c[t[0]]).distance(Point(c[t[1]])))
        a,b=c[j:i+1],(c[i:]+c[:j+1])[::-1]
        l=LineString(max(a,b,key=lambda s:LineString(s).length*0-abs(LineString(s).length-LineString([s[0],s[-1]]).length)))
        l=l.simplify(1.2); l=LineString([(round(x),round(y)) for x,y in l.coords])
        if l.distance(m.boundary)<2: print('at the cliff, left out',q.bounds); continue
        wall('road-banks',l,'ledge')
add('outpost','<path id="wall-90" class="rm-s-wall_built" data-layer="walls" d="M666,675 L675,683 L667,691 L658,682 Z"/>')
names={'mountains':'Meriphataud Mountains','galesmouth':'Galesmouth','drogarogas-spine':"Drogaroga's Spine",'outpost':'Outpost','road-banks':'Road banks','sauromugue-champaign':'Sauromugue Champaign','tahrongi-canyon':'Tahrongi Canyon','zitah':"The Sanctuary of Zi'Tah",'castle-oztroja':'Castle Oztroja'}
s=open('drawing.svg').read(); head=s[:s.index('</defs>')+7]
b=''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(a,names[a],'\n'.join(G[a])) for a in names if a in G)
open('out/drawing.svg','w').write(head+'\n'+b+'</svg>\n')
print({a:len(v) for a,v in G.items()}, 'floor pts',len(mo.exterior.coords), {k:[round(v) for v in c.bounds] for k,c in ctx.items()},m.is_valid)
