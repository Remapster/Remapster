import json
hall=[289,284,325.2,357]
trims=[
{"name":"ground","why":"the temple's main floor: corridors, chambers and the floor of the big hall",
 "target":[{"source":"main","level":0}],
 "exclude":[{"box":hall,"h":[2.7,20]},{"box":[325.2,316,337,324],"h":[8,16]}],
 "ops":[
 {"op":"cut","above":3,"why":"ceilings over the corridors and halls"},
 {"op":"cut","h":2.9,"box":hall,"why":"the gallery of the big hall with the upper part of its four stairs, and the pillars; the trim gallery shows them"},
 {"op":"cut","h":2.9,"box":[211,217,237,231],"why":"lintels over the doors of the four northern cells"},
 {"op":"cut","h":2.9,"box":[211,281,237,295],"why":"lintels over the doors of the four southern cells"},
 {"op":"cut","h":2.9,"box":[251,251,263,261],"why":"the lintel over the door of the chamber in the middle of the square corridor"},
 {"op":"cut","h":4.7,"box":[156.5,207.4,163.5,212],"why":"the arch over the doorway north of the altar room; the floor there is at 2.3"},
 {"op":"drop","ids":["0:223"],"why":"the upper passage east of the gallery, at 9 yalms: it belongs to the trim gallery"},
 {"op":"notfloor","box":[211,217,237,231],"h":[2.7,9],"why":"tops of lintels, cornices and cell walls, over floor at 0"},
 {"op":"notfloor","box":[211,275,237,301],"h":[2.7,9],"why":"tops of lintels, cornices and cell walls, over floor at 0"},
 {"op":"notfloor","box":[211,211,237,237],"h":[2.7,9],"why":"tops of the walls of the northern cells"},
 {"op":"notfloor","box":[240,240,269,272],"h":[2.7,9],"why":"cornices of the square corridor and the top of the chamber in its middle, over floor at 0"},
 {"op":"notfloor","box":[209,243,227,269],"h":[0.5,3],"why":"wall niches round the pond of the garden, too high to step into"},
 {"op":"notfloor","names":["ou_hasira","butou_h1","butou_h2","butou_h3"],"why":"ledges on the pillars of the altar room and the big hall"},
 {"op":"notfloor","box":[272,284,337,357],"h":[9.8,20],"why":"wall tops and cornices of the big hall and its passages, above the gallery at 8.5 to 9"},
 ]},
{"name":"gallery","why":"the gallery round the big hall at 8.5 to 9 yalms, its four stairs and the two upper passages to map 4; it lies over the hall and the western corridor",
 "target":[{"source":"main","box":[272,303,325.2,337],"h":[2.6,9.7]},{"source":"main","box":[325.2,316,337,324],"h":[8,9.7]}],
 "ops":[{"op":"cut","above":3,"why":"the dome, the pillars' upper parts and the ceilings of the upper passages"}]}]
json.dump({"format":"remapster-trim/2","trims":trims},open("out/trim.json","w"),indent=1)
