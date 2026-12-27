import sys; sys.path.insert(0,'scratch')
import pickle, re
from shapely.geometry import *
from shapely.ops import unary_union, linemerge, substring
from shapely import get_parts
W0=pickle.load(open('scratch/W0.pkl','rb')); V=pickle.load(open('scratch/V.pkl','rb'))
P=unary_union([W0.buffer(0.3),V.buffer(-2.5)])
P=P.buffer(-2.5).buffer(5).buffer(-2.5)
P=max(get_parts(P),key=lambda g:g.area)
P=Polygon(P.exterior,[h for h in P.interiors if Polygon(h).area>60])
P=P.simplify(1.8)
P=Polygon([(round(x),round(y)) for x,y in P.exterior.coords],[[(round(x),round(y)) for x,y in h.coords] for h in P.interiors]); print('valid',P.is_valid,'points',len(P.exterior.coords)+sum(len(h.coords) for h in P.interiors),'holes',len(P.interiors))
# ways past the exits: (beyond the line, how far they are drawn)
EX={'kamihr':(box(1080,440,1200,506),box(1112,440,1200,506)),
 'morimar':(box(1380,640,1480,698),box(1380,640,1434,698)),
 'yorcia':(box(1378,1080,1480,1220),box(1378,1080,1480,1152)),
 'cirdas':(box(1250,1150,1350,1280),box(1250,1150,1350,1220)),
 'marjami':(box(800,1285,902,1380),box(858,1285,902,1380)),
 'south-east':(box(1307,1670,1370,1760),box(1307,1670,1370,1742))}
AREAS=[ # first match wins
 ('west-maze',box(400,850,840,1140)),
 ('north-ways',Polygon([(1003,726),(1008,731),(1024,747),(1050,752),(1050,850),(1190,850),(1190,874),(1198,887),(1222,887),(1236,876),(1246,862),(1246,440),(985,440),(985,724)])),
 ('ice-caves',Polygon([(700,600),(985,600),(985,726),(1050,752),(1050,845),(840,1010),(840,850),(700,850)])),
 ('east-arm',Polygon([(1198,905),(1226,905),(1240,922),(1300,930),(1500,930),(1500,1250),(1320,1200),(1320,1060),(1192,1030),(1192,912)])),
 ('middle-hall',box(1000,600,1500,924)),
 ('gate-halls',unary_union([box(780,924,1340,1246),box(780,1100,900,1400),box(1200,1100,1350,1290),box(905,1240,970,1290)])),
 ('south-caves',box(400,400,1700,1900))]
beyond=unary_union([b for b,_ in EX.values()])
main=P.difference(beyond); 
R=lambda c:[(round(x),round(y)) for x,y in c]
def ded(c):
    o=[]
    for p in c:
        if not o or o[-1]!=p: o.append(p)
    return o
def d(c,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in (c[:-1] if close else c))+(' Z' if close else '')
def pd(g): return ' '.join(d(ded(R(r.coords)),True) for r in [g.exterior,*g.interiors])
out={n:[] for n,_ in AREAS}; used=unary_union([]); reg={}
for n,g in AREAS: reg[n]=g.difference(used); used=used.union(g)
fid=[0]; wid=[0]; lid=[0]
def floor(area,g,layer,cls='rm-f-floor_field',extra=''):
    for q in get_parts(g):
        if q.geom_type=='Polygon' and q.area>12:
            fid[0]+=1; out[area].append(f'<path id="floor-{fid[0]}" class="{cls}" data-layer="{layer}"{extra} d="{pd(q)}"/>')
for n in reg: floor(n,main.intersection(reg[n]),'floor-L0')
XA={'kamihr':'north-ways','morimar':'middle-hall','yorcia':'east-arm','cirdas':'gate-halls','marjami':'gate-halls','south-east':'south-caves'}
for k,(b,l) in EX.items(): floor(XA[k],max(get_parts(P.intersection(l)),key=lambda g:g.area),'context',extra=' data-covered="no"')
# traced ids for the walls that run along a traced line
T={m[1]:LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]) for m in re.finditer(r'<path id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read())}
walls=main.boundary.difference(beyond.buffer(0.01)); walls=[g for g in get_parts(line_merge(walls))] if False else list(get_parts(linemerge(walls)))
cand=[]
for n in reg:
    for w in walls:
        g=w.intersection(reg[n]); 
        ls=[q for q in get_parts(g) if q.geom_type=='LineString' and q.length>1]
        if not ls: continue
        for q in get_parts(linemerge(ls)): cand.append((n,q))
taken=set(); names={}
for i,(n,q) in sorted(enumerate(cand),key=lambda t:-t[1][1].length):
    best=None
    for t,l in T.items():
        if t in taken: continue
        s=q.intersection(l.buffer(3)).length
        if s>.5*min(q.length,l.length) and s>.25*q.length and (best is None or s>best[0]): best=(s,t)
    if best: names[i]=best[1]; taken.add(best[1])
for i,(n,q) in enumerate(cand):
    if i in names: id=names[i]
    else: wid[0]+=1; id=f'wall-{wid[0]}'
    c=ded(R(q.coords)); out[n].append(f'<path id="{id}" class="rm-s-wall" data-layer="walls" d="{d(c,c[0]==c[-1])}"/>')
bd=main.boundary
def ledge(area,pts,id=None,layer='walls',ends=True):
    "a line across the floor, its ends put on the walls"
    pts=list(pts)
    if ends is not False:
        for k in ((0,-1) if ends is True else ends):
            v=min((Point(x,y) for r in [main.exterior,*main.interiors] for x,y in r.coords),key=lambda p:p.distance(Point(pts[k])))
            e=v if v.distance(Point(pts[k]))<=6 else bd.interpolate(bd.project(Point(pts[k])))
            print('ledge end',pts[k],'->',(round(e.x),round(e.y)),round(e.distance(Point(pts[k])),1)); pts[k]=(round(e.x),round(e.y))
    if not id: lid[0]+=1; id=f'ledge-{lid[0]}'
    out[area].append(f'<path id="{id}" class="rm-s-wall" data-layer="{layer}" d="{d(pts)}"/>')
exec(open('scratch/ledges.py').read())
s=open('drawing.svg').read(); body=''.join(f'<g id="{n}" data-name="{n.replace("-"," ").capitalize()}">\n'+'\n'.join(v)+'\n</g>\n' for n,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>')); print({n:len(v) for n,v in out.items()}, names)
