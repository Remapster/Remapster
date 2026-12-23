import json
t={"format":"remapster-trim/1","layers":[
 {"name":"hall","why":"the entry floor at height 0: the round hall, its four wings of rooms and the passage that climbs to Beaucedine",
  "target":[{"source":"main","h":[-1.5,20]}],
  "ops":[{"op":"notfloor","box":[205,205,304.5,305],"h":[2.5,20],"why":"wall mouldings, lamp stands, ceiling slabs (14) and the beams and rim of the dome (16 to 20): the rooms and the hall have their only floor at 0"},
   {"op":"cut","above":3,"why":"ceilings of the rooms and the passage, the dome over the hall"}]},
 {"name":"shaft","why":"the round floor at height -16 under the hall, round the lift that goes down to map 9/0",
  "target":[{"source":"main","h":[-17,-12.5]}],
  "ops":[{"op":"notfloor","box":[240,240,272,272],"h":[-12.4,-2],"why":"the wall moulding at -12 and the rings of the lift's frame at -8, no floor"},
   {"op":"cut","h":-12.5,"why":"the hall, its wings and the dome, all over the shaft floor"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
