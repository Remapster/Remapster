# r0 only: out/drawing.svg was edited by hand since; do not run again
# Builds out/drawing.svg for 204/15: clean shapes on the zone's 32 px grid, measured from the data.
import math, re, json
from shapely.geometry import Polygon, LineString, Point, box, MultiLineString
from shapely.ops import unary_union, linemerge
def ring(cx,cy,r=28,n=16):
    return Polygon([(round(cx+r*math.cos(math.pi*(2*i+1)/n)/math.cos(math.pi/n)),round(cy+r*math.sin(math.pi*(2*i+1)/n)/math.cos(math.pi/n))) for i in range(n)])
def way(*p,w=8): return LineString(p).buffer(w,cap_style='flat',join_style='mitre')
def tri(x,y,sx,sy,c=7): return Polygon([(x,y),(x+sx*c,y),(x,y+sy*c)])
ch=[ring(*c) for c in [(768,704),(800,800),(1024,576),(960,640),(1088,640),(704,1024),(1024,1024),(1152,896)]]
hall=[ring(*c) for c in [(928,752),(880,800),(928,848),(1040,736),(1024,704),(896,768),(896,832),(960,832),(1024,768)]]
hall.append(Polygon([(896,740),(966,740),(996,710),(1024,704),(1052,768),(1024,796),(1019,796),(988,827),(988,832),(960,860),(896,860),(868,832),(868,768)]))
ways=[
 way((768,700),(796,672),(852,672),(864,684),(864,740),(890,766)),
 way((764,696),(736,724),(736,916),(748,928),(928,928)),
 way((772,696),(800,724),(800,790)),
 way((800,928),(800,876),(812,864),(872,864),(896,840)),
 way((928,860),(928,980),(916,992),(732,992),(704,1020)),
 way((704,1028),(732,1056),(848,1056),(864,1040),(864,992)),
 way((800,992),(800,1056)),
 way((640,928),(660,928),(672,940),(672,992),(700,1020)),
 way((960,652),(980,672),(1004,672),(1024,692)),
 way((1012,576),(992,596),(992,620),(972,640)),
 way((1024,588),(1044,608),(1068,608),(1088,628)),
 way((1096,636),(1120,660),(1120,724),(1132,736),(1172,736),(1184,724),(1184,640)),
 way((1032,776),(1056,800),(1056,864)),
 way((1020,1024),(992,996),(992,876),(1004,864),(1120,864),(1148,892)),
 way((992,928),(1120,928),(1148,900)),
 way((1056,928),(1056,996),(1028,1024)),
 way((1024,1028),(996,1056),(880,1056),(864,1072),(864,1088)),
]
T=[]
for x,y,s in [(800,928,'u'),(800,992,'d'),(800,1056,'u'),(864,992,'d'),(928,928,'l'),(1056,864,'u'),(1056,928,'d'),(992,928,'r')]:
    if s in 'ud':
        k=-1 if s=='u' else 1
        T+=[tri(x-8,y+8*k,-1,k),tri(x+8,y+8*k,1,k)]
    else:
        k=-1 if s=='l' else 1
        T+=[tri(x+8*k,y-8,k,-1),tri(x+8*k,y+8,k,1)]
core=unary_union(ch+hall+ways+T)
# round to whole px, drop needless points
def clean(P,tol=0.8,lo=3):
    def r(c):
        p=[(round(x),round(y)) for x,y in c][:-1]
        ch=True
        while ch:
            ch=False
            for i in range(len(p)):
                a,b,c2=p[i-1],p[i],p[(i+1)%len(p)]
                if a==b or LineString([a,c2]).distance(Point(b))<tol if a!=c2 else True:
                    del p[i];ch=True;break
                if math.dist(a,b)<lo:
                    d=p[i-2]
                    # keep the end that leaves the longer straight run
                    del p[i if math.dist(b,c2)<math.dist(d,a) else i-1];ch=True;break
        return p
    return Polygon(r(P.exterior.coords),[r(h.coords) for h in P.interiors])
assert core.geom_type=='Polygon',core.geom_type
core=clean(core)
assert core.is_valid
# cells behind the 32 doors
feat=json.load(open('features.geojson'))['features']
cells=[]
L=[(0,-4),(3,-4),(7,-9),(16,-9),(20,-4),(20,4),(16,9),(7,9),(3,4),(0,4)]
for f in feat:
    if f['properties']['kind']!='door': continue
    c=Polygon(f['geometry']['coordinates'][0]).centroid; x,y=c.x,c.y
    b=Polygon(f['geometry']['coordinates'][0]).bounds
    vert=(b[3]-b[1])>(b[2]-b[0])
    g=lambda v:round((v)/32)*32
    if vert: cx=g(x); d=1 if x>cx else -1; pts=[(cx+d*(8+s),round(y)+t) for s,t in L]
    else: cy=g(y); d=1 if y>cy else -1; pts=[(round(x)+t,cy+d*(8+s)) for s,t in L]
    cells.append((f['properties'].get('rid') or f['id'].split('.')[-1],pts))
def basin(fx,fy):
    return [(fx(x),fy(y)) for x,y in [(1040,680),(1053,662),(1059,661),(1067,669),(1067,675),(1048,688)]]
I=lambda v:v
basins={'nw':basin(lambda x:1792-x,I),'ne':basin(I,I),'se':basin(I,lambda y:1728-y)}
stairs={'west-stairs':clean(way((640,928),(620,928),(608,916),(608,876),(620,864),(640,864))),
        'south-stairs':clean(way((864,1088),(864,1108),(876,1120),(960,1120)))}
