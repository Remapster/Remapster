# floor and basins from plain rectangles, read off walkable.geojson and walls.svg
import re
from shapely.geometry import box, Polygon, LineString, MultiLineString
from shapely.ops import unary_union, linemerge
from shapely import set_precision
A={ # area: (name, clip box)
'north-hall':('North Hall',(796,690,1050,948)),
'north-walk':('North Walk',(796,948,924,1050)),
'west-gate':('West Gate',(604,970,668,1050)),
'west-chamber':('West Chamber',(668,950,796,1076)),
'west-bend':('West Bend',(690,1076,796,1180)),
'platform':('Platform',(796,1080,924,1204)),
'great-hall':('Great Hall',(924,950,1180,1200)),
'northeast-chamber':('Northeast Chamber',(1180,950,1308,1072)),
'east-gate':('East Gate',(1308,970,1372,1050)),
'east-chamber':('East Chamber',(1180,1080,1308,1200)),
'southeast-bend':('Southeast Bend',(1308,1100,1410,1204)),
'southeast-gate':('Southeast Gate',(1330,1204,1410,1268)),
'south-bend':('South Bend',(820,1204,924,1306)),
'south-chamber':('South Chamber',(924,1206,1050,1332)),
'south-gate':('South Gate',(950,1332,1026,1396)),
}
def cross(cx,cy): return [(cx-32,cy-20,cx+32,cy+20),(cx-20,cy-32,cx+20,cy+32)]
F=[(604,1003,973,1021),(1131,1003,1372,1021),              # north row
 (723,1012,741,1149),(723,1131,973,1149),(1131,1131,1381,1149), # west column, south row
 (827,1107,893,1173),(851,1140,869,1277),(851,1259,988,1277),(979,1268,997,1396),
 (1363,1131,1381,1268),
 *cross(732,1012),*cross(1244,1012),*cross(1244,1140),*cross(988,1268),
 (851,899,869,1012),(827,899,869,917),(827,851,845,917),(827,851,875,869), # to the north hall
 (859,771,989,869),(875,755,973,885),
 (987,1027,1117,1125),(1003,1011,1101,1141),                 # great hall
 (955,979,973,1021),(955,979,1021,997),(1003,979,1021,1027),
 (1131,979,1149,1021),(1083,979,1149,997),(1083,979,1101,1027),
 (955,1131,973,1173),(955,1155,1021,1173),(1003,1125,1021,1173),
 (1131,1131,1149,1173),(1083,1155,1149,1173),(1083,1125,1101,1173)]
floor=unary_union([box(*r) for r in F])
pool=Polygon([(878,810),(914,810),(914,774),(893,774),(893,789),(878,789)])
from shapely.affinity import scale
pools=[scale(pool,sx,sy,origin=(924,820)) for sx in(1,-1) for sy in(1,-1)]
floor=floor.difference(unary_union(pools))
B=[(604,980,660,1044),(676,956,788,1068),(804,980,916,1044),(828,956,892,1044),(804,700,1044,940),
 (932,956,1172,1196),(1188,956,1300,1068),(1316,980,1372,1044),(660,996,1316,1028),
 (844,940,876,1000),(716,1060,748,1090),(700,1084,764,1172),(700,1108,788,1172),(780,1124,1320,1156),
 (804,1084,916,1196),(1188,1084,1300,1196),(1316,1108,1404,1172),(1340,1108,1404,1196),
 (1356,1190,1388,1215),(1340,1212,1404,1268),(844,1190,876,1215),(828,1212,892,1300),(828,1236,916,1300),
 (910,1252,940,1284),(932,1212,1044,1324),(972,1320,1004,1345),(956,1340,1020,1396)]
