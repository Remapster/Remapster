import json,sys
a,b=float(sys.argv[1]),float(sys.argv[2])
sp=[246,278,266,298]
nf=[]
for n,bx in [("north-west",[152,152,168,180]),("north-east",[344,152,360,180]),("west",[120,344,148,360]),("south",[232,348,248,376]),("east",[364,344,392,360])]:
    nf.append({"op":"notfloor","box":bx,"h":[9.7,14.5],"why":f"top of the bulging wall and pillars of the {n} entrance hall, about 10 yalms up with no way to it"})
for n,bx in [("north-west hall",[180,178,188,206]),("north-east hall",[324,178,332,206]),("south-west hall",[146,324,174,332]),("south-east hall",[338,324,366,332]),("north oval room",[258,256,270,272]),("south oval room",[242,304,254,320])]:
    nf.append({"op":"notfloor","box":bx,"h":[-12,-1],"why":f"bottom of the pit in the {n}: people walk at height -0.1, on a floor the game does not draw"})
d={"format":"remapster-trim/2","trims":[
 {"name":"halls","why":"the halls and corridors of the shrine, with the landing and the first quarter of the central spiral",
  "target":[{"source":"main","h":[-4.2,1.5]},
   {"source":"main","box":[164,210,178,226],"h":[1.5,9.0]},{"source":"main","box":[334,210,348,226],"h":[1.5,9.0]}]
   +[{"source":"main","box":b,"h":[1.5,5.0]} for b in ([210,242,222,254],[290,242,302,254],[210,322,222,334],[290,322,302,334])],
  "ops":[{"op":"cut","above":a,"why":"ceilings and the walls that lean in over the halls and corridors"}]+nf},
 {"name":"spiral-middle","why":"the second turn of the central spiral, under the landing",
  "target":[{"source":"main","box":sp,"h":[-20.2,-3.8]}],
  "ops":[{"op":"cut","above":b,"why":"the landing and the first turn over it"}]},
 {"name":"spiral-bottom","why":"the last turn of the central spiral, down to the passage to map 178/15",
  "target":[{"source":"main","box":sp,"h":[-36.5,-19.8]}],
  "ops":[{"op":"cut","above":b,"why":"the two turns over it"}]}]}
json.dump(d,open('out/trim.json','w'),indent=1)