core=clean(unary_union([core,*stairs.values()]))
assert core.is_valid
ctx={'west-stairs':way((640,864),(676,864)),'south-stairs':way((960,1120),(996,1120)),
     'exit-way':clean(way((1184,640),(1184,620),(1196,608),(1224,608)))}
AREAS=[('exit-way','Way to the Cloister of Frost',lambda x,y:x>1108 and y<800),
 ('north-chambers','North chambers',lambda x,y:x>928 and y<668 or (x>970 and x<1006 and y<684)),
 ('west-stairs','West stairs',lambda x,y:x<656 and y<940),
 ('south-stairs','South stairs',lambda x,y:x<960 and y>1066 and (x<873 or y>1100)),
 ('northwest','Northwest chamber and cells',lambda x,y:x<852 and y<836 or x<876 and y<752 or x<790 and y<924),
 ('great-hall','Great hall',lambda x,y:850<x and y<877 and not(y>800 and x>1000) and not (x>1046 and y>780)),
 ('southwest','Southwest chamber and corridors',lambda x,y:x<938 and y>956 and not(x+y>1920 and y>1040)),
 ('middle','Middle corridors and cells',lambda x,y:x<940 and y<=960),
 ('southeast','Southeast chamber and cells',lambda x,y:y>960),
 ('east','East chamber and cells',lambda x,y:True)]
def area(x,y): return next(a for a,_,f in AREAS if f(x,y))
out={a:[] for a,_,_ in AREAS}
def d(pts,closed=False): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in pts)+(' Z' if closed else '')
def dp(P): return ' '.join(d(list(r.coords)[:-1],True) for r in [P.exterior,*P.interiors])
nf=0
def floor(a,layer,dd):
    global nf; nf+=1
    out[a].append(f'<path id="floor-{nf}" class="rm-f-floor_built" data-layer="{layer}" fill-rule="evenodd" d="{dd}"/>')
cellpoly=[Polygon(p) for _,p in cells]
whole=clean(unary_union([core]+cellpoly),tol=.3,lo=1)
floor('middle','floor-L0',dp(whole))
for a,P in ctx.items():
    floor(a,'context',dp(P))
    if a=='exit-way': out[a][-1]=out[a][-1].replace(' d=',' data-covered="no" d=')
# walls
mouths=[LineString([p[0],p[-1]]) for p in basins.values()]
print('mouth distance to core edge',[core.boundary.distance(Point(m.coords[0])) for m in mouths],[core.boundary.distance(Point(m.coords[1])) for m in mouths])
gaps=[LineString([p[0],p[-1]]).buffer(.4,cap_style='flat') for _,p in cells]
gaps+=[LineString(s).buffer(.4,cap_style='flat') for s in [((1176,640),(1192,640)),((640,856),(640,872)),((960,1112),(960,1128))]]
gaps+=[m.buffer(.4,cap_style='flat') for m in mouths]
gaps=unary_union(gaps)
segs=[]
for r in [core.exterior,*core.interiors]:
    g=LineString(r.coords).difference(gaps)
    g=linemerge(g) if g.geom_type!='LineString' else g
    for l in getattr(g,'geoms',[g]):
        p=[(round(x),round(y)) for x,y in l.coords]
        cur=None;run=[]
        for u,v in zip(p,p[1:]):
            a=area((u[0]+v[0])/2,(u[1]+v[1])/2)
            if a!=cur:
                if run: segs.append((cur,run))
                cur,run=a,[u]
            run.append(v)
        segs.append((cur,run))
for k,a in [('nw','northwest'),('ne','great-hall'),('se','southeast')]: segs.append((a,basins[k]))
tr=[(m[0],LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[1])])) for m in re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read())]
cand=sorted(((t.intersection(LineString(s[1]).buffer(5)).length,i,tid) for i,s in enumerate(segs) for tid,t in tr),reverse=True)
ids={};used=set()
for l,i,tid in cand:
    if l>4 and i not in ids and tid not in used: ids[i]=tid;used.add(tid)
n=0
for i,(a,s) in enumerate(segs):
    if i not in ids: n+=1; ids[i]=f'wall-{n}'
    out[a].append(f'<path id="{ids[i]}" class="rm-s-wall_built" data-layer="walls" d="{d(s,s[0]==s[-1])if s[0]!=s[-1] else d(s[:-1],True)}"/>')
for j,(k,a) in enumerate([('nw','northwest'),('ne','great-hall'),('se','southeast')],1):
    p=basins[k]; out[a].append(f'<path id="ledge-{j}" class="rm-s-wall_built" data-layer="walls" d="{d([p[0],p[-1]])}"/>')
for rid,p in cells:
    nf+=1; q=p[4]; out[area(*q)].append(f'<path id="floor-{nf}" class="rm-s-room" data-layer="interiors" data-sub-area="cell-{rid.strip("_")}" d="{d(p)}"/>')
src=open('drawing.svg').read().rsplit('</svg>',1)[0]
body=''.join(f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(out[a])+'\n</g>\n' for a,nm,_ in AREAS)
open('out/drawing.svg','w').write(src+body+'</svg>\n')
print(len(segs),'walls',len(cells),'cells; core pts',len(core.exterior.coords),[len(h.coords) for h in core.interiors],'unused traced',[t for t,_ in tr if t not in used])