basin=unary_union([box(*r) for r in B])
assert floor.within(basin)
ends=unary_union([box(603,1003,605,1021),box(1371,1003,1373,1021),box(1363,1267,1381,1269),box(979,1395,997,1397)])
walls=[('floor',floor.boundary.difference(ends)),('basin',basin.boundary.difference(ends))]
E_=[LineString([(604,1003),(604,1021)]),LineString([(1372,1003),(1372,1021)]),LineString([(1363,1268),(1381,1268)]),LineString([(979,1396),(997,1396)])]
opening=unary_union([e.buffer(.01,cap_style=2) for e in E_])
walls=[(k,set_precision(p.boundary.difference(opening),1)) for k,p in (('floor',floor),('basin',basin))]
traced=[]
for i,d in re.findall(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    q=[tuple(map(float,s.split(','))) for s in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
    if d.strip().endswith('Z'): q.append(q[0])
    traced.append((i,LineString(q)))
used=set()
def lines(g):
    g=linemerge(g) if g.geom_type=='MultiLineString' else g
    return [x for x in getattr(g,'geoms',[g]) if x.geom_type=='LineString' and x.length>.5]
def d(c):
    c=list(LineString(c).simplify(0).coords); closed=c[0]==c[-1]
    if closed:
        c=c[:-1]
        a,b,e=c[-1],c[0],c[1]
        if (b[0]-a[0])*(e[1]-b[1])==(b[1]-a[1])*(e[0]-b[0]): c=c[1:]
    s='M'+' L'.join(f'{round(x)},{round(y)}' for x,y in c)
    return s+(' Z' if closed else '')
n=0; out=[]; fn=0
# whole wall lines, cut only at corners: each side goes to the area its middle lies in
def area_of(p,q):
    m=LineString([p,q]).centroid
    return min(A,key=lambda a:(box(*A[a][1]).distance(m),box(*A[a][1]).centroid.distance(m)))
per={a:[] for a in A}; per['walkways']=[]; per['basins']=[]
for kind,w in walls:
    for l in lines(w):
        c=list(l.simplify(0).coords); segs=[(area_of(p,q),p,q) for p,q in zip(c,c[1:])]
        if len({a for a,_,_ in segs})>1:
            per['walkways' if kind=='floor' else 'basins'].append(l); continue
        runs=[]
        for a,p,q in segs:
            if runs and runs[-1][0]==a: runs[-1][1].append(q)
            else: runs.append((a,[p,q]))
        if len(runs)>1 and c[0]==c[-1] and runs[0][0]==runs[-1][0]:
            runs[0]=(runs[0][0],runs[-1][1]+runs[0][1][1:]); runs.pop()
        for a,pts in runs: per[a].append(LineString(pts))

def poly(p):
    return ' '.join(d(r.coords) for r in [p.exterior,*p.interiors])
CTX={'west-gate':(572,1003,604,1021),'east-gate':(1372,1003,1404,1021),'southeast-gate':(1363,1268,1381,1300),'south-gate':(979,1396,997,1428)}
for a,(name,bx) in A.items():
    c=box(*bx); out.append(f'<g id="{a}" data-name="{name}">')
    g=set_precision(floor.intersection(c),1)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>1:
            fn+=1; out.append(f'<path id="floor-{fn}" class="rm-f-floor_built" fill-rule="evenodd" data-layer="floor-L0" d="{poly(p)}"/>')
    if a in CTX:
        x0,y0,x1,y1=CTX[a]; fn+=1
        out.append(f'<path id="floor-{fn}" class="rm-f-floor_built" data-layer="context" data-covered="yes" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>')
    if 1:
        for l in per[a]:
            zone=l.buffer(3.5); best=max(((t.intersection(zone).length,i) for i,t in traced if i not in used),default=(0,''))
            if best[0]>12: i=best[1]; used.add(i); tr=' data-trace="waterways"'
            else: n+=1; i=f'wall-{n}'; tr=''
            out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{tr} d="{d(l.coords)}"/>')
    out.append('</g>')
for a,name in (('basins','Basins'),('walkways','Walkways')):
    out.append(f'<g id="{a}" data-name="{name}">')
    for l in per[a]:
        zone=l.buffer(3.5); i=max((t.intersection(zone).length,i) for i,t in traced if i not in used)[1]; used.add(i)
        out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" data-trace="waterways" d="{d(l.coords)}"/>')
    out.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(len(out),n,len(used))
import json
from shapely.geometry import shape
w=shape(json.load(open('walkable.geojson'))['features'][0]['geometry']).buffer(0)
print('walkable not drawn',[ (round(x.area),[round(v) for v in x.bounds]) for x in w.difference(floor.buffer(1.6)).geoms][:20] if not w.difference(floor.buffer(1.6)).is_empty else 0)
