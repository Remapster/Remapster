"""Floor from the walkable data, smoothed; one closed line per edge, floor and walls share points."""
import json,re
import numpy as np
from scipy.ndimage import gaussian_filter1d
from shapely.geometry import shape,Polygon,LineString
g=json.load(open('walkable.geojson'))
P=max((shape(f['geometry']) for f in g['features']),key=lambda p:p.area)
P=Polygon(P.exterior,[r for r in P.interiors if Polygon(r).area>100])
q=P.buffer(-3).buffer(3)
if q.geom_type!='Polygon': q=max(q.geoms,key=lambda a:a.area)
q=q.buffer(3).buffer(-3)
def smooth(r,s,tol):
    L=LineString(r.coords);n=int(L.length)
    a=np.array([L.interpolate(i*L.length/n).coords[0] for i in range(n)])
    a=gaussian_filter1d(a,s,axis=0,mode='wrap')
    k=int(np.argmin(a[:,1])); a=np.roll(a,-k,axis=0)
    c=list(LineString(np.vstack([a,a[:1]])).simplify(tol).coords)
    o=[]
    for x,y in c:
        p=(round(x),round(y))
        if not o or o[-1]!=p:o.append(p)
    return o[:-1] if o[0]==o[-1] else o
rings=[]
for r in [q.exterior]+list(q.interiors):
    A=Polygon(r).area
    if A<100: continue
    rings.append(smooth(r,1.5 if A<400 else 2.2,0.7 if A<400 else 1.0))
PITS={'west':[[(651,1033),(654,1036),(658,1041),(659,1048),(652,1048),(648,1043),(648,1037)],[(657,1030),(662,1030),(666,1035),(665,1039),(661,1036)]],
'north':[[(905,1034),(911,1032),(917,1032),(921,1036),(921,1043),(916,1043),(910,1040)],[(906,1044),(911,1046),(918,1047),(914,1051),(907,1050)]],
'south':[[(905,1258),(910,1256),(912,1260),(913,1265),(912,1272),(907,1270),(904,1265)],[(917,1256),(921,1258),(924,1264),(922,1271),(918,1272),(919,1264)]],
'east':[[(1199,1224),(1205,1224),(1208,1229),(1207,1236),(1204,1241),(1200,1236),(1199,1230)],[(1190,1226),(1193,1225),(1194,1233),(1196,1241),(1191,1239),(1188,1232)]]}
# tunnels: box whose ring points go, the two mouth points, then the outline from the first mouth point to the second
TUN=[('northeast-glade',(1034,912,1052,924),[(1037,921),(1036,909),(1041,902),(1055,899),(1057,906),(1046,910),(1046,921)]),
('southwest-glade',(711,1252,729,1262),[(715,1254),(715,1266),(720,1273),(734,1278),(737,1271),(725,1265),(725,1254)])]
gaps=[]
for _,b,t in TUN:
    r=rings[0]; ins=[i for i,(x,y) in enumerate(r) if b[0]<=x<=b[2] and b[1]<=y<=b[3]]
    print('mouth',[r[i] for i in range(ins[0]-2,ins[-1]+3)])
    pr=r[ins[0]-1]; m=[t[0],t[-1]]
    if np.hypot(pr[0]-m[1][0],pr[1]-m[1][1])<np.hypot(pr[0]-m[0][0],pr[1]-m[0][1]): m=m[::-1]
    rings[0]=r[:ins[0]]+m+r[ins[-1]+1:]; gaps.append(tuple(m))
AREAS=[('north-glade','North glade',(0,0,2048,830)),('west-loop','West loop',(0,830,800,1054)),
('southwest-glade','Southwest glade',(0,1054,735,1290)),
('middle-glade','Middle glade',(735,960,893,1140)),
('northeast-glade','Northeast glade',(893,880,1100,1140)),
('center-west','Central way, west',(735,1140,1000,1280)),
('south-glade','South glade',(0,1280,1000,1480)),
('south-way','South way',(1000,1310,1200,1480)),
('center-east','Central way, east',(1000,1140,1200,1310)),
('southeast-glade','Southeast glade',(1240,1400,1450,1640)),
('east-clearing','East clearing',(1385,1140,1560,1280)),
('east-glade','East glade',(0,0,2048,2048))]
def area(x,y):
    for i,_,b in AREAS:
        if b[0]<=x<b[2] and b[1]<=y<b[3]: return i
d=lambda p,z=True:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
W={a[0]:[] for a in AREAS}; n=[0]
def wall(ar,dd,extra=''):
    n[0]+=1; W[ar].append(f'<path id="wall-{n[0]}" class="rm-s-wall" data-layer="walls"{extra} d="{dd}"/>')
o=rings[0]; lab=[area(*p) for p in o]
# short runs of another area join the run before
cuts=[i for i in range(len(o)) if lab[i]!=lab[i-1]]
runs=[(cuts[j],cuts[(j+1)%len(cuts)]) for j in range(len(cuts))]
i0=0
merged=[]
for a,b in runs:
    ln=(b-a)%len(o)
    if ln<4 and merged: merged[-1]=(merged[-1][0],b)
    else: merged.append((a,b))
for a,b in merged:
    m=(b-a)%len(o); pts=[o[(a+k)%len(o)] for k in range(m+1)]; part=[pts[0]]
    for p,c in zip(pts,pts[1:]):
        if (p,c) in gaps: wall(lab[a],d(part,False)); part=[c]
        else: part.append(c)
    wall(lab[a],d(part,False))
for r in rings[1:]:
    c=Polygon(r).representative_point(); wall(area(c.x,c.y),d(r))
for j,(ar,_,t) in enumerate(TUN):
    W[ar].append(f'<path id="floor-{j+2}" class="rm-f-paper" data-layer="floor-L0" d="{d(t)}"/>')
    n[0]+=1; W[ar].append(f'<path id="wall-{n[0]}" class="rm-s-trail" data-layer="walls" d="{d(t,False)}"/>')
for k,ls in PITS.items():
    for l in ls: wall(area(*l[0]),d(l),' data-pit="1"')
floor=' '.join(d(r) for r in rings+[l for v in PITS.values() for l in v])
s=open('drawing.svg').read()
body='<g id="forest-floor" data-name="Forest floor">\n<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="'+floor+'"/>\n</g>\n'
for i,nm,_ in AREAS: body+=f'<g id="{i}" data-name="{nm}">\n'+'\n'.join(W[i])+'\n</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
F=Polygon(rings[0],rings[1:])
print(F.is_valid,F.area,P.difference(F).area,F.difference(P).area,[len(r) for r in rings],{k:len(v) for k,v in W.items()})
for a in getattr(P.difference(F.buffer(2.5)),'geoms',[]): 
    if a.area>4: print('lost',[round(v) for v in a.bounds],round(a.area))
D=F.difference(P.buffer(2.5))
for a in getattr(D,'geoms',[D]):
    if a.area>4: print('added',[round(v) for v in a.bounds],round(a.area))
for v in PITS.values():
    for l in v: assert Polygon(l).is_valid and F.contains(Polygon(l)),l

import shapely
for l in open('brief.md'):
    m=re.match(r'\| (\w+) \| \((\d+), (\d+)\) \|',l)
    if m and not F.contains(shapely.Point(int(m[2]),int(m[3]))): print('marker off floor',l.strip())
