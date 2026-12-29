import re
from shapely.geometry import box, Polygon, LineString, MultiLineString
from shapely.ops import unary_union, linemerge
B=lambda s:[box(*map(int,r.split(','))) for r in s.split()]
# walkway floor, one group per area (x0,y0,x1,y1)
F={
'north-west-hall':"703,815,833,913 719,799,817,929 817,815,865,833 847,791,865,833 847,791,896,809 799,929,817,961 799,943,865,961 847,919,865,961 847,919,896,937 823,943,841,992",
'north-chamber':"896,791,928,809 928,780,992,820 940,768,980,832 951,672,969,768",
'west-walk':"823,992,841,1120 768,1047,823,1065",
'west-chamber':"736,1047,768,1065 672,1036,736,1076 684,1024,724,1088 576,1047,672,1065",
'middle-hall':"896,919,945,937 927,919,945,961 927,943,975,961 959,943,1089,1041 975,927,1073,1057 1073,943,1121,961 1103,919,1121,961 1103,919,1152,937 975,1041,993,1089 951,1071,993,1089 951,1071,969,1120 1055,1041,1073,1089 1055,1071,1121,1089 1079,1071,1097,1120 1103,1047,1121,1089 1103,1047,1152,1065",
'north-east-chamber':"1152,919,1183,937 1183,895,1249,961 1249,919,1280,937",
'north-east-walk':"1280,919,1353,937 1335,800,1353,937",
'east-chamber':"1152,1047,1184,1065 1184,1036,1248,1076 1196,1024,1236,1088 1248,1047,1344,1065",
'south-west-hall':"823,1120,841,1169 799,1151,841,1169 799,1151,817,1217 799,1199,847,1217 831,1199,961,1297 847,1183,945,1313 945,1199,993,1217 975,1151,993,1217 951,1151,993,1169 951,1120,969,1169 927,1297,945,1345 927,1327,993,1345 975,1303,993,1345 975,1303,1024,1321",
'south-walk':"1024,1303,1152,1321",
'south-east-chamber':"1152,1303,1184,1321 1184,1280,1248,1344 1248,1303,1280,1321",
'south-room':"1079,1120,1097,1151 1055,1151,1121,1217 1121,1175,1280,1193",
}
holes=[Polygon(p) for p in ([(847,1217),(863,1217),(863,1199),(889,1199),(889,1241),(847,1241)],
 [(903,1199),(929,1199),(929,1217),(945,1217),(945,1241),(903,1241)],
 [(847,1255),(889,1255),(889,1297),(863,1297),(863,1281),(847,1281)],
 [(903,1255),(945,1255),(945,1281),(929,1281),(929,1297),(903,1297)])]
H={ # the stone halls
'north-west-hall':["648,744 888,744 888,984 648,984"],
'north-chamber':["904,744 1016,744 1016,856 904,856","928,672 992,672 992,728 928,728"],
'west-walk':["776,1024 800,1024 800,1000 864,1000 864,1112 800,1112 800,1088 776,1088"],
'west-chamber':["648,1000 760,1000 760,1112 648,1112","576,1024 632,1024 632,1088 576,1088"],
'middle-hall':["904,872 1144,872 1144,1112 904,1112"],
'north-east-chamber':["1160,872 1272,872 1272,984 1160,984"],
'north-east-walk':["1288,896 1312,896 1312,872 1376,872 1376,960 1288,960","1312,800 1376,800 1376,856 1312,856"],
'east-chamber':["1160,1000 1272,1000 1272,1112 1160,1112","1288,1024 1344,1024 1344,1088 1288,1088"],
'south-west-hall':["776,1128 1016,1128 1016,1368 776,1368"],
'south-walk':["1032,1280 1144,1280 1144,1344 1032,1344"],
'south-east-chamber':["1160,1256 1272,1256 1272,1368 1160,1368"],
'south-room':["1032,1128 1144,1128 1144,1240 1032,1240"],
}
floors={k:unary_union(B(v)) for k,v in F.items()}
floors['south-west-hall']=floors['south-west-hall'].difference(unary_union(holes))
allf=unary_union(list(floors.values()))
assert allf.geom_type=='Polygon',allf.geom_type
print('holes',len(allf.interiors))
# passages stay open
gaps=unary_union([LineString(l).buffer(.4) for l in ([(951.5,672),(968.5,672)],[(1335.5,800),(1352.5,800)],[(576,1047.5),(576,1064.5)],[(1344,1047.5),(1344,1064.5)])])
def lines(g):
    if g.is_empty: return []
    g=linemerge(g) if g.geom_type=='MultiLineString' else g
    return [x for x in (g.geoms if hasattr(g,'geoms') else [g]) if x.geom_type=='LineString' and x.length>1]
