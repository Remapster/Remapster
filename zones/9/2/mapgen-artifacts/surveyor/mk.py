import json
S=[240.3,240.3,271.7,271.7]
N=[205,205,340,242]; So=[205,270,340,305]
nf=lambda box,h,why:{"op":"notfloor","box":box,"h":h,"why":why}
notfloor=[
 nf(S,[0.9,20],"rafters, ledges and parapet tops high in the round shaft; nobody gets up there"),
 nf(S,[-0.9,-0.7],"an invisible slab across the open shaft: nothing is drawn there and both stairs pass through it"),
 nf(S,[-16.9,-16.7],"an invisible slab across the open shaft beside the platform: nothing is drawn there"),
 nf([205,205,302.4,305],[13.5,16.5],"tops and roof rims of the walls of the side rooms"),
 nf([205,238,302.4,274],[3.8,4.2],"door lintels of the side rooms"),
 nf([241.4,209,270.6,238.6],[-12.2,0.3],"door lintels, wall tops and roof rims of the north rooms"),
 nf([241.4,273.4,270.6,303],[-12.2,0.3],"door lintels, wall tops and roof rims of the south rooms"),
 nf([302.4,236.6,316.6,251.5],[3,5.9],"arch and pillar tops in the entrance corridor"),
]
for x,y in((212.6,212.6),(286,212.6),(212.6,286.2),(286,286.2)):
  notfloor.append(nf([x,y,round(x+13.4,1),round(y+13.2,1)],[-4.2,-2.1],"arch and pillar tops at the corridor corner"))
m=lambda h,box=None:{"source":"main","h":h,**({"box":box} if box else {})}
t={"format":"remapster-trim/1","layers":[
 {"name":"upper","why":"the whole place from above: the entrance, all rooms and corridors, and the two curved stairs of the round shaft",
  "target":[m([-1,21],[302.4,180,340,256]),m([-8.5,0.5],[205,205,302.4,305]),
            m([-17,-3],N),m([-17,-3],So),m([-7.5,0.5],S)]+[m([-17,-15.2],b) for b in ([244.5,242,251.4,244.4],[260.6,242,267.5,244.4],[244.5,267.6,251.4,270],[260.6,267.6,267.5,270])],
  "ops":[{"op":"cut","above":3,"why":"ceilings of the rooms, corridors and shaft"}]+notfloor},
 {"name":"lower","why":"the storey at -16: north and south rooms, the two rooms under the side rooms, and the platform, balconies and lower half of the stairs of the shaft",
  "target":[m([-17,-3],[205,205,340,240.3]),m([-17,-3],[205,271.7,340,305]),m([-17,-7.4],[205,240,302.4,272])],
  "ops":[{"op":"cut","above":3,"why":"the upper half of the stairs, side rooms and ceilings over the lower storey"},
         {"op":"cut","h":-2.9,"why":"the side rooms and entrance at 0, which the upper layer shows"}]},
 {"name":"bottom","why":"the floor of the round shaft at -32",
  "target":[m([-33,-20])],
  "ops":[{"op":"cut","above":3,"why":"the platform, stairs and ceiling over the shaft floor"},
         {"op":"cut","h":-20,"why":"the rooms at -16 around the shaft, which the lower layer shows"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
