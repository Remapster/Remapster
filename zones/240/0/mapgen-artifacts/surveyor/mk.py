import json
T=["_win_w04l","_win_w05l"]
drop_trees={"op":"drop","names":T,"why":"tree tops: they hide the ground and are no part of the map"}
bridge={"op":"keep","ids":["0:177"],"why":"upper-river-bridge: the upper bridge over the Blacktea River, which the game map draws"}
hill={"op":"notfloor","box":[15,145,128,433],"h":[12.5,27],"why":"hilltop west of the harbour: a cliff parts it from the street, nobody can reach it; it stays in the picture as land"}
roof={"op":"notfloor","box":[100,186.5,115,210.2],"h":[10.3,21],"why":"roof and gable ledges of the warehouse by the Fishermen's Guild"}
street=[{"op":"cut","above":3,"why":"roofs and tree tops over the street"},drop_trees,
 {"op":"cut","h":7.6,"box":[136,204,165,241],"why":"the Orastery's roof and terrace, over its hall and back passage"},
 {"op":"cut","h":8.6,"box":[391,198,421,229],"why":"the roof of the Air Travel Agency, over its two halls"},
 {"op":"cut","h":6.15,"box":[91,234,111,279],"why":"awnings and upper decks of the Fishermen's Guild ship, over its cabin"},
 {"op":"cut","h":6.15,"box":[225,229,286,315],"why":"awnings and upper decks of the three shop ships, over their cabins"},
 bridge,hill,roof,
 {"op":"scenery","box":[436,237,451.5,252],"h":[2,7],"why":"the cabin of the airship at its dock: no floor by F-05, and the game map does not draw it"}]
terr=[{"op":"cut","h":11.2,"box":[136,198,165,241],"why":"the Orastery's roof, over its terrace"},drop_trees]
d={"format":"remapster-trim/2","trims":[
 {"name":"street","why":"the streets, piers and rooms, with roofs and trees cut away","target":[{"source":"main","level":0},{"source":"sub"}],"ops":street},
 {"name":"terrace","why":"the Orastery's terrace, which lies over its hall, and the high land with only the trees gone, so that the shores of both capes show","target":[{"source":"main","level":1,"box":[136,204,165,241]}],"ops":terr}]}
json.dump(d,open('out/trim.json','w'),indent=1)