def ring_d(r):
    r=Polygon(r).simplify(0).exterior; return pts(list(r.coords)[:-1])+' Z'
def norm(cs):
    o=[]
    for x,y in cs:
        p=(round(x),round(y))
        if o and o[-1]==p: continue
        while len(o)>1 and (o[-1][0]-o[-2][0])*(p[1]-o[-1][1])==(o[-1][1]-o[-2][1])*(p[0]-o[-1][0]): o.pop()
        o.append(p)
    if len(o)>3 and o[0]==o[-1]:
        a,b,c=o[-2],o[0],o[1]
        if (b[0]-a[0])*(c[1]-b[1])==(b[1]-a[1])*(c[0]-b[0]): o=o[1:-1]+[o[1]]
    return o
def pts(cs): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in cs)
def dl(l):
    o=norm(l.coords)
    return pts(o[:-1])+' Z' if o[0]==o[-1] else pts(o)
tr={}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]*)"',open('walls.svg').read()):
    c=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]
    if m[2].strip().endswith('Z'): c.append(c[0])
    tr[m[1]]=LineString(c)
want=[]
edge=allf.boundary.difference(gaps)
for k,f in floors.items():
    for l in lines(edge.intersection(f.boundary.buffer(.01))): want.append((k,'ledge',l))
    for h in H[k]:
        P=[tuple(map(int,p.split(','))) for p in h.split()]
        for l in lines(LineString(P+P[:1]).difference(allf)): want.append((k,'wall',l))
used={};cand=[]
for i,(k,t,l) in enumerate(want):
    b=l.buffer(3)
    for n,g in tr.items():
        o=g.intersection(b).length
        if o>max(12,.5*g.length): cand.append((o,i,n))
seen=set()
for o,i,n in sorted(cand,reverse=True):
    if i in used or n in seen: continue
    used[i]=n;seen.add(n)
ctx={'north-chamber':'951,636,969,672','north-east-walk':'1335,764,1353,800','west-chamber':'540,1047,576,1065','east-chamber':'1344,1047,1380,1065'}
out=[];auto=0;fl=0
for k,f in floors.items():
    out.append(f'<g id="{k}" data-name="{k.replace("-"," ").title()}">')
    d=' '.join([ring_d(f.exterior)]+[ring_d(r) for r in f.interiors])
    out.append(f'<path id="floor-{list(floors).index(k)+1}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
    if k in ctx:
        a,b,c,e=map(int,ctx[k].split(','))
        out.append(f'<path id="floor-{list(floors).index(k)+21}" class="rm-f-floor_built" data-layer="context" data-covered="yes" d="M{a},{b} L{c},{b} L{c},{e} L{a},{e} Z"/>')
    for i,(kk,t,l) in enumerate(want):
        if kk!=k: continue
        if i in used: n=used[i].replace('wall',t)
        else: auto+=1; n=f'{t}-{auto}'
        out.append(f'<path id="{n}" class="rm-s-wall_built" data-layer="walls" d="{dl(l)}"/>')
    out.append('</g>')
s=open('drawing.svg').read().replace('</svg>','\n'.join(out)+'\n</svg>')
open('out/drawing.svg','w').write(s)
print(len(want),'lines',auto,'own ids')
