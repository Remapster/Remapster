import sys,pickle;sys.path.insert(0,'scratch')
exec(open('scratch/build.py').read())
from lxml import etree
# coast
L=(hh>19);
box_(L,718,815,753,848,0);box_(L,1025,783,1055,816,0);box_(L,1150,911,1185,944,0);box_(L,722,1036,755,1070,0)
sea=~L
l,n=nd.label(sea);keep=np.zeros(n+1,bool)
for x,y in [(900,870),(660,768),(660,1118),(720,870),(1300,600),(1150,600)]: keep[l[y*4,x*4]]=True
keep[0]=False
sea=keep[l]
sea=smooth(sea,5)
# only real shores: beside ground lower than 34 near the water line, not a sheet's straight end or missing data
nodata=dt(~np.isnan(h))<=5
sp=polys(sea,1.4,400)
cl=[]
sides=[box(1054,604,1090,707),box(1086,600,1125,676),box(1100,470,1330,612),box(1210,700,1252,740),box(1340,862,1348,912),box(1340,797,1440,803),box(1340,797,1380,868),box(1376,798,1440,804),box(1408,800,1720,1070),box(1340,957,1520,1070),box(1246,604,1284,622),box(1402,600,1435,692),box(1435,470,1720,1000),box(560,740,618,800),box(560,1090,618,1150)]
bad=unary_union(sides)
g=sp.boundary.difference(bad)
ring=ur
near=ring.buffer(4.5)
g=g.difference(near)
g=linemerge(g) if g.geom_type!='LineString' else g
rv=[Point(c) for c in {q for e,o in edges.items() for q in e}]
from shapely import STRtree
tree=STRtree(rv)
coast=[]
for c in g.geoms:
    if c.length<16: print('short coast',[round(v) for v in c.bounds]);continue
    c=[(round(x),round(y)) for x,y in c.coords]
    if c[0]!=c[-1]:
        for i,j in((0,0),(-1,len(c))):
            p=Point(c[i])
            if ring.distance(p)<8:
                q=ring.interpolate(ring.project(p));q=(round(q.x),round(q.y))
                while len(c)>2 and math.dist(c[i],q)<4: c.pop(i)
                c.insert(j if i==0 else len(c),q)
    coast.append([q for i,q in enumerate(c) if i==0 or q!=c[i-1]])
for c in coast: print('coast',c[0],c[-1],len(c))
HAND=open('scratch/hand.txt').read()
hand=[]
for ln in HAND.splitlines():
    ln=ln.split('#')[0].strip()
    if ln:
        a,k,*p=ln.split();hand.append((a,k,[tuple(map(int,q.split(','))) for q in p]))
# traced ids: the longest traced line lying along a drawn one lends its id
T=[]
for e in etree.parse('walls.svg').iter('{*}path'):
    import re as _r
    pts=[tuple(map(float,q.split(','))) for q in _r.findall(r'[-\d.]+,[-\d.]+',e.get('d'))]
    if len(pts)>1: T.append((e.get('id'),LineString(pts)))
used=set();n=[0]
def tid(pts,led=False):
    b=LineString(pts).buffer(6 if not led else 4);best=None
    for i,t in T:
        if i in used: continue
        s=t.intersection(b).length
        if s>10 and s>.6*t.length and (best is None or s>best[0]): best=(s,i)
    n[0]+=1
    if best: used.add(best[1]);return best[1].replace('wall-','ledge-') if led else best[1]
    return f'{"ledge" if led else "wall"}-{n[0]}'
unre=box(1346,650,1378,699)
CL={'nat':'rm-s-wall','built':'rm-s-wall_built','trail':'rm-s-trail'}
out=defaultdict(list)
for a,v in els.items(): out[a]+=[x for _,x in v]
def add(a,k,pts,extra='',led=False):
    out[a].append(f'<path id="{tid(pts,led)}" class="{CL[k]}" data-layer="walls"{extra} d="{d(pts)}"/>')
tot=0
for k,a,l in lines:
    if a=='east-fort' and k=='nat':
        # the ramp behind the closed gate
        inn=l.intersection(unre);oth=l.difference(unre)
        for g,x in((inn,' data-unreached="1"'),(oth,'')):
            for q in (g.geoms if hasattr(g,'geoms') else [g]):
                if q.length>1: add(a,k,list(q.coords),x)
        continue
    add(a,k,list(l.coords))
for c in coast: add('coast','nat',c)
for a,k,p in hand:
    if k=='ledge': add(a,'nat',p,led=True)
    elif k=='unreached-trail': add(a,'trail',p,' data-unreached="1"')
    elif k=='unreached-built': add(a,'built',p,' data-unreached="1"')
    elif k=='paper': out[a].insert(0,f'<path id="floor-{90+len(out[a])}" class="rm-f-paper" data-layer="floor-L0" d="{d(p,True)}"/>')
    else: add(a,k,p)
head=open('drawing.svg').read().split('</svg>')[0]
names={k:k.replace('-',' ').title() for k in out}
names.update({'ludiwa-spring':'Ludiwa Spring','lake-jaroia':'Lake Jaroia','memjar-spring':'Memjar Spring'})
s=head+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in out.items())+'\n</svg>\n'
open('out/drawing.svg','w').write(s);print(len(s),len(used),'traced ids')
