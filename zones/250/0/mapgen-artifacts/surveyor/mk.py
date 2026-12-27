import json
nf=lambda b,h,w:{"op":"notfloor","box":b,"h":h,"why":w}
eaves=[
 nf([270,228,296,258],[13.5,17.6],"eaves and porch roofs of the two north-east huts, 3 yalms over the platform at 11"),
 nf([235,280,271,304],[10.2,14.6],"eaves and porch roofs of the two middle huts, 3 yalms over the platform at 8"),
 nf([257,331,293,355],[13.2,17.6],"eaves and porch roofs of the two south huts, 3 yalms over the platform at 11"),
 nf([302,290,326,306],[16.2,20.6],"eaves and porch roof of the east hut, 3 yalms over the platform at 14"),
]
under={"source":"main","box":[261,224,299,269],"h":[7.9,9.9]}
t={"format":"remapster-trim/2","trims":[
 {"name":"street","why":"the whole village: jungle paths, wooden platforms, quay and the rooms of the huts",
  "target":[{"source":"main"},{"source":"sub"}],"exclude":[under],
  "ops":[{"op":"cut","above":2.5,"why":"tree crowns and rock over the paths and tunnels, roofs and ceilings over the huts"},
   {"op":"scenery","box":[232,158,257,195.4],"h":[2.2,9],"why":"the airship at the end of the quay: its deck (in the data only as floor, the hull is not drawn) and its cabin, room 512; the game map draws neither"}]+eaves},
 {"name":"under-platform","why":"the ground under and round the north-east platform, 2.5 yalms below its planks",
  "target":[under],
  "ops":[{"op":"cut","above":1,"why":"the platform, its beams and the two huts on it"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
