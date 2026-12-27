import json
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
r=d['features'][0]['geometry']['coordinates']
p=Polygon(r[0],r[1:]).buffer(0)
def rnd(g):
    # smooth nooks, whole px
    return g
s=p.buffer(1.2,join_style=2).buffer(-2.4,join_style=2).buffer(1.2,join_style=2)
print(s.geom_type,p.area/2.56,s.area/2.56,len(s.interiors))
s=s.simplify(1.1)
def R(c):
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o[:-1] if o[0]==o[-1] else o
print('OUTER',len(s.exterior.coords));o=R(s.exterior.coords)
for i,q in enumerate(o): print(i,q,end='  ')
print()
for h in sorted(s.interiors,key=lambda h:-Polygon(h).area): print(round(Polygon(h).area/2.56),R(h.coords))

# ---- drawing ----
import re
from shapely.geometry import LineString
from shapely.geometry.polygon import orient
def find(q): return o.index(q)
def repl(a,b,new):
    global o
    i,j=find(a),find(b); assert i<j; o=o[:i]+new+o[j+1:]
# passages: straight through, at the width of the rock doorway
repl((798,1114),(798,1126),[(795,1114),(795,1126)])
repl((990,1242),(990,1254),[(987,1242),(987,1254)])
repl((1251,1126),(1250,1114),[(1254,1126),(1254,1114)])
o.remove((748,970)); o.remove((1298,1017)); 
def P(q): return ' '.join(f'{x},{y}' for x,y in q)
def D(q): return 'M'+' L'.join(f'{x} {y}' for x,y in q)+' Z'
gaps=[((795,1114),(795,1126)),((890,1216),(902,1216)),((987,1242),(987,1254)),((1254,1126),(1254,1114))]
cuts=[]
for a,b in gaps:
    assert o.index(b)==o.index(a)+1,(a,b); cuts.append(o.index(a))
n=len(o); walls=[]
for k in range(4):
    i=cuts[k]+1; j=cuts[(k+1)%4]
    walls.append(o[i:j+1] if i<=j else o[i:]+o[:j+1])
holes=[R(h.coords) for h in s.interiors]
rocks=[[(1000,1244),(1002,1243),(1004,1243),(1006,1245),(1006,1247),(1003,1248),(1000,1247)],
       [(1010,1257),(1013,1257),(1016,1259),(1016,1262),(1013,1264),(1009,1263),(1008,1260)]]
outer=Polygon(o); assert outer.is_valid
G={}
def add(a,x): G.setdefault(a,[]).append(x)
fp=orient(Polygon(o,holes+rocks)); assert fp.is_valid
add('tunnels','<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" d="%s"/>'%' '.join(D(list(c.coords)[:-1]) for c in [fp.exterior,*fp.interiors]).replace('.0',''))
o=[(1037,1271) if q==(1037,1269) else q for q in o]
walls=[[(1037,1271) if q==(1037,1269) else q for q in w] for w in walls]
outer=Polygon(o); fp=orient(Polygon(o,holes+rocks)); assert fp.is_valid
G={}
add('tunnels','<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" d="%s"/>'%' '.join(D(list(c.coords)[:-1]) for c in [fp.exterior,*fp.interiors]).replace('.0',''))
nw=[0]
def wall(a,q,cls='rm-s-wall',tag='polyline'):
    nw[0]+=1; add(a,f'<{tag} id="wall-{nw[0]}" data-layer="walls" class="{cls}" points="{P(q)}"/>' if tag=='polyline' else f'<path id="wall-{nw[0]}" data-layer="walls" class="{cls}" d="{D(q)}"/>')
for w in walls: wall('tunnels',w)
for h in holes: wall('tunnels',h,tag='polygon')
for h in rocks: wall('south-hall',h,tag='polygon')
for i,(q,a) in enumerate([([(795,1114),(761,1114),(761,1126),(795,1126)],'tunnels'),([(890,1216),(890,1250),(902,1250),(902,1216)],'tunnels'),
    ([(987,1242),(953,1242),(953,1254),(987,1254)],'south-hall'),([(1254,1114),(1288,1114),(1288,1126),(1254,1126)],'tunnels')]):
    add(a,f'<path id="floor-{i+2}" data-layer="context" class="rm-f-floor_field" d="{D(q)}"/>')
# decks: polygon running past the rock, and its open edge lines
decks=[
('north-hall',[(990,781),(1014,781),(1014,800),(1016,800),(1016,808),(990,808)],[[(990,781),(1014,781),(1014,800),(1008,800)],[(990,808),(1016,808)]]),
('north-hall',[(1060,781),(1034,781),(1034,800),(1043,800),(1043,808),(1060,808)],[[(1060,781),(1034,781),(1034,800),(1043,800),(1043,808),(1060,808)]]),
('west-hall',[(750,960),(750,982),(768,982),(768,973),(776,973),(776,960)],[[(750,960),(750,982),(768,982),(768,973),(776,973),(776,960)]]),
('west-hall',[(750,1025),(750,1002),(768,1002),(768,1000),(776,1000),(776,1025)],[[(750,1025),(750,1002),(768,1002),(768,1009)],[(776,1000),(776,1025)]]),
('east-hall',[(1272,960),(1272,973),(1280,973),(1280,982),(1298,982),(1298,960)],[[(1272,960),(1272,973),(1280,973),(1280,982),(1298,982),(1298,960)]]),
('east-hall',[(1298,1025),(1298,1002),(1280,1002),(1280,1000),(1272,1000),(1272,1025)],[[(1298,1025),(1298,1002),(1280,1002),(1280,1009)],[(1272,1000),(1272,1025)]]),
('central-hall',[(990,1048),(1016,1048),(1016,1056),(1014,1056),(1014,1074),(990,1074)],[[(990,1048),(1016,1048)],[(1008,1056),(1014,1056),(1014,1074),(990,1074)]]),
('central-hall',[(1060,1048),(1043,1048),(1043,1056),(1034,1056),(1034,1074),(1060,1074)],[[(1060,1048),(1043,1048),(1043,1056),(1034,1056),(1034,1074),(1060,1074)]]),
('south-hall',[(1060,1240),(1043,1240),(1043,1248),(1034,1248),(1034,1266),(1060,1266)],[[(1060,1240),(1043,1240),(1043,1248),(1034,1248),(1034,1266),(1060,1266)]]),
]
nf=5;nl=0
for a,poly,lines in decks:
    g=Polygon(poly).intersection(fp); assert g.geom_type=='Polygon',(a,g.geom_type)
    nf+=1; add(a,f'<path id="floor-{nf}" data-layer="floor-L1" class="rm-f-floor_built" d="{D(R(g.exterior.coords))}"/>')
    for l in lines:
        c=LineString(l).intersection(fp); assert c.geom_type=='LineString',(a,l,c.wkt)
        nl+=1; q=[(round(x),round(y)) for x,y in c.coords]
        print(a,q)
        add(a,f'<polyline id="ledge-{nl}" data-layer="walls" class="rm-s-wall_built" points="{P(q)}"/>')
base=open('drawing.svg').read()
names={'tunnels':'Tunnels','north-hall':'North Hall','west-hall':'West Hall','central-hall':'Central Hall','east-hall':'East Hall','south-hall':'South Hall'}
body=''.join(f'<g id="{k}" data-name="{v}">\n'+'\n'.join(G[k])+'\n</g>\n' for k,v in names.items())
open('out/drawing.svg','w').write(base.replace('</svg>',body+'</svg>'))
