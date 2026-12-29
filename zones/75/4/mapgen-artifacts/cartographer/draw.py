from shapely.geometry import box, Polygon
from shapely.ops import unary_union
import re,sys
R=[ # x0,y0,x1,y1, west half; the corridors run on to the chambers' walls
(931,835,989,893),(803,899,861,957),(931,1091,989,1149),(803,1155,864,1213),(864,1155,925,1213),(931,1219,989,1277),
(820,852,931,876),(820,852,844,899),(861,916,908,940),(884,916,908,1132),(835,995,957,1053),(884,1108,931,1132),
(948,1149,972,1219),(884,1213,908,1260),(884,1236,931,1260),(948,893,972,940),(948,916,995,940)]
M=[(995,899,1053,957),(995,1027,1053,1085),(1012,957,1036,1027)]
# walls with an 8 px doorway: from, gap, to; (864, 864) first, as it keeps its ids
V=[(864,852,860,868,876),(931,852,860,868,876),(861,916,924,932,940),(931,1108,1116,1124,1132),(931,1236,1244,1252,1260),(864,1155,1180,1188,1213)]
H=[(899,820,828,836,844),(960,884,892,900,908),(1088,884,892,900,908),(1149,948,956,964,972),(1219,948,956,964,972),(1213,884,892,900,908),(893,948,956,964,972)]
W=[p for x,a,b,c,d in V for p in (((x,a),(x,b)),((x,c),(x,d)))]+[p for y,a,b,c,d in H for p in (((a,y),(b,y)),((c,y),(d,y)))]
E=[tuple((2048-x,y) for x,y in p) for p in W]
C=[((x,y),(x+8,y)) for y in (957,1027) for x in (1012,1028)]
def ring(rs):
    p=unary_union([box(*r) for r in rs]); assert p.geom_type=='Polygon' and not p.interiors
    p=p.simplify(0); c=[(int(x),int(y)) for x,y in p.exterior.coords[:-1]]
    return [c[i] for i in range(len(c)) if not((c[i-1][0]==c[i][0]==c[(i+1)%len(c)][0]) or (c[i-1][1]==c[i][1]==c[(i+1)%len(c)][1]))]
def opened(c,xs):
    "polylines of the ring without the seams at x in xs"
    n=len(c); cut=[i for i in range(n) if c[i][0]==c[(i+1)%n][0] and c[i][0] in xs]
    out=[]
    for k,i in enumerate(cut):
        j=cut[(k+1)%len(cut)]; a=(i+1)%n; l=[c[a]]
        while a!=j: a=(a+1)%n; l.append(c[a])
        out.append(l)
    return out
f=lambda c:' '.join(f'{x},{y}' for x,y in c)
mir=lambda rs:[(2048-c,b,2048-a,d) for a,b,c,d in rs]
MW=[[(1053,924),(1053,899),(995,899),(995,924)],
[(995,932),(995,957),(1012,957),(1012,1027),(995,1027),(995,1085),(1053,1085),(1053,1027),(1036,1027),(1036,957),(1053,957),(1053,932)]]
new=iter(range(9,99)); g=''
for k,(id,name,rs,ls,ids) in enumerate((('west-halls','West Halls',R,opened(ring(R),[995])+W,[1,2,3]),
 ('east-halls','East Halls',mir(R),opened(ring(mir(R)),[1053])+E,[4,5,6]),('middle-halls','Middle Halls',M,MW+C,[7,8])),1):
    g+=f'<g id="{id}" data-name="{name}">\n<polygon id="floor-{k}" class="rm-f-floor_built" data-layer="floor-L0" points="{f(ring(rs))}"/>\n'
    for i,l in enumerate(ls):
        g+=f'<polyline id="wall-{ids[i] if i<len(ids) else next(new)}" class="rm-s-wall_built" data-layer="walls" points="{f(l)}"/>\n'
    g+='</g>\n'
s=open('out/drawing.svg').read()
s=re.sub(r'(</defs>\n).*(</svg>)',lambda m:m[1]+g+m[2],s,flags=re.S)
open('out/drawing.svg','w').write(s); print(g)
