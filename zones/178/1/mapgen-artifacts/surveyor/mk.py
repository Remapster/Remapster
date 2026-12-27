import json,sys
a,b=float(sys.argv[1]),float(sys.argv[2])
sp=[246,278,266,298]
nf=[]
for n,bx in [("north-west hall",[180,178,188,206]),("north-east hall",[324,178,332,206]),("south-west hall",[146,324,174,332]),("south-east hall",[338,324,366,332]),("north oval room",[258,256,270,272]),("south oval room",[242,304,254,320])]:
    nf.append({"op":"notfloor","box":bx,"h":[-12,-1],"why":f"bottom of the pit in the {n}: people walk at height -0.1, on a floor the game does not draw"})
for w,bx in [("south of the ramps",[100,226,412,400]),("north of the ramps",[100,130,412,208]),("between the two ramps",[178,208,334,226])]:
    nf.append({"op":"notfloor","box":bx,"h":[2.4,19],"why":f"sloping wall faces, wall ledges, door frames, pillar feet and fountain tops {w}; the floor there ends at 2.1"})
d={"format":"remapster-trim/2","trims":[
 {"name":"halls","why":"the halls and corridors of the shrine, with the landing and the first quarter of the central spiral",
  "target":[{"source":"main","h":[-4.2,2.3]},
   {"source":"main","box":[164,210,178,226],"h":[2.3,9.0]},{"source":"main","box":[334,210,348,226],"h":[2.3,9.0]}]
   +[{"source":"main","box":b,"h":[2.3,5.0]} for b in ([210,242,222,254],[290,242,302,254],[210,322,222,334],[290,322,302,334])],
  "ops":[{"op":"cut","above":a,"why":"ceilings and the walls that lean in over the halls and corridors"}]+nf},
 {"name":"spiral-middle","why":"the second turn of the central spiral, under the landing",
  "target":[{"source":"main","box":b,"h":h} for b,h in (([256,278,266,288],[-8.6,-3.8]),([256,288,266,298],[-12.6,-7.4]),([246,288,256,298],[-16.6,-11.4]),([246,278,256,288],[-20.2,-15.4]))],
  "ops":[{"op":"cut","above":b,"why":"the landing and the first turn over it"}]},
 {"name":"spiral-bottom","why":"the last turn of the central spiral, down to the passage to map 178/15",
  "target":[{"source":"main","box":b,"h":h} for b,h in (([256,278,266,288],[-24.6,-19.8]),([256,288,266,298],[-28.6,-23.4]),([246,288,256,298],[-32.6,-27.4]),([246,278,256,288],[-36.5,-31.4]))],
  "ops":[{"op":"cut","above":b,"why":"the two turns over it"}]}]}
json.dump(d,open('out/trim.json','w'),indent=1)
