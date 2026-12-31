import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The three teleporter platforms now stand in the middle rooms with their own stencil, as the remark asks, and nothing else was lost. Every doorway is open, the walls join and the plan agrees with the game map. One blemish is left: the walls between the three middle rooms run closer together than the style guide allows."
d["remarks"]={"decorator:platform-stencil":"followed"}
d["coverage"]["G-10"]="West half of the south hall: closed and straight, open to its corridor at the north; clean."
d["coverage"]["H-10"]="East half of the south hall: closed and straight, open to its corridor at the north; clean."
d["new"]=[{"role":"cartographer","cell":"H-8/a4","box":[931,1050,989,1062],
"ids":["wall-tc7592","wall-t4ffa3","wall-t1269f","wall-tb1328"],
"severity":"low","category":"design","title":"The walls between the three middle rooms run too close together",
"text":"The south wall of the north room (wall-tc7592, y 1053) and the north wall of the centre room (wall-t4ffa3, y 1059) run side by side from x 931 to 989, 6 px from middle to middle, so only 3 px stay free. The same holds for wall-t1269f (y 1117) and wall-tb1328 (y 1123) between the centre and the south room. R-01 asks for one shared line or at least 8 px from middle to middle; the real wall is only about 4 yalm (6 px) thick. Right is one line along the middle of each wall, at y 1056 and y 1120, with the side walls of both rooms ending on it and the floors reaching it. The rooms stay closed to each other: no opening there. Also in: G-8, G-9, H-9."}]
json.dump(d,open(p,'w'),indent=1)
