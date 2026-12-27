import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("no-names",["reviewer"],"The game's map prints no place names and draws no water, landmark or exit inside this map, and exits.json is empty. So labels.json has no labels on purpose.",[764,700,1304,1194]),
e("hall-middle-empty",["reviewer"],"No decor in the middle of the great hall on purpose. It has no floor on this map: it is open down to the deck and pit of map 9/15, which draws them. The game's map fills the whole square.",[902,838,1146,1082]),
e("hall-side-walls-gap",["cartographer","reviewer"],"In the preview the hall's west and east walls (x 902 and x 1146) are missing from about y 996 to 1011, just past the end of the context floor of the two flights going north (floor-11, floor-12). The walls in drawing.svg run through without a break, so the fade of the way past the passage seems to take them out. The hall's walls should go on there: only the flight, its treads and its inner side need to fade.",[896,990,1152,1026]),
e("floor-holes",["reviewer"],"The eight floor holes have no red arrow any more, by E-09 and W-11, and compose fills them. This replaces what F001 asked for on the older drawing. The game's map leaves the holes out.",[774,710,1274,826]),
e("stairs",["reviewer"],"Stairs that the game's map leaves out, seen in the texture, the height map and in 3D: two flights on the south terrace, one going north and down from each corner landing to map 9/15, and the steps on the east side of the platform in the southwest room. The two flights going north lie on the context floor, as far as it shows.",[840,1010,1146,1160]),
e("platform-and-rubble",["reviewer"],"The raised platform in the southwest room and the fallen blocks across the southeast corridor are in the 3D view but not on the game's map. The old brown line inside the platform is gone: in 3D its rim is flat paving, and the steps now explain the shape. The blocks lie on floor that goes on past them; they do not mark a closed wall.",[800,1120,1236,1184]),
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 9/14, round 0 of the run for the style guide

No remarks and no findings to answer. The ticket asks for the style guide of today; this is what changed in the decor.

- Stairs are new (F-08): two flights on the south terrace of the great hall, one going down north from each corner landing, and the steps of the platform in the southwest room.
- The eight floor holes have no red arrow (E-09). compose fills them.
- The fallen blocks in the southeast corridor have the paper colour inside (L-01) and plainer shapes that keep clear of the walls.
- The brown line inside the platform is gone. In 3D there is no raised rim, only flat paving, and beside the wall line it read as a double line.
- The game's map has no names, water or landmarks here, so there are no labels.

Unsure:

- The hall's side walls have a gap of about 15 px in the preview, just north of the two flights going down (y 996 to 1011). It is not in the decor; see `hall-side-walls-gap` in the handoff.
- Whether the rubble can be walked past in game. The floor data goes on beyond it, but nobody tested it.
- The platform is called a warp in the data. It has no label, because the game's map prints none and nothing here says where it leads.
""")
