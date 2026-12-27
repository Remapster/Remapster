import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right and easy to read: hall, corridors, chambers and the low terrace match the data and the game map. The name Zhayolm Remnants, the red arrow at the drop and the two terrace pillars are now there, so all five findings are settled. One blemish is new: the arrow's light border pales the walls beside it."
d['coverage'].update({
"I-8":"unchanged: east chamber and corridor, walls joined, doorways open",
"G-9":"no floor here, only paper, as before",
"H-9":"the arrow crosses the ledge with its head on the terrace and touches no line; both pillars are drawn; the arrow's border pales the east wall",
"I-9":"no floor here, only paper; nothing of the arrow itself reaches in"})
d['new']=[{"role":"compose","cell":"H-9/d2","box":[1040,1112,1088,1162],"ids":["one-way-south","wall-t9d5eb","ledge-taf043","wall-t114b5"],"severity":"low","category":"design",
"title":"The red arrow's light border pales the walls beside it",
"text":"The soft light border of one-way-south lies on top of the ink. The terrace's east wall (wall-t9d5eb, x 1077, y 1118 to 1142) turns grey at full size, and the ledge (ledge-taf043) either side of the arrow and the pillar wall-t114b5 fade in part. The west side has full ink, so the two sides look different. E-09 asks for the border, but L-06 says a halo takes away fills and no line. Right: the border lightens the floor only, under the wall lines, and the red arrow stays on top. The arrow's place is fine; there is no better one at its fixed size."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"both pillars are drawn, as wall outlines by the cartographer; circles on top would draw them twice"},
{"id":"F002","status":"fixed","why":"the name now stands under the title as the label of F003, where the game map prints it; a second line in the title would show it twice"},
{"id":"F003","status":"fixed","why":"Zhayolm Remnants stands centred at (1024,384), type place, clear of grid lines and the title"},
{"id":"F004","status":"fixed","why":"the arrow crosses the ledge, tail on the hall and head on the terrace, clear of platforms, pillars and walls; the slant is needed at its fixed size"},
{"id":"F005","status":"fixed","why":"wall-t7c7a7 and wall-t114b5 are closed outlines at (996,1126) and (1052,1126), with the floor cut out inside"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 72/1, Alzadaal Undersea Ruins, second loop

All five open findings (F001 to F005) are fixed. One new low finding goes to compose, so to the editors: the red arrow's light border pales the walls beside it.

## What I am unsure of

- **The drop.** The arrow says people can step down from the hall to the terrace. The data counts the terrace as reached and has no stairs, and by F004 other maps of the zone have the arrow at the same drop. I could not check it in the game.
- **The arrow's size.** At its fixed size it is large for this small ruin, and its head fills much of the terrace's east side. It reads clearly, so I raise nothing.
- **The terrace pillars.** At 3 px the outline leaves only a small light spot inside, and they look heavier than the four pillars in the hall. F005 asked for this style, to match the other maps.
- **North stair hall.** The data has walkable floor behind the door at (1024,960), the game map does not. I could not check whether that door opens for players.
""")
