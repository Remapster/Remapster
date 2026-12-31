import json
def P(s): return s.split()
north=P("488,715 507,715 565,705 603,708 641,715 680,734 713,768 738,806 744,844 744,883 732,940 732,979 723,1037 725,1074 737,1098 757,1109 795,1111 853,1099 910,1096 948,1100 987,1111 1063,1141 1102,1143 1141,1138 1179,1123 1236,1099 1275,1099 1333,1108 1370,1106 1390,1095 1404,1075 1407,1036 1395,978 1395,940 1383,892 1363,875 1338,863 1323,841 1319,803 1309,768 1316,732 1329,694 1335,671 1349,656 1364,645 1392,638 1428,633 1464,632 1502,637 1519,651 1534,668 1547,686 1555,702 1559,731 1568,767 1562,805 1553,842 1540,861 1520,874 1505,894 1497,921 1500,940 1500,979 1512,1036 1512,1074 1494,1110")
rock=P("1494,1110 1475,1110 1461,1125 1444,1140 1438,1147 1416,1155 1412,1167 1415,1175 1408,1191 1411,1205")
east=P("1411,1205 1371,1212 1333,1214 1275,1204 1236,1204 1179,1228 1140,1241 1116,1268 1113,1305 1116,1363 1106,1420")
west=P("1001,1420 1011,1363 1008,1305 1012,1266 1010,1240 986,1216 949,1204 891,1204 852,1204 795,1216 756,1216 718,1210 680,1185 646,1152 627,1113 620,1075 617,1037 627,979 627,940 639,883 637,845 625,826 602,813 565,811 507,820 488,820")
def d(p,z=''): return 'M'+' L'.join(p)+z
F='class="rm-f-floor_field"'
o=['<g id="cloister" data-name="Cloister of Tremors">',
f'<path id="floor-1" {F} data-layer="floor-L0" d="{d(north+rock[1:]+east[1:]+west," Z")}"/>',
f'<path id="floor-2" {F} data-layer="context" d="M488,715 L468,716 L424,726 L424,829 L488,820 Z"/>',
f'<path id="floor-3" {F} data-layer="context" d="M1001,1420 L1003,1461 L1006,1476 L1120,1476 L1106,1459 L1106,1420 Z"/>']
for i,p in (("wall-1",north),("wall-t972bf",rock),("wall-2",east),("wall-3",west)):
    o.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>')
o.append('</g>\n')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'</svg>'))
json.dump([
{"id":"walls-from-floor-edge","for":["decorator","reviewer"],"text":"The tracer gave only the rockfall. All other walls are drawn by the cartographer along the outer edge of the walkable floor, where the rock turns steeper than people can walk. The brown band and its square corners in the texture are ground, not walls. The small notches of the floor data along the north rim of the chamber are smoothed on purpose.","applies_to":{"box":[424,632,1568,1476]}},
{"id":"rockfall-foot","for":["decorator","reviewer"],"text":"The corner of the east bend is cut off on purpose: a rockfall from floor to ceiling fills it, and the wall follows its foot. A pocket of about 1 yalm between two rocks is left out.","applies_to":{"box":[1400,1104,1500,1210]}},
{"id":"chamber-closed","for":["decorator","reviewer"],"text":"The passage to map 209/101 is set by hand inside the chamber, at about (1447, 710), and no way leads on through the rock there. So the chamber's wall is closed on purpose.","applies_to":{"box":[1309,632,1568,921]}},
{"id":"crystal-place","for":["decorator","reviewer","editor"],"text":"The brief puts the protocrystal at (1180, 816), in solid rock with no floor. No floor is drawn there. It may belong in the chamber near (1447, 710), where the floor data has a tiny hole and the passage is set, but no picture shows a crystal: the place needs a check in the game.","applies_to":{"box":[1140,690,1470,840]}},
{"id":"short-ways-on","for":["decorator","reviewer"],"text":"There is no game map, so past both exits only a short piece is drawn, about 60 px, though the tunnels go on. The west tunnel climbs from about -1 yalm at the junction to 15 at its exit as a smooth slope: no ledge and no stairs.","applies_to":{"box":[424,700,1125,1476]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cloister of Tremors (209/0), round r0

There were no remarks and no findings.

- **Walls.** The tracer gave one line, the rockfall. The other walls follow the outer edge of the walkable floor, checked against the height map, where the rock gets too steep to walk. All are natural.
- **Floor.** One piece of natural ground on level 0. The slope in the west tunnel is smooth, so it has no ledge.
- **Rockfall** at the east bend: the traced line is kept and carried on along the foot of the rocks to the tunnel's east wall. A pocket of about 1 yalm is left out.
- **Chamber.** Small notches in the floor data along the north rim are smoothed. Two tiny holes in the floor data near (1447, 710) are drawn as floor.
- **Exits.** Both are open, each with a short piece of about 60 px behind it, as there is no game map to say how far.

## Unsure

- The protocrystal's place. The brief has it in solid rock at (1180, 816). It may belong in the chamber near (1447, 710), but no picture shows it.
- With no game map, nothing confirms how the map should be composed.
""")
