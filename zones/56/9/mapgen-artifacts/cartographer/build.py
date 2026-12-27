"""Rebuilds out/drawing.svg whole: outline from the walkable floor, banks and pool rims from heights."""
import json,re,subprocess
import numpy as np
from shapely.geometry import shape,Polygon,LineString,MultiPolygon,box,Point,MultiLineString
from shapely.ops import unary_union,linemerge,nearest_points,snap
from shapely.geometry.polygon import orient
def contour(b,lvl,below=False,smooth=2,tol=0.7,mina=20):
    c=['./mgpy','measure.py','contour',*map(str,b),'--level',str(lvl),'--trim','under-decks','--smooth',str(smooth),'--tol',str(tol),'--min-area',str(mina)]+(['--below'] if below else [])
    o=subprocess.run(c,capture_output=True,text=True).stdout
    r=[]
    for d in re.findall(r'^\s+d="([^"]+)"',o,re.M):
        rings=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('Z') if s.strip()]
        r.append(Polygon(rings[0],rings[1:]).buffer(0))
    return unary_union(r)
polys=lambda g:[g] if g.geom_type=='Polygon' else [p for p in getattr(g,'geoms',[]) if p.geom_type=='Polygon']
lines=lambda g:[] if g.is_empty else [g] if g.geom_type=='LineString' else [l for l in g.geoms if l.geom_type=='LineString']
def rnd(P): 
    return Polygon([(round(x),round(y)) for x,y in P.exterior.coords],[[(round(x),round(y)) for x,y in i.coords] for i in P.interiors]).buffer(0)
# --- outline
bk=dict(w=contour((764,1080,850,1155),12.5),ne=contour((812,1020,905,1092),12.5),n=contour((893,1080,965,1165),12.5),s=contour((825,1130,900,1220),12.5),
        e1=contour((1150,890,1210,962),12.5),e2=contour((1225,890,1285,962),12.5))
bk0=unary_union(list(bk.values()))
fs=json.load(open('walkable.geojson'))['features']
w0=shape(fs[0]['geometry'])
solid=[Polygon(i) for i in w0.interiors]
W=box(765,955,1015,1205); 
def isrock(q):
    c=q.representative_point(); x,y=c.x,c.y; b=q.bounds
    if q.area<9*2.56: return False
    if 1190<x<1245 and 860<y<1000: return False          # the north-east pools
    if 805<x<985 and 1000<y<1176:                        # the west hall: only the blocks between tunnels
        return q.area/2.56>480 and (b[0]>865 and b[1]>1055 and b[3]<1110)
    return True
rocks=[q for q in solid if isrock(q)]
P=Polygon(w0.exterior)
big=[q for q in rocks if q.area>150*2.56]; small=[q for q in rocks if q.area<=150*2.56]
P=P.union(box(711,1032,761,1066))
P=P.difference(unary_union(big))
P=P.buffer(1.5,join_style=2).buffer(-4,join_style=2).buffer(2.5,join_style=2).buffer(0)
P=max(polys(P),key=lambda p:p.area)
# thin spikes of the two halls' rims go (W-07)
HB=unary_union([box(766,968,900,1210),box(900,1095,1016,1215),box(1150,830,1282,1022)])
o=P.buffer(-7).buffer(7.5)
o=o.intersection(P)
P=unary_union([P.difference(HB),o.intersection(HB),bk0.intersection(P)]).buffer(0.6).buffer(-0.6)
P=max(polys(P),key=lambda p:p.area)
# passages: straight necks, cut at the data's end
P=P.difference(unary_union([box(715,880,757,900),box(905,880,950,900),box(1400,970,1420,1015)]))
P=P.union(unary_union([box(730,889,742,902),box(922,889,934,902),box(1398,986,1410,998)]))
P=max(polys(P),key=lambda p:p.area)
P=rnd(P.simplify(1.1)); P=max(polys(P),key=lambda p:p.area)
print('outline points',len(P.exterior.coords),'holes',[ [round(v) for v in Polygon(i).bounds] for i in P.interiors])
pillars=[rnd(q.simplify(0.9)) for q in small]
print('pillars',[[round(v) for v in q.bounds] for q in pillars])
# --- banks
wall=P.boundary
TARGET=[(781,1148),(780,1094),(883,1027),(882,1082),(902,1101),(957,1102),(890,1203),(835,1202),(1165,954),(1165,900),(1267,902),(1266,957)]
def ends_to_wall(l):
    c=[(round(x),round(y)) for x,y in l.coords]
    for k in (0,-1):
        t=min(TARGET,key=lambda q:Point(q).distance(Point(c[k]))); q=nearest_points(wall,Point(t))[0]
        vs=[v for r in [P.exterior,*P.interiors] for v in r.coords if q.distance(Point(v))<4]
        q=min(vs,key=lambda v:q.distance(Point(v))) if vs else q.coords[0]
        q=(round(q[0]),round(q[1])); print('bank end',c[k],'->',q)
        while len(c)>3 and Point(c[k]).distance(Point(q))<5: c.pop(k)
        c=[q]+c if k==0 else c+[q]
    return c
