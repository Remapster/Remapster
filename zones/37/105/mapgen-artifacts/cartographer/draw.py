# one set of points for the west half; the east half is its mirror about x=1024, the south of a hall about y=884
import re
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
mx=lambda P:[(2048-x,y) for x,y in P]
my=lambda P:[(x,1768-y) for x,y in P]
d=lambda P,z=False:"M"+" L".join(f"{x},{y}" for x,y in P)+(" Z" if z else "")
gateN=[(832,728),(896,728)]
hallNW=[(811,776),(821,776),(832,762),(832,728)]
room=[(811,776),(804,768),(804,756),(800,752),(788,752),(780,740),(756,740),(748,752),(736,752),(732,756),(732,768),(720,776),(720,800),(732,808),(732,820),(736,824),(748,824),(756,831)]
armN=[(756,831),(756,841),(742,852),(708,852)]
gateW=[(708,852),(708,916)]
bay=[(896,728),(896,740),(901,751),(912,756),(960,756),(992,788),(992,852),(1024,852)]
bayS=my(bay)[1:]; bayS=[(896,1044)]+bayS
hallSW=my(hallNW)[:-1]+[(832,1044)]
ledge=[(896,852),(976,852),(992,836)]
blkH=[(811,800),(821,800),(832,814),(832,836),(827,847),(816,852),(794,852),(780,841),(780,831)]
blkR=[(780,831),(788,824),(800,824),(804,820),(804,808),(811,800)]
sx=lambda P:[(1728-x,y) for x,y in P]
twL=[(827,1160),(810,1160),(771,1228),(795,1269),(821,1254),(828,1266),(802,1281),(824,1320)]
tw=twL+sx(twL)[::-1]
pitL=[(848,1174),(829,1188),(806,1228),(821,1254),(828,1266),(842,1291)]
pit=pitL+sx(pitL)[::-1]
out={k:[] for k in("halls","west-hall","east-hall","west-tower","east-tower")}
def wall(g,i,D,extra=""): out[g].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{extra} d="{D}"/>')
ids={"w":dict(gN="t29149",hN="t84c7f",rN="teaf7d",aN="t28669",gW="t966a6",aS="tda870",rS="tdb045",hS="tea177",bN="t0c708",bS="t1e279",kN="t686cd",qN="tb03c1",kS="t55bde",qS="t8e530",gS="t50a32"),
     "e":dict(gN="t15d7a",hN="t0754e",rN="tc6747",aN="tf86eb",gW="t44dce",aS="t797bc",rS="tb60ea",hS="tb1208",bN="t65ca9",bS="t06df1",kN="tb71e4",qN="t020f9",kS="t30056",qS="t2a1ca",gS="t8a672")}
for s,g in(("w","west-hall"),("e","east-hall")):
    m=(lambda P:P) if s=="w" else mx
    I=ids[s]
    for k,P in dict(gN=gateN,hN=hallNW,rN=room,aN=armN,gW=gateW,aS=my(armN),rS=my(room),hS=hallSW,bN=bay,bS=bayS,kN=blkH,qN=blkR,kS=my(blkH),qS=my(blkR)).items(): wall(g,"wall-"+I[k],d(m(P)))
    wall(g,"wall-"+I["gS"],d(m([(827,1044),(852,1044)]))+" "+d(m([(876,1044),(901,1044)])))
    wall(g,"ledge-"+I["bN"],d(m(ledge))); wall(g,"ledge-"+I["bS"],d(m(my(ledge))))
wall("halls","wall-t8b0b1","M1024,852 L1024,872 M1024,896 L1024,916")
for s,g,n in(("w","west-tower",1),("e","east-tower",2)):
    m=(lambda P:P) if s=="w" else mx
    c=864 if s=="w" else 1184
    side=[(827,1044),(827,1160)]
    if s=="w": wall(g,"wall-td3478",d(side)+" "+d(sx(side)))
    else: wall(g,"wall-t01632",d(sx([(2048-1728+0,0)])[:0] or [(1147,1044),(1147,1160)])); wall(g,"wall-tb4abd",d([(1221,1044),(1221,1160)]))
    sh=lambda P:[(x-864+c,y) for x,y in P]
    wall(g,f"wall-{n}01",d(sh(tw)))
    q=sh(pit)
    wall(g,f"wall-{n}02",d(q)+f" L{c+16},1208 A32,32 0 1 1 {c-16},1208 Z",' data-pit="1"')
    wall(g,f"wall-{n}03",d(sh([(848,1120),(848,1174)]))); wall(g,f"wall-{n}04",d(sh([(880,1120),(880,1174)])))
    out[g].insert(0,f'<path id="floor-{n}01" class="rm-f-floor_built" data-layer="floor-L1" d="M{c-16},1160 L{c+16},1160 L{c+16},1208 A32,32 0 1 1 {c-16},1208 Z"/>')
# floor L0: once round the map
west_out=bay[::-1]+gateN[::-1][1:]+hallNW[::-1][1:]+room[1:]+armN[1:]+gateW[1:]+my(armN)[::-1][1:]+my(room)[::-1][1:]+hallSW[1:]+[(827,1044)]+tw+[(901,1044)]+bayS
P=west_out+mx(west_out)[::-1]
P=[p for i,p in enumerate(P) if p!=P[i-1]]
blk=blkH+blkR[1:-1]
from shapely.validation import explain_validity
base_=Polygon(P); assert base_.is_valid,explain_validity(base_)
poly=base_
for h in [f(blk) for f in(lambda q:q,my,mx,lambda q:mx(my(q)))]+[pit,mx(pit)]:
    h=Polygon(h); assert h.is_valid,explain_validity(h); poly=poly.difference(h)
parts=[orient(q) for q in getattr(poly,"geoms",[poly])]; print("L0 pieces",[(round(q.area/64),q.bounds) for q in parts])
co=lambda r:[(int(x),int(y)) for x,y in list(r.coords)[:-1]]
for n,q in enumerate(sorted(parts,key=lambda q:-q.area),1):
    g="halls" if n==1 else "west-tower" if q.centroid.x<1024 else "east-tower"
    out[g].insert(0,f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" d="'+" ".join(d(co(r),True) for r in[q.exterior,*q.interiors])+'"/>')
print("area yalm2",poly.area/64)
names={"halls":"Halls","west-hall":"West Hall","east-hall":"East Hall","west-tower":"West Tower","east-tower":"East Tower"}
base=open("drawing.svg").read()
body="".join(f'<g id="{g}" data-name="{names[g]}">\n'+"\n".join(L)+"\n</g>\n" for g,L in out.items())
open("out/drawing.svg","w").write(base.replace("</svg>",body+"</svg>"))
