import json
H=[
("uleguerand-mouth",None,"The way to Uleguerand Range (z344) runs under a ledge people also walk on: it goes in at about (752, 862), under the ledge to (752, 852), then east. The ledge is drawn over it with solid edges, so its two lines cross the way on purpose; the way's east side under it is dashed. It is only about 10 px long.",[744,840,790,866]),
("tunnels",None,"The covered ways are the tunnels the game map does not show openly: paper colour, dashed sides. The ends at (1137, 652), (1330, 718), (1327, 978), (1135, 1267), (847, 1363), (627, 821) and (659, 1099) are dead ends in the data, so the dashed line runs round them. The tunnels at (1264, 832) and (945, 1216) are open at both ends.",None),
("cliffs-over-tunnels",["reviewer"],"Three cliff lines on the land above cross a covered way, at (1138, 694), (1320, 785) and (1135, 1257). The cliff lies over the tunnel and does not block it. The reach check reports the parts behind them as islands for this reason.",None),
("outer-cliffs",None,"The lines in the group outer-cliffs stand on high land nobody reaches. They follow the game map and the rock, so their ends in the open are meant. The cliffs north of (620, 820) and round (550, 1068) are left out, as on the game map.",None),
("field-objects",None,"The oblong structures with stones round them, such as (858, 1040), (895, 1070), (957, 1055), (987, 992), (912, 1118) and (1052, 1090), are left out of the walls and are plain floor, as on the game map. People walk round them. They are about 15 by 35 px.",None),
("crevasses",None,"The long narrow shapes between x 550 and x 705 are crevasses, not walls or rocks. The game map leaves them out. People cross where the floor runs on between them; the way to the castle passes at (560, 944).",[545,850,710,1085]),
("castle-bridge",None,"The bridge to Castle Zvahl Baileys is laid floor with straight edges. The game map draws neither bridge nor castle. The towers beside it are scenery and are not drawn.",[466,930,536,958]),
("beaucedine-road",None,"The road past z340 is drawn as the way beyond as far as the data has it, to (1440, 1200). It bends south after the zone line, so its open end is at y 1200, not at y 1168.",[1344,1155,1440,1210]),
]
json.dump([dict(id=i,**({'for':f} if f else {}),text=t,**({'applies_to':{'box':b}} if b else {})) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, Xarcabard (112/0), round r0

There were no remarks and no open findings.

## What I drew

- The floor follows the walkable floor in the data, with the narrow gaps at the ledges closed. Walls and floor share the same points.
- Walls along the snowfield, the plateaus, the mesas, the crevasses in the west and the southern loop. Ledges inside the floor follow the rock in the texture map.
- The outer cliffs of the game map, placed on the rock and the heights.
- The tunnels as covered ways, and the ways past the three exits.

## Earlier fixes kept

- F001: the upper cliff is one line. It meets the field's edge at (858, 1082) and bends west to (848, 1098).
- F003: the short step runs from (1017, 919) to (1002, 911).
- F004: the cliff goes on from (1330, 979) to (1344, 983).

## Left out on purpose

- Traced lines on the four far mountain rings, the castle's towers, trees and stones.
- The oblong structures on the field, as on the game map.
- The cliffs north of (620, 820) and round (550, 1068), which the game map leaves out too.

## What the checks still list

- Loose ends: outer cliffs that end in the open, and ledges that fade out into a slope.
- Islands: dead ends of tunnels where a cliff on the land above crosses them, and a sliver near (1152, 855) where two cliff lines nearly meet.
- Drops with no line: of the tallest listed, those along the road past the Beaucedine exit, whose sides compose draws, and those at the structures on the field. I did not look at each of the several hundred lower ones.

## Unsure

- Whether the structures on the field should show, since people walk round them.
- Whether the dashed line should run round a tunnel's dead end. The style guide only speaks of open mouths.
- The Uleguerand mouth is very small on the map and hard to read there.
- The narrowest crevasses are about 4 px wide, so their two lines nearly touch.
""")
