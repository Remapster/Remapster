import re
from shapely.geometry import box, LineString, MultiLineString, Polygon
from shapely.ops import unary_union, linemerge
R=[]
def r(*a): R.append(box(*a))
# north block: rooms
for a in [(899,835,957,861),(899,835,925,893),(931,867,957,893),(963,835,989,861),(995,835,1021,861),(1027,835,1053,861),
 (1059,835,1085,893),(963,867,989,893),(995,867,1021,893),(1027,867,1053,893),(899,899,957,957),(963,899,989,957),(963,931,1021,957),
 (995,899,1021,925),(1027,899,1053,925),(1059,899,1085,957),(1027,931,1085,957),
# south block: rooms
 (899,1155,957,1213),(963,1155,1021,1181),(995,1155,1021,1213),(963,1187,989,1213),(1027,1155,1085,1181),(1027,1155,1053,1213),(1059,1187,1085,1213),
 (899,1219,957,1245),(931,1219,957,1277),(899,1251,925,1277),(963,1219,989,1245),(995,1219,1021,1277),(963,1251,989,1277),
 (1027,1219,1085,1245),(1059,1219,1085,1277),(1027,1251,1053,1277),
# doorways, 10 px wide: in walls running north-south, then east-west
 (1021,939,1027,949),(1053,907,1059,917),(957,907,963,917),(1053,875,1059,885),(1021,875,1027,885),(1053,843,1059,853),(989,843,995,853),
 (957,1163,963,1173),(989,1195,995,1205),(1021,1227,1027,1237),(989,1227,995,1237),(925,1259,931,1269),(989,1259,995,1269),(1053,1259,1059,1269),
 (1003,925,1013,931),(1067,893,1077,899),(971,893,981,899),(907,893,917,899),(1003,861,1013,867),(939,861,949,867),
 (1067,1181,1077,1187),(907,1213,917,1219),(1035,1213,1045,1219),
# hall and its six ways
 (928,992,1056,1120)]+[(x,a,x+10,b) for x in (939,987,1035) for a,b in ((957,992),(1120,1155))]+[
# corridor to the Baileys
 (1056,1050,1254,1062),(1242,985,1254,1062),(1242,985,1280,998),
# stair loops
 (971,788,981,835),(971,788,1013,798),(1003,788,1013,835),(971,1277,981,1323),(971,1313,1013,1323),(1003,1277,1013,1323)]: r(*a)
F=unary_union(R)
areas=[("north-stairs","North Stairs",box(0,0,2048,835)),("north-rooms","North Rooms",box(0,835,2048,957)),
("corridor","Corridor to the Baileys",box(1056,957,2048,1155)),("great-hall","Great Hall",box(0,957,1056,1155)),
("south-rooms","South Rooms",box(0,1155,2048,1277)),("south-stairs","South Stairs",box(0,1277,2048,2048))]
order=["north-rooms","south-rooms","great-hall","corridor","north-stairs","south-stairs"]
B=F.boundary
hid=[LineString([(1056,1050),(1062,1050)]),LineString([(1056,1062),(1062,1062)])]
ends=[LineString([(1280,985),(1280,998)])]
B=B.difference(unary_union(ends))
under=[("north-rooms",LineString([(1003,835),(1013,835)])),("south-rooms",LineString([(1003,1277),(1013,1277)]))]
tr=[(m[0],[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[1])]) for m in re.findall(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read())]
tr=[(i,LineString(p)) for i,p in tr if len(p)>1]
used=set()
def d(g,close=False):
    c=[(round(x),round(y)) for x,y in g.coords]
    cl=c[0]==c[-1]
    if cl:c=c[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if cl else '')
def lines(g):
    if g.is_empty: return []
    gs=[x for x in getattr(g,'geoms',[g]) if x.length>0 and x.geom_type=='LineString']
    if len(gs)>1:
        m=linemerge(MultiLineString(gs)); gs=list(getattr(m,'geoms',[m]))
    out=[]
    for x in gs:
        x=x.simplify(0)
        if x.is_ring:
            p=Polygon(x.coords[1:-1]+[x.coords[1]]).simplify(0) if len(x.coords)>4 else Polygon(x)
            x=LineString(p.exterior.coords)
        out.append(x)
    return out
n=0
def P(layer,cls,dd,i=None):
    global n; n+=1
    return f'<path id="{i or ("wall-%d" if "wall" in cls else "floor-%d")%n}" class="{cls}" data-layer="{layer}" d="{dd}"/>'
G={k:[] for k in order}; W={}
rest=B
am={a:b for a,_,b in areas}
for k in order:
    g=am[k]; W[k]=lines(rest.intersection(g)); rest=rest.difference(g)
for a,_,b in areas:
    fl=F.intersection(b)
    for p in getattr(fl,'geoms',[fl]):
        if p.geom_type!='Polygon':continue
        p=p.simplify(0)
        G[a].append(P('floor-L0','rm-f-floor_built',' '.join(d(LineString(q.coords)) for q in [p.exterior,*p.interiors])))
G['corridor'].append(P('context','rm-f-floor_built','M1280,985 L1312,985 L1312,998 L1280,998 Z'))
WX=WEST=1053
G['great-hall'].append(P('floor-L1','rm-f-floor_built',f'M{WX},1024 L1056,1024 L1056,1050 L1062,1050 L1062,1062 L1056,1062 L1056,1088 L{WX},1088 Z'))
for k in order:
    for w in W[k]:
        z=w.buffer(3.5); best=max(((t.intersection(z).length,i) for i,t in tr if i not in used and t.intersection(z).length>.6*t.length),default=(0,None))
        if best[1]:used.add(best[1])
        G[k].append(P('walls','rm-s-wall_built',d(w),best[1]))
for a,l in under: G[a].append(P('walls-hidden','rm-s-wall_built',d(l)))
s=open('drawing.svg').read().replace('</svg>','')
for a,nm,_ in areas: s+=f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(G[a])+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
