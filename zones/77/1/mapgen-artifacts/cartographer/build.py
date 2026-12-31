import re
from shapely.geometry import box, Polygon, LineString, MultiLineString
from shapely.ops import unary_union, linemerge
A={}
def P(*p): return Polygon(p)
for n,x,y in [("f7",752,792),("h7",912,792),("i7",1072,792),("e8",592,952),("f8",752,952),("i8",1072,952),("f9",752,1112),("h9",912,1112),("i9",1072,1112)]:
    A["chamber-"+n]=("Chamber "+n[0].upper()+"-"+n[1],box(x,y,x+144,y+144))
A["bend-north-west"]=("Bend north-west",P((634,834),(738,834),(738,894),(692,894),(692,938),(634,938)))
A["bend-south-west"]=("Bend south-west",P((634,1214),(738,1214),(738,1154),(692,1154),(692,1110),(634,1110)))
A["hall-north"]=("Hall north",unary_union([box(830,550,1138,698),box(954,698,1014,776)]))
A["hall-south"]=("Hall south",unary_union([box(830,1350,1138,1498),box(954,1272,1014,1350)]))
A["hall-east"]=("Hall east",unary_union([box(1310,870,1458,1178),box(1232,994,1310,1054)]))
D=[] # (box, mid line)
H=lambda x0,x1,yc:D.append((x0,yc-8,x1,yc+8,'h',x0//1))
V=lambda y0,y1,xc:D.append((xc-8,y0,xc+8,y1,'v',0))
for y in (864,1184):
    H(738,752,y);H(896,912,y);H(1056,1072,y)
H(736,752,1024);H(1216,1232,1024)
V(938,952,664);V(1096,1110,664)
for x in (824,1144): V(936,952,x);V(1096,1112,x)
V(776,792,984);V(1256,1272,984)
assert len(D)==16
mouth=[]
G0={a:g for a,(n,g) in A.items()}
for x0,y0,x1,y1,k,_ in D:
    if k=='h':
        m={738:744}.get(x0,(x0+x1)//2); parts=[box(x0,y0,m,y1),box(m,y0,x1,y1)]; mouth.append(LineString([(m,y0),(m,y1)]))
    else:
        m={938:944,1096:1104}.get(y0,(y0+y1)//2); parts=[box(x0,y0,x1,m),box(x0,m,x1,y1)]; mouth.append(LineString([(x0,m),(x1,m)]))
    for p in parts:
        for a,(n,g) in A.items():
            if G0[a].intersection(p).length>=15.9: A[a]=(n,unary_union([g,p])); break
        else: raise SystemExit(f"orphan {p}")
M=unary_union(mouth)
tr=dict(re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',open("walls.svg").read()))
cols={"hall-north":["t7294a","t24b6a","t33609","tb0bf7"],"hall-south":["tbaaf4","t777d0","t77a54","t4ec80"],"hall-east":["tae39e","te2c71","t80a17","tb2ca0"]}
main={"hall-north":"wall-tf683c","hall-south":"wall-t07b0a","hall-east":"wall-t5c59a","bend-north-west":"wall-t10298","bend-south-west":"wall-t83a06"}
part={"chamber-h7":[("wall-tc6f41","948,900 948,828 1020,828 1020,900"),("wall-t32211","984,864 984,936")],
"chamber-f7":[("wall-t99b16","788,828 788,900 860,900 860,828"),("wall-tda68d","824,792 824,864")],
"chamber-f9":[("wall-tca2c1","788,1220 788,1148 860,1148 860,1220"),("wall-t1c362","824,1184 824,1256")],
"chamber-h9":[("wall-tdc8a3","948,1148 948,1220 1020,1220 1020,1148"),("wall-t0f180","984,1112 984,1184")],
"chamber-e8":[("wall-t3ee6e","628,988 700,988 700,1060 628,1060"),("wall-t9bf67","592,1024 664,1024")]}
f=lambda c:" ".join(f"{int(round(x))},{int(round(y))}" for x,y in c)
out=[];n=0;k=0
for a,(name,g) in A.items():
    g=g.simplify(0); g=Polygon(g.exterior)
    d="M"+" L".join(f(g.exterior.coords[:-1]).split())+" Z"
    for c in cols.get(a,[]):
        pts=re.findall(r"[-\d]+,[-\d]+",tr["wall-"+c]); d+=" M"+" L".join(pts)+" Z"
    out.append(f'<g id="{a}" data-name="{name}">')
    k+=1
    out.append(f'<path id="floor-{k}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
    for id,p in part.get(a,[]): out.append(f'<polyline id="{id}" class="rm-s-wall_built" data-layer="walls" points="{p}"/>')
    for c in cols.get(a,[]): out.append(f'<path id="wall-{c}" class="rm-s-wall_built" data-layer="walls" d="{tr["wall-"+c]}"/>')
    out.append("</g>")
U=unary_union([Polygon(g.exterior) for _,g in A.values()]); assert U.geom_type=="Polygon"
out.append('<g id="outer-walls" data-name="Outer walls">')
for r in [U.exterior,*U.interiors]:
    n+=1; c=list(Polygon(r).simplify(0).exterior.coords)[:-1]
    if (c[0][0]==c[1][0]==c[-1][0]) or (c[0][1]==c[1][1]==c[-1][1]): c=c[1:]
    print(n,len(c),Polygon(c).bounds)
    out.append(f'<polygon id="wall-{n}" class="rm-s-wall_built" data-layer="walls" points="{f(c)}"/>')
out.append("</g>")
s=open("drawing.svg").read()
open("out/drawing.svg","w").write(s.replace("</svg>","\n".join(out)+"\n</svg>"))
