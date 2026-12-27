import sys, json, re, os
import numpy as np, shapely
from shapely.geometry import shape, Point, Polygon, LineString, box
os.chdir('.'); sys.path.insert(0,'.')
import measure as M
LAY='islands'
def poly(f,k,o,m): return M.mask_polygon(m,k,o)
def parts(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
def oc(g,r): return g.buffer(-r).buffer(2*r).buffer(-r)
def d(ring,close=True):
    pts=[]
    for x,y in ring:
        q=(round(x),round(y))
        if not pts or q!=pts[-1]: pts.append(q)
    if close and pts[0]==pts[-1]: pts=pts[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
def cell(p): return f"{chr(65+int((p.x-64)//128))}-{int((p.y-64)//128)+1}"
out=[];nw=nf=0
def wall(dd,extra=''):
    global nw; nw+=1
    return f'<path id="wall-{nw}" class="rm-s-wall" data-layer="walls"{extra} d="{dd}"/>'
gj=json.load(open('walkable.geojson'))
W=shapely.union_all([shape(f['geometry']).buffer(0) for f in gj['features']]).buffer(.6).buffer(-.6)
isl=[]
for p in sorted(parts(W),key=lambda p:-p.area)[:16]:
    x0,y0,x1,y1=p.bounds
    f,k,o=M.heights(LAY,x0-6,y0-6,x1+6,y1+6)
    lab=M.floors(f,1.0); ids,n=np.unique(lab[lab>=0],return_counts=True)
    turf=poly(f,k,o,lab==ids[n.argmax()])
    turf=shapely.union_all([Polygon(q.exterior) for q in parts(turf)])
    turf=turf.buffer(-.7).buffer(.7)
    turf=max(parts(turf),key=lambda q:q.area)
    g=Polygon(p.exterior).intersection(turf)
    print('turf share',round(g.area/p.area,2),[round(v) for v in p.bounds])
    g=max(parts(g),key=lambda q:q.area)
    g=max(parts(g.buffer(-1.5).buffer(1.5)),key=lambda q:q.area)
    if g.distance(Point(428,1328))<5: g=g.intersection(box(0,0,2048,1329)).union(box(422,1318,449,1330))
    g=max(parts(g.buffer(1.2).buffer(-1.2)),key=lambda q:q.area)
    isl.append(Polygon(g.exterior).simplify(1.1))
seen={}
for g in sorted(isl,key=lambda g:(g.centroid.x)):
    c=cell(g.representative_point()); seen[c]=seen.get(c,0)+1
    s=c+('' if seen[c]==1 else ' '+'ab'[seen[c]-1])
    nf+=1; dd=d(g.exterior.coords)
    print(s,[round(v) for v in g.bounds],len(g.exterior.coords),round(g.area))
    out.append(f'<g id="island-{s.lower().replace(" ","-")}" data-name="Island {s}">\n<path id="floor-{nf}" class="rm-f-floor_field" data-layer="floor-L0" d="{dd}"/>\n{wall(dd)}\n</g>')
# central land
U=' data-unreached="1"'
f,k,o=M.heights(LAY,860,930,1640,1420)
step=2; f=f[::step,::step]; k=k/step
f[f>38]=np.nan
for a,b,c,e in ((1009,930,1040,975),(1604,1359,1630,1375),(1080,1249,1151,1290),(1202,1249,1262,1290)):
    f[max(0,int((b-o[1])*k)):int((e-o[1])*k),int((a-o[0])*k):int((c-o[0])*k)]=np.nan
def lev(h,r,tol,mn):
    g=oc(poly(f,k,o,np.nan_to_num(f,nan=-999)>h),r)
    return [Polygon(p.exterior,[i for i in p.interiors if Polygon(i).area>=mn]).simplify(tol) for p in parts(g) if p.area>=mn]
cut=LineString([(940,1248),(1152,1248),(1152,1280),(1200,1280)]).union(LineString([(1212,1248),(1264,1248)])).union(LineString([(1330,1248),(1344,1248),(1344,1280),(1376,1280),(1376,1344),(1408,1344),(1408,1376),(1472,1376),(1472,1408),(1522,1408)])).buffer(4)
land=[p for p in lev(-5,2.0,1.4,150)]
main=max(land,key=lambda p:p.area)
lines=[]
def add(ring,why):
    l=LineString(ring.coords).difference(cut)
    l=shapely.line_merge(l) if l.geom_type!='LineString' else l
    for q in getattr(l,'geoms',[l]):
        if q.length>25: lines.append((q,why))
add(main.exterior,'coast')
ring=Polygon([(1070,1105),(1098,1102),(1129,1102),(1136,1097),(1134,1075),(1164,1070),(1172,1079),(1170,1133),(1141,1138),(1136,1165),(1109,1168),(1103,1141),(1079,1138),(1069,1129)])
lines.append((LineString(ring.exterior.coords),'ring'))
u=poly(f,k,o,np.nan_to_num(f,nan=-999)>2).intersection(ring.buffer(-6))
u=max(parts(oc(u,3)),key=lambda q:q.area).simplify(1.4); print('rock',u.area,u.bounds)
lines.append((LineString(u.exterior.coords),'rock'))
bay=poly(f,k,o,np.nan_to_num(f,nan=-999)>-20).intersection(box(1388,1004,1464,1076)).difference(main.buffer(5))
bay=max(parts(oc(bay,2.5)),key=lambda q:q.area).simplify(1.4); print('bay rock',bay.area,bay.bounds)
lines.append((LineString(bay.exterior.coords),'bay rock'))
hullish=Polygon(main.exterior)
for p in land:
    if p is not main: print('other',[round(v) for v in p.bounds],round(p.area), hullish.contains(p.representative_point()))
for h,mn,r in ((8,1200,4),(26,900,4)):
    for p in lev(h,r,1.6,mn):
        if not hullish.buffer(3).contains(p.representative_point()): continue
        print('hill',h,[round(v) for v in p.bounds],round(p.area),len(p.interiors))
        if ring.contains(p.representative_point()): continue
        add(p.exterior,f'hill{h}')
lines=[l for l in lines if not (l[0].length<80 or (l[1]=='hill8' and l[0].bounds[1]>1190 and l[0].bounds[2]<1340))]
for l in lines: print(l[1],[round(v) for v in l[0].bounds],round(l[0].length),l[0].is_ring)
gm=[[(945,1248),(948,1258),(938,1272),(915,1282),(905,1296),(882,1309),(884,1322),(902,1334),(920,1342),(912,1362),(882,1368),(860,1374),(836,1390)],
[(1040,1356),(1030,1332),(1012,1316),(1008,1296),(1012,1272),(1030,1267),(1046,1270),(1060,1262),(1072,1274),(1078,1290),(1100,1302),(1106,1318)]]
ends=[e for l,w in lines if w=='coast' for e in (l.coords[0],l.coords[-1])]
gm[0]=[min(ends,key=lambda e:(e[0]-945)**2+(e[1]-1246)**2)]+gm[0][1:]
print(gm[0][0],[ (q.contains(Point(428,1328)),q.contains(Point(672,1036))) for q in isl if q.distance(Point(428,1328))<3 or q.contains(Point(672,1036))])
for n,(l,w) in enumerate(lines):
    if w!='coast': continue
    c=[tuple(q) for q in l.coords]
    if c[0]==gm[0][0]: c=c[::-1]
    if c[-1]==gm[0][0]:
        if c[0][1]>1400: c=c[1:]
        lines[n]=(LineString(c+gm[0][1:]),w); print('coast joined'); break
gm=gm[1:]
body=[wall(d(l.coords,l.is_ring),U) for l,_ in lines]+[wall(d(x,False),U) for x in gm]
out.append('<g id="central-land" data-name="Central land">\n'+'\n'.join(body)+'\n</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))

boxes=[[round(g.bounds[0])-2,round(g.bounds[1])-2,round(g.bounds[2])+2,round(g.bounds[3])+2] for g in isl]
H=[{"id":f"island-{i+1}","for":["decorator","reviewer"],"meant":True,"text":"One of the 16 floating islands. No way on foot joins them in the data, so a closed rim with no opening is right.","applies_to":{"box":b}} for i,b in enumerate(boxes)]
H+=[{"id":"central-land","for":["decorator","reviewer"],"text":"Scenery nobody reaches and without floor in the data: only its coast, hill feet and inner cliffs are drawn, with paler lines and no floor (F-03, F-04). The game map tints its low ground like the islands; leaving that out is on purpose, so that the walkable islands stand out. The game map's second line along the hills is left out.","applies_to":{"box":[830,935,1625,1410]}},
{"id":"south-lines","for":["decorator","reviewer"],"text":"The coast south-west of 946,1244 and the open line round 1050,1300 follow the game map alone: the geometry of this map is cut off at y 1248. The other open line ends in the south also stop at that cut, as the game map lets its lines run out.","applies_to":{"box":[830,1240,1525,1410]}},
{"id":"rocks-left-out","for":["decorator","reviewer"],"text":"The floating rocks, the wooded block at 520,1100 to 760,1364 and the island at 448,1352 to 520,1508 have no floor here and are not on the game map, so they are not drawn.","applies_to":{"box":[350,650,1800,1510]}},
{"id":"rims","for":["reviewer"],"text":"Each island's line is the edge of the turf people walk on, so the rocky slope outside it, up to about 10 px wide, is left out. The small notches in the rims are cracks 5 to 10 yalm deep with a loose rock in them; walkable.geojson covers them, the game map draws them as notches too. The brief's upper-level pieces are turf or rim rocks and are drawn as one floor-L0. Most drops that svgq finish still reports on the islands lie within 5 px of the rim; the sampled ones farther in are uneven slopes of 1 to 3 yalm.","applies_to":{"box":[350,700,1700,1340]}},
{"id":"stone-platform","for":["decorator","reviewer"],"text":"The geomagnetic fount stands at the south edge of a small paved platform, about 27 by 10 px. It is drawn as part of the natural floor, being so small, and its south edge is set 2 px out so that the marker lies on floor.","applies_to":{"box":[418,1314,452,1334]}},
{"id":"zone-markers","for":["decorator","reviewer"],"text":"The two zone markers of the brief, at 655,1097 and 1764,1105, lie in the open air and not on an island. The brief lists no exit, so no rim is opened for them.","applies_to":{"box":[640,1080,1780,1120]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 29/2, round r0

There were no remarks and no findings.

- **Islands**: all 16 are drawn as plain natural floor inside one closed rim. The rim is the edge of the connected turf within the walkable floor, smoothed, and checked against the texture map and the game map.
- **Notches**: the cracks round loose rocks at the rims are cut out of the floor, as on the game map, although walkable.geojson covers them.
- **Central land**: coast, hill feet, two mesas, the central hole and the north-east bay with their rocks, from the height map. Nobody reaches it and the data has no floor there, so it has pale lines and no floor.
- **From the game map alone**: the south-west coast below y 1248 and one open line round 1050,1300. The geometry of this map ends there.
- **Left out**: floating rocks, the wooded block in the west, the island at 121,348, and the second line the game map draws along the hills.

## Unsure

- Whether the central land should have the floor colour, as its low ground has on the game map.
- Whether the flat invisible sheets are floor. I followed the surveyor and ended the floor at the rim.
- Whether the loose rocks in the notches can be stood on; they are left out of the floor.
- What the two zone markers in the open air mean; the brief lists no exits.
""")