def ends_old(l):
    c=[(round(x),round(y)) for x,y in l.coords]
    for k in (0,-1):
        p=Point(c[k]); 
        if p.distance(wall)<9:
            v=min(set(sum([list(r.coords) for r in [P.exterior,*P.interiors]],[])),key=lambda q:p.distance(Point(q)))
            q=v if p.distance(Point(v))<9 else nearest_points(wall,p)[0].coords[0]
            q=(round(q[0]),round(q[1]))
            if q!=c[k]: c=[q]+c if k==0 else c+[q]
    return c
BR1=(829,837); BR2=(1148,1157)   # rope bridges
b1=box(829,1064,837,1112); b2=box(872,1148,920,1157)
bank={};ledges=[]
for k,g in bk.items():
    g=max(polys(g),key=lambda p:p.area); bank[k]=g
    l=g.boundary.difference(wall.buffer(4)).difference(unary_union([p for p in [box(*P.bounds).difference(P)]]).buffer(3.5))
    l=lines(linemerge(l) if l.geom_type!='LineString' else l)
    l=[x for x in l if x.length>25]
    print(k,[round(x.length) for x in l],[ (x.coords[0],x.coords[-1]) for x in l])
    for x in l: ledges.append((k,LineString(ends_to_wall(x.simplify(0.8)))))
allbank=unary_union(list(bank.values()))
# --- pools: the rim, half way up
pool=unary_union([contour((800,995,866,1055),0.8,True,1.5),contour((800,1060,860,1112),0.8,True,1.5),contour((800,1105,990,1182),0.8,True,1.5),contour((1185,865,1250,990),0.8,True,1.5)])
pool=pool.intersection(P.buffer(-6))
big_=unary_union([pool,allbank]).buffer(3.5).buffer(-3.5).difference(allbank)
pool=unary_union([p for p in polys(big_.intersection(pool.buffer(5))) if p.area>30*2.56])
ROCK={'a':'839,1012 846,1009 855,1013 858,1020 854,1027 846,1026 840,1021','b':'1196,870 1204,864 1210,869 1212,877 1206,882 1198,880',
 'c':'978,1142 985,1139 993,1142 996,1149 991,1155 981,1154 977,1148','d':'805,1159 812,1156 816,1161 818,1170 811,1171 805,1166','e':'1227,968 1233,965 1239,969 1240,975 1234,980 1227,977'}
rock={k:Polygon([tuple(map(int,p.split(','))) for p in v.split()]) for k,v in ROCK.items()}
pool=pool.difference(unary_union([r.buffer(0) for r in rock.values()]))
pool=[rnd(Polygon(p.exterior).simplify(1.2)) for p in polys(pool) if p.area>30*2.56]
pool=[max(polys(p),key=lambda q:q.area) for p in pool]
print('pools',[([round(v) for v in p.bounds],round(p.area/2.56)) for p in pool])
# --- write
f=lambda v:str(int(round(v)))
def D(c,close=False): 
    c=list(c); 
    if close: c=c[:-1]
    return 'M'+' L'.join(f(x)+','+f(y) for x,y in c)+(' Z' if close else '')
n={'wall':0,'floor':0}; G={k:[] for k in ('tunnels','storehouse','west-hall','north-east-hall')}
def add(g,kind,layer,cls,d,extra=''):
    n[kind]+=1; G[g].append(f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}" d="{d}"{extra}/>')
fl=P.difference(unary_union(pillars+pool+list(rock.values())))
fl=max(polys(fl),key=lambda p:p.area)
add('tunnels','floor','floor-L0','rm-f-floor_field',' '.join(D(r.coords,True) for r in [fl.exterior,*fl.interiors]))
for d in ('M730,889 L742,889 L742,853 L730,853 Z','M922,889 L934,889 L934,853 L922,853 Z','M1410,986 L1410,998 L1446,998 L1446,986 Z'): add('tunnels','floor','context','rm-f-floor_field',d)
# outline, open at the three passages
cutb=unary_union([box(731,888,741,890),box(923,888,933,890),box(1409,987,1411,997)])
ext=list(P.exterior.coords)[:-1]
opens=[((730,889),(742,889)),((922,889),(934,889)),((1410,986),(1410,998))]
def isopen(a,b): return any({a,b}=={(float(p[0]),float(p[1])),(float(q[0]),float(q[1]))} for p,q in opens)
N=len(ext); br=[i for i in range(N) if isopen(ext[i],ext[(i+1)%N])]; print('openings found',len(br))
for a,b in zip(br,br[1:]+[br[0]+N]):
    add('tunnels','wall','walls','rm-s-wall',D([ext[i%N] for i in range(a+1,b+1)]))
