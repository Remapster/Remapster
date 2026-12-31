import re
M=lambda p:[(2048-x,y) for x,y in p]
d=lambda p,z=False:"M"+" L".join(f"{x},{y}" for x,y in p)+(" Z" if z else "")
o={"corridor":[],"stage":[],"hall":[]}
def wall(a,i,p,z=False,extra=""):
    o[a].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{extra} d="{d(p,z)}"/>')
# west half of everything; the east half is its mirror about x 1024
cor=[(1002,520),(1002,1002),(1013,1002),(1013,1010)]
back=[(1013,1010),(998,1010)]
pier=[(998,1010),(998,1024),(994,1038),(970,1038),(967,1026),(966,1016)]
stair=[(985,1038),(985,1066),(988,1077),(994,1087),(1003,1094),(1003,1188)]
recess=[(966,1016),(958,1016),(947,1044),(947,1054),(957,1059)]
lip=[(957,1059),(973,1053),(985,1052)]
# hall wall from the recess round to the south, west side, from the traced line
t=re.search(r'id="wall-t876f8".*? d="([^"]+)"',open("walls.svg").read()).group(1)
pts=[tuple(map(int,q.split(","))) for q in re.findall(r"\d+,\d+",t)]
w=pts[pts.index((957,1059)):pts.index((1021,1511))+1]
hallw=w
E=M(w)
full=w+E[::-1]
assert (1027,1511) in full
wall("corridor","wall-t23fd5",cor); wall("corridor","wall-t4d50e",M(cor))
wall("stage","wall-t977b2",back+pier[1:]); wall("stage","wall-t6fa9f",M(back+pier[1:]))
wall("stage","ledge-tfc8ef",stair); wall("stage","ledge-t1dc59",M(stair))
wall("hall","wall-t876f8",recess+full[1:]+M(recess)[::-1][1:])
wall("hall","ledge-1",lip); wall("hall","ledge-2",M(lip))
def pil(cx,cy): 
    return [(cx-13,cy-5),(cx-5,cy-13),(cx+5,cy-13),(cx+13,cy-5),(cx+13,cy+5),(cx+5,cy+13),(cx-5,cy+13),(cx-13,cy+5)]
import math
P={"wall-t24f04":(948,1257),"wall-te004f":(1100,1257),"wall-t166c7":(966,1340),"wall-t38c8c":(1082,1340)}
for i,(x,y) in P.items():
    o["hall"].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="M{x-13},{y} A13,13 0 1 0 {x+13},{y} A13,13 0 1 0 {x-13},{y} Z"/>')
body=[(960,1112),(967,1114),(974,1126),(976,1138),(960,1136),(944,1138),(946,1126),(953,1114)]
arm=[(944,1138),(941,1148),(942,1159),(938,1167)]
R=lambda p,c:[(2*c-x,y) for x,y in p]
wall("hall","wall-t89c92",body,True); wall("hall","wall-tbe842",M(body),True)
for n,p in (("1",arm),("2",R(arm,960)),("3",M(arm)),("4",M(R(arm,960)))): wall("hall","wall-"+n,p)
plat=[(1012,1354),(1012,1381),(1002,1391),(995,1404),(995,1423),(1003,1434),(1016,1441)]
wall("hall","ledge-tacde2",plat+M(plat)[::-1])
# floor: one piece, its edge on the wall lines, solid things out of it
edge=cor+back[1:]+pier[1:]+recess[1:]+full[1:]+M(cor+back[1:]+pier[1:]+recess[1:])[::-1][1:]
circ=lambda x,y:f"M{x-13},{y} A13,13 0 1 0 {x+13},{y} A13,13 0 1 0 {x-13},{y} Z"
fl=" ".join([d(edge,True)]+[circ(*c) for c in P.values()]+[d(body,True),d(M(body),True)])
o["hall"].insert(0,f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{fl}"/>')
o["corridor"].insert(0,'<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="M1002,472 L1046,472 L1046,520 L1002,520 Z"/>')
s=open("drawing.svg").read()
g="".join(f'<g id="{k}" data-name="{n}">\n'+"\n".join(o[k])+"\n</g>\n" for k,n in (("hall","Hall"),("stage","Stage"),("corridor","Corridor")))
open("out/drawing.svg","w").write(s.replace("</svg>",g+"</svg>"))
