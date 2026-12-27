import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map is clean and complete: halls, corridors, stairs, the drop and the exit match the data and the game map, every way is open and the lines join. Nothing for the surveyor, cartographer or decorator. Two low points go to the editors: the name Rose Tower is missing under the title, and the 3D view shows a wall across both ways to 192/4.",
"remarks":{},
"coverage":{
"H-7":"both ways to 192/4 run on and fade out; drawn open as on the game map, but 3D shows a wall at the cut, see the data finding",
"H-8":"round hall and its three ways fit the floor, walls join. The dome on its feet is solid, so a landmark is right; the 2 yalm drops listed there are its own feet",
"I-8":"small room, corridor and exit way are right. Ledge across the archway, shadow and red arrow fit the 6 yalm drop; the smaller arrow is needed there and the paled ledge still shows. The cut-off corner at 1190,1050 is right, the wall is rounded in 3D. The two drops listed at y 986 and 998 are at the walls of the stairs, no missing line",
"H-9":"great hall, door _5c8 open, pillar and the narrow mouth to the south are right",
"I-9":"mouth to the stairs, second pillar and first flight are right; the cut-off corner at 1190,1126 follows a rounded wall",
"H-10":"small room and corridor are right; the way to 192/2 is open and fades out"},
"new":[
{"role":"compose","cell":"H-2","box":[940,194,1110,240],"ids":[],"severity":"low","category":"missing",
"title":"The name Rose Tower is missing under the title",
"text":"The game map prints ~Rose Tower~ under its title. The finished map has only Map #3 there, and no label carries the name. It belongs to the title, which mapgen adds (N-12), so the decorator cannot place it. Right would be Rose Tower in that line, with or in place of Map #3."},
{"role":"data","cell":"H-8/b1","box":[984,950,1064,970],"ids":["floor-2","floor-3"],"severity":"low","category":"correctness",
"title":"A wall stands across both ways to 192/4 in 3D",
"text":"mg view of the whole zone, from (992,985) and (1056,985) looking north, shows a plain stone wall across each corridor at about y 960, where the two maps meet. The south way to 192/2 has none at its cut. The brief has no door there, but measures both as walked passages, and the game map leaves them open, so the drawing is right by what we have. Please check in the game whether the walls open or can be walked through. If they never do, both ways have to be closed at y 960."}],
"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 192/3

The map is clean. Nothing goes back to a role; two low findings go to the editors.

Unsure of:

- **Ways to 192/4:** in 3D a stone wall stands across both corridors at about y 960. The brief and the game map have them open, so I left them open. Only a look in the game can settle it.
- **Rose Tower:** the game map prints this name under its title. The finished map shows only Map #3 there. Whether the title should carry it is for the editors.
- **Red arrow at the archway:** it is smaller than its usual size, and its light border pales the ledge line. I took this as fine: at full size it would not fit the room.
""")
