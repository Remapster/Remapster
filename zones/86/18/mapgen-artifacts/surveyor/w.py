import json
B=["cartographer","reviewer"]
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
h("natural-rock",B,"The whole map is one natural cave, rock walls and sandy ground. The traced wall lines carry the class of built walls (rm-s-wall_built), but nothing here is built.",[240,213,295,295]),
h("shallow-pool",["cartographer","decorator","reviewer"],"A shallow pool lies across the way between the west passage and the long south hall: surface about -1.3, bottom about -1.6 yalm, so about 0.3 yalm deep. The data marks its bottom as not reached and the walkable floor has a gap here, but the banks on both sides are nearly level with it and the game map draws one open way. The traced lines along the north and south bank of the pool are the edge of that gap, not walls: the way from the west passage to the south hall must stay open. The game map draws no water here; the 3D scene shows a dark, clear surface. Whether to draw it as water is open.",[242,264,249,270]),
h("pool-side-arms",B,"Two narrow arms leave the pool, one to the north-east and one to the west. They are the pool's bed running into low holes in the rock, no ways. The game map draws neither.",[240,262,253,270]),
h("rock-stubs",B,"Narrow stubs past the end walls of the south hall (at 246,293 and 250,293) and of the east hall (at 293,262 and 293,266) are clefts in the rock, 4 to 9 yalm up, no floor people walk to. The game map closes both halls with a round wall. The traced lines run out along the stubs, and the south end between them has no line: close the wall across there.",[244,259,295,295]),
h("passages-open",B,"Five passages end at a straight cut of the data: 240,264 to map 86/16; 256,216, 264,256, 272,248 and 288,232 to map 86/17. The wall stays open there, though the game map rounds them off. The rock frame seen at each cut is the door's frame, not a wall across.",[240,213,289,267]),
h("inner-door",B,"At 272,264 a door frame (_ker) stands inside this map. It is an opening in the middle of the way: no wall across, no passage to another map.",[270,261,274,267]),
h("rock-buttress",B,"A boulder up to about 7 yalm high stands against the north wall of the north hall. The traced wall breaks off there and bends round its west side. It is part of the wall: the line can go round its foot.",[274,227,280,231]),
h("removed",["reviewer"],"The trim removes only the cave ceiling, everything more than 3 yalm over the floor. The game map draws no shape that is gone.",[240,213,295,295])]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 86/18, Everbloom Hollow, r0

One trim, `cave`. The map is a single cave with one floor and a rock ceiling over all of it, so nothing shows from above until the ceiling is gone.

- `cut` above 3 yalm: the ceiling over the whole floor.
- `notfloor`: three small flat spots at 6 to 6.6 yalm (about 11 square yalm each), on the outer top of the rock. They are all there is of level 1, and nobody can reach them.

Cover: passes, 98.97 % of the floor shows. What stays hidden is a thin strip along the foot of the walls and the door frames. "Floor no picture shows" lists nothing. The outline agrees with the game map.

Tracing keeps its defaults: the lines follow the cave all round, except at the places named in the handoff.

There were no remarks and no findings.

## Unsure

- The pool in the west (242,264 to 249,270). The data has a surface about 0.3 yalm over a bottom it calls not reached; the game map shows plain ground. I take it as shallow and part of the way, from its depth and the open way on the game map; the data does not confirm that people cross it.
- The clefts at the ends of the south and east halls. I take them as holes in the rock, by their height and since the game map leaves them out.
""")