for i in P.interiors: add('tunnels','wall','walls','rm-s-wall',D(i.coords,True))
for q in pillars: add('tunnels','wall','walls','rm-s-wall',D(q.exterior.coords,True))
RAMPS=[[(796,953),(794,934),(794,931),(800,927),(800,923)],[(996,1081),(998,1062),(992,1055),(992,1051)],[(1145,1061),(1126,1064),(1123,1062),(1120,1056),(1116,1055)],
 [(1179,1160),(1178,1179),(1184,1184),(1185,1188)],[(1287,1051),(1306,1050),(1312,1056),(1316,1057)],[(924,1224),(922,1245),(928,1249),(929,1252)]]
V=[c for r in [P.exterior,*P.interiors] for c in r.coords]
for r in RAMPS:
    v=min(V,key=lambda q:Point(r[0]).distance(Point(q))); print('ramp',r[0],'->',v)
    add('tunnels','wall','walls','rm-s-wall',D([v]+(r[1:])))
hall=lambda x:'north-east-hall' if x>1100 else 'west-hall'
cut=unary_union([b1.buffer(-0.01),b2.buffer(-0.01)])
for k,l in ledges:
    for x in lines(l.difference(cut)):
        if x.length>4: add(hall(x.centroid.x),'wall','walls','rm-s-wall',D(x.coords))
ledg=unary_union([l for _,l in ledges])
meet=unary_union([l.difference(cut) for _,l in ledges]+[q.exterior for q in rock.values()]+[LineString(c) for c in ([(829,1064),(829,1112)],[(837,1064),(837,1112)],[(872,1148),(920,1148)],[(872,1157),(920,1157)])])
for p in pool:
    e=LineString(p.exterior.coords).difference(ledg.buffer(2.5)).difference(unary_union(list(rock.values())).buffer(3))
    e=linemerge(e) if e.geom_type=='MultiLineString' else e
    for x in lines(e):
        for part,lay in ((x.difference(cut),'walls'),(x.intersection(cut),'walls-hidden')):
            for y in lines(part):
                if lay=='walls' and y.length>5 and not y.is_ring:
                    c=list(y.coords)
                    for k in (0,-1):
                        q=nearest_points(meet,Point(c[k]))[0]
                        if .5<q.distance(Point(c[k]))<8: c=[q.coords[0]]+c if k==0 else c+[q.coords[0]]
                    y=LineString(c)
                if lay=='walls' and y.length>5: add(hall(y.centroid.x),'wall',lay,'rm-s-water_edge',D(y.coords,y.is_ring))
for r in rock.values(): add(hall(r.centroid.x),'wall','walls','rm-s-wall',D(r.exterior.coords,True))
for d in ('M829,1064 L837,1064 L837,1112 L829,1112 Z','M872,1148 L920,1148 L920,1157 L872,1157 Z'): add('west-hall','floor','floor-L1','rm-f-floor_built',d)
Y=[round(v) for v in (1064,1112)]; X=[872,920]
for d in (f'M829,{Y[0]} L829,{Y[1]}',f'M837,{Y[0]} L837,{Y[1]}',f'M{X[0]},1148 L{X[1]},1148',f'M{X[0]},1157 L{X[1]},1157'): add('west-hall','wall','walls','rm-s-wall_built',d)
for d in ('M711,1037 L726,1037 L726,1056 L728,1056 L728,1064 L711,1064 Z','M761,1037 L746,1037 L746,1056 L744,1056 L744,1064 L761,1064 Z'): add('storehouse','floor','floor-L1','rm-f-floor_built',d)
for d in ('M711,1037 L726,1037 L726,1056 L717,1056','M711,1064 L726,1064','M761,1037 L746,1037 L746,1056 L755,1056','M761,1064 L746,1064'): add('storehouse','wall','walls','rm-s-wall_built',d)
s=open('drawing.svg').read(); names={'tunnels':'Tunnels','storehouse':'Storehouse','west-hall':'West Hall','north-east-hall':'North-east Hall'}
b='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in G.items())
open('out/drawing.svg','w').write(s[:s.rindex('</svg>')]+b+'\n</svg>\n'); print(n)
