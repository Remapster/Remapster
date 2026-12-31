import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is right in all 22 cells and reads at once. The three changes the feedback asked for are all there: the wall across the south corridor, the first tread of the spiral on the core, and the three treads at the foot of the flight north. Two low blemishes are left at the spiral: the shadow on its higher side, and no dashes to show how the stairs go on to map 157/4."
d["remarks"]={"cartographer:south-corridor-barrier":"followed: wall-17 from (1062,1274) to (1066,1297), joined to both side walls, floor on both sides, no opening or symbol",
"decorator:top-tread-to-core":"followed: stair-spiral-1 runs from (1204,847) to (1214,890)",
"decorator:north-flight-foot":"followed: stair-north-11, -12 and -13 at y 1267, 1272 and 1276, wider toward the corners; the treads above are unchanged"}
d["coverage"]["J-6"]="round wall whole, treads follow the curl of the game map; the free end of wall-12 at (1235,823) ends so on the game map; no dashes along the inner rim past it (new finding, E-03)"
d["new"]=[{"role":"decorator","cell":"J-6/a4","box":[1206,810,1238,826],"ids":["stair-spiral-19","wall-12"],"severity":"low","category":"design",
"title":"No dashes show how the spiral goes on",
"text":"The spiral stairs go on down to map 157/4, but past the last tread, stair-spiral-19, nothing shows which way. E-03 asks for dashes along the rim there. Right is one rm-s-trail arc on landmarks along the inner rim, about 60 degrees on from the inner end of the last tread, at about (1227,816), counterclockwise round the core's middle at (1217,832), to about (1209,815). It keeps clear of the S-shaped part of wall-12, so end it sooner if it would touch. None is needed along the outer rim, where wall-11 stands. The treads and wall-12 stay as they are, and no line goes across the stairs."}]
d["changes"]=[{"id":"F001","status":"open","why":"The soft shadow still lies on the chamber floor west and south of wall-12, at about 64 yalms, the higher side; the steps go down to 60. Nothing changed here in this run. It is for compose."},
{"id":"F002","status":"fixed","why":"stair-spiral-1 starts on the line of the core at (1204,847) and ends on the kerb at (1214,890)."},
{"id":"F003","status":"fixed","why":"Three treads at y 1267, 1272 and 1276 reach both walls. The height profile climbs from 72 yalms at about y 1276, so the flight now begins where the climb does."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 157/5 (regeneration ticket #827)

The map is right in all 22 cells. The three changes the feedback asked for are there, and F002 and F003 are fixed. Two low findings are open: the shadow at the spiral (F001, for compose) and a new one for the decorator, the missing dashes where the spiral goes on to map 157/4 (E-03). None sends the map back.

## Routes

- Spiral stairs (157/4) to the north chamber and its hole: J-7, I-7, H-7, H-6. Open all the way; the hole reads as a hole and has no arrow, as W-11 has it.
- Spiral stairs to the way north (157/6): J-7, I-7, H-7, G-7, F-7, F-8, G-9, G-10, H-10, H-9. Open all the way. This is the only way there on this map.
- Spiral stairs by the hall to the south corridor: J-7, I-8, I-9, I-10, H-10. It ends at wall-17, which reads as closed. The 3D view shows a solid base with a lattice on top, and the feedback says it was tried in the game.
- The way north itself: H-10, H-9. Treads from the corridor on, open at its end, fades out.
- The spiral itself: I-7, J-7, J-6. The treads read as stairs; how they go on past the last one is not shown (new finding).
- The three arms: G-8, F-9, J-9. Each is closed all round and reads as a place nobody walks.

## What I am unsure of

- **The three arms as water.** The game map tints them and the data flags water, so they pass the check of W-12. The texture shows dry dark stone about 3 yalms down, and W-12 makes a dry hollow a pit even where the game map tints it. An editor should say which counts. For pits, wall-3, wall-4 and wall-10 get the pit mark and the three water shapes go.
- **The shape of the arms.** The game map draws a narrow neck and a round end, ours is a wedge. The last run's 3D view of the north-west arm showed the bottom as wide as the wedge; I did not look again.
- **The dashes at the spiral.** There is little room between the last tread and the S-shaped line, so the arc may have to be shorter than 60 degrees.
- **The treads north of y 832** belong to map 157/4 and follow the game map's curl; their number is not measured.
- **The east side of the south corridor** is now a dead end with stairs and no word why. The feedback asks for no symbol, so I raised nothing.

Lint names two loose ends, (1235, 823) and (1214, 890); both end so on the game map. Reach, doors, drops, labels, leaders and decor-check are clean.
""")
