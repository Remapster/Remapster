import json
ships=[]
for i,(cab,deck,n) in enumerate([
 ([244.7,142.7,254.5,156.0],[237.3,155.8,262.7,165.6],'474 (San d\'Oria dock)'),
 ([295.9,142.7,305.7,156.0],[288.5,155.8,313.9,165.6],'477 (Kazham dock)'),
 ([243.1,356.0,252.9,369.3],[234.9,346.5,260.3,356.2],'475 (Bastok dock)'),
 ([294.3,356.0,304.1,369.3],[286.1,346.5,311.5,356.2],'476 (Windurst dock)')]):
  ships+= [{"op":"scenery","box":cab,"h":[-12.6,-5],"why":"airship cabin, sub-area "+n+": a vehicle (airship-decks)"},
           {"op":"drop","box":cab,"h":[-14,-5],"why":"the same cabin's model, so that the dock pit stays open (airship-decks)"},
           {"op":"scenery","box":deck,"h":[-11.8,-11.1],"why":"deck of the same airship, floor in the data with no model (airship-decks)"}]
tents=[{"op":"notfloor","box":b,"h":[-8.2,-4.3],"why":"canopy top over the boarding platform"} for b in
 ([230,159.3,237,165.5],[281.2,159.3,288.2,165.5],[261.4,346.5,267.5,352.7],[312.6,346.5,318.7,352.7])]
tentdrop=[{"op":"drop","names":["hiyoke"],"why":"the four canopies over the boarding platforms; the platform is floor"}]
rn=["sa470","sa473","sa495","sa498","sa471","sa472","sa496","sa497"]
yb=[[236.2,209.4,312.7,225.7],[236.2,286.2,312.7,302.6]]
yane=[{"op":"notfloor","names":["yane_0","yane_1","yane_2"],"box":b,"h":[-4.3,-1.9],"why":"ceiling mouldings of the terminal rooms, on no way (terminal-rooms)"} for b in yb]
dy=[{"op":"drop","names":["yane_0","yane_1","yane_2","ryo_box"],"box":b,"h":[-5.2,-0.5],"why":"ceilings and upper walls of the terminal rooms over their floor (terminal-rooms)"} for b in yb]
under={"box":[257.9,249.3,291,262.7],"h":[-8.3,-0.6]}
docks=[{"source":"main","box":b,"h":[-13,-5.5]} for b in ([224,130,325,209.7],[224,302.2,325,382])]
S={"name":"street","why":"Harbor Bridge, the stairs down from it, the halls and terminal rooms, and the tops of the dock walls, roofs off",
 "target":[{"source":"main","level":0},{"source":"main","level":1}]+[{"source":r} for r in rn],
 "exclude":[dict(source="main",**under)]+docks,
 "ops":[{"op":"cut","above":3,"why":"roofs and awnings over the street, halls, terminal rooms and docks"},
  {"op":"keep","ids":["0:47","0:48"],"why":"the paving of the bridge between its two stairs, over the arcade; players cross it"}]+dy+ships+tentdrop+tents+yane}
A={"name":"lower","why":"what lies under the street and the dock walls: the passage and two shops (sub-areas 468, 469) under Harbor Bridge, the docks and the ways to them",
 "target":[{"source":"sa468"},{"source":"sa469"},dict(source="main",**under)]+docks,
 "ops":[{"op":"cut","h":-4.3,"why":"the street level (0) with all on it, and the tops of the dock walls (-4)"},{"op":"cut","above":3,"why":"the ceilings of the shops, the passage and the ways to the docks, which lie lower than the street cut reaches"},
  {"op":"keep","names":["kaidan3"],"why":"the two stairs down from the bridge"}]+ships+tentdrop+tents}
json.dump({"format":"remapster-trim/2","trims":[S,A]},open('out/trim.json','w'),indent=1)
