import json
def nf(names,h,why): return {"op":"notfloor","names":names,"h":h,"why":why}
common=[
 {"op":"notfloor","names":["ado_gld01r1"],"why":"the tiled roofs of the two coalition halls"},
 {"op":"notfloor","names":["gld_tenjyou","gld_ceil"],"why":"the upper side of the two halls' ceilings"},
 {"op":"notfloor","box":[185,226,212,246],"h":[7.4,8.6],"why":"the cornice of the Peacekeepers' hall under its eaves"},
 {"op":"notfloor","box":[185,280,212,300],"h":[7.4,8.6],"why":"the cornice of the Scouts' hall under its eaves"},
]
t={"format":"remapster-trim/2","trims":[
 {"name":"street","why":"the streets, the two coalition halls' ground floor, the ramp and the esplanade, with roofs and upper storeys off",
  "target":[{"source":"main","level":0},{"source":"main","box":[177,221,184,228],"h":[-1,1]}],
  "exclude":[{"source":"main","box":[174,190,192,240],"h":[-9,-3]}],
  "ops":[{"op":"cut","above":3,"why":"roofs, arcades and upper storeys over the street"},
   {"op":"drop","names":["ado_gld01r1","gld_tenjyou","gld_ceil"],"why":"roofs and ceilings of the two coalition halls, which the cut leaves in pieces"},
   {"op":"keep","names":["slop70","slop71"],"why":"the road up to the castle, which the game map draws"}]+common},
 {"name":"quay","why":"the low quay and the way to Rala Waterways that runs under the street",
  "target":[{"source":"main","box":[174,190,192,240],"h":[-9,-3]}],
  "ops":[{"op":"cut","h":-3,"why":"the street over the way"}]},
 {"name":"aqueducts","why":"nothing removed: the aqueducts and their towers, which the game map draws over the streets",
  "target":[{"source":"main","box":[300,290,360,306]}],"ops":[]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
