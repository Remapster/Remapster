import json
H=[
("basins",["decorator","reviewer"],"Three low basins (floor -3.8 yalm, about 3 yalm under the chamber) with a small water surface each; the game map draws them green. A ledge closes each at its chamber: people cannot walk back up, so reach calls each an island. The water is the decorator's. The far end, a grating, is drawn blunt; at the rim the data's basin reaches up to 4 px further into the chamber than the ledge, which lies on the chamber's round wall.",{"box":[720,655,756,692]},True),
("basin-ne",["decorator","reviewer"],"As the basin at the northwest chamber. It belongs to the great hall. The floor data joins its far end to the round chamber northeast of it; the surveyor saw a closed wall there, so about 6 px of land stay between them on purpose.",{"box":[1036,655,1073,692]},True),
("basin-se",["decorator","reviewer"],"As the basin at the northwest chamber: a low basin with water behind a ledge, reached by no walk.",{"box":[1036,1036,1073,1073]},True),
("two-bends",["decorator","reviewer"],"Two corridor bends meet back to back here and stay apart on purpose, as on the game map. The floor data runs through, but a cracked wall stands there. The bends are cut up to 3 px more than in the data, so that a strip of land shows between the two lines. Whether the wall can be passed in play is not known.",{"box":[850,1040,880,1072]},False),
("stairs",["decorator","reviewer"],"Stairs, left as plain floor. West: from (640,928) at height 0 west, north and east to the passage at (640,864) at 16 yalm. South: from (864,1088) at height 0 south and east to the passage at (960,1120) at 16 yalm. The walls keep the corridor's width of 16 px; the data is about 19 px wide here, and wider at the bends, where wall ledges stick out.",{"box":[592,848,960,1136]},False),
("cells",["decorator","reviewer"],"The 32 small cells behind doors are rooms, drawn as one plain shape. The door openings are drawn 8 px wide for a door of 6 px, because the inked ends of the wall take up the difference.",{"box":[700,770,1090,1090]},False),
("exit-way",["decorator","reviewer"],"The zone line lies across the corridor at (1184,640). The floor north of it is the way past the exit and fades out; it follows the real bend to the east. Its sides are set solid (data-covered no), as every corridor here is roofed and the game map draws it openly.",{"box":[1172,596,1244,644]},False),
("plain-walls",["reviewer"],"The pillars along the chamber walls, the toothed corridor walls, the recesses of the four large doors at (800,824), (1180,896), (1024,996) and (728,1024), and the two columns and the fallen pieces in the great hall are left out on purpose: small nooks and posts. The game map shows none of the columns.",{"box":[592,540,1244,1136]},False),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a,**({"meant":True} if m else {})} for i,f,t,a,m in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Fei'Yin, map 204/15: the cartographer's report, round r0

There were no remarks and no findings.

## What I drew
- One level, all built walls. The toothed traced lines became straight corridors 16 px wide with 45-degree corners, round chambers, and a great hall with its round bays.
- 32 cells behind doors, as rooms open at their doors.
- Three basins off the northwest chamber, the great hall and the southeast chamber, each with a ledge at its rim.
- The two ways to 204/1 and the way to the Cloister of Frost, open and running on.

## Moved or left out on purpose
- Pillars, wall teeth, columns, fallen pieces and the recesses of the four large doors are left out.
- The two bends at (864,1056) are kept apart, each cut up to 3 px more than in the data.
- Between the basin at (1060,668) and the round chamber beside it land is kept, though the floor data joins them.
- The two stairs have the corridor's width, about 1.5 px a side narrower than the data. Their wall ledges are no floor.
- The ledges of the basins lie on the chamber's round wall, up to 4 px from the true rim.

`svgq finish` still lists drops: they are the pillars, wall teeth and stair ledges named above, and lines a few px off the straightened walls.

## Unsure
- Whether the cracked wall at (864,1056) can be passed in play.
- Whether players can get into the basins at all.
- Whether the way past the exit should be dashed: compose judged it covered, I set it solid like the game map.
""")
