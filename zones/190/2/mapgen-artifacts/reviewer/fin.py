import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The tunnels, caves, stairs, door and passages follow the data and the game map and read well. One fault misleads: the courtyard is drawn open to the south, but in the game a stone wall of full height stands there. Two free wall ends in the courtyard are cut square, a blemish."
d['coverage']['H-8']="courtyard, stairs and dashes read well; the free wall ends at y 1010 are cut square (finding); the two at y 1094 are the sides of an opening and rightly keep their width"
d['coverage']['H-9']="the courtyard's south wall is drawn open at 1034-1049,1117 but is closed in the game (finding); the tunnels under it are dashed as they should be"
d['new']=[
{"role":"cartographer","cell":"H-9/c2","box":[1026,1114,1052,1216],"ids":["wall-tcdd6d","wall-7","wall-8","floor-5"],
"severity":"high","category":"wrong","title":"The courtyard is drawn open to the south, but a wall closes it",
"text":"The courtyard's south wall has an opening from 1034 to 1049 at y 1117, with a way south behind it. In 3D there is no way through: a stone wall of full height stands across. From the courtyard (mg view at 1040,1111, yaw 180, height 1.6) the arch is a shallow niche with stone behind it. From the way south (at 1040,1127, yaw 0, height 1.6) the wall has no arch at all. From above (at 1037,1112, yaw 180, pitch -65, height 14) its top runs on unbroken over the niche. The courtyard trim has the tops of the walls cut away, so floor shows at the niche and it looks open there. The game map draws the courtyard as a closed rectangle, and the brief lists no door here. Right: wall-tcdd6d runs on straight along y 1117 from 1034 to 1049, so the courtyard is closed, and floor-5 ends at that wall. The way south is then a part players cannot reach (F-03): keep it as a floor of its own on floor-L1, with data-unreached=\"1\" on wall-7 and wall-8, still open at y 1214 (E-01). Let wall-7 start on the courtyard's wall at 1027,1117; its short piece at 1027 to 1034, 1121 then goes, which now runs 4 px beside the courtyard's wall and reads as a blot. The tunnels' lines below stay dashed. If you know that the wall opens in the game, say how you can tell. The handoff south-way-open needs new words too."},
{"role":"compose","cell":"H-8/c2","box":[1022,1004,1090,1030],"ids":["wall-t4d4f3"],
"severity":"low","category":"design","title":"Two free wall ends in the courtyard are cut square",
"text":"wall-t4d4f3 is a free-standing wall that ends in the open at 1026,1010 and at 1086,1010, 15 px from the courtyard's north wall. Both ends are cut off square at full width. W-10 has a wall line that ends in the open taper to a point, and the picture of W-08 shows it for free-standing walls. Right: both ends taper. The ends at 1048,1094 and 1064,1094 face each other across an opening and are fine as they are."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 190/2

All 22 cells looked at. Two findings: one high for the cartographer, one low for compose.

## What I am unsure of

- **The courtyard's south wall.** In the game's 3D data a wall of full height closes the arch at 1034 to 1049, 1117. I cannot see whether a script opens it; the brief lists no door there. The surveyor and the cartographer both took the way for open.
- **The passage to 190/14** (608, 960). Seen from inside, the same kind of rock lies across it as at the two short cave ends that were left out. It stays open on the map, because the brief lists it as a passage and floor goes on behind it. Somebody who knows the game should say whether people get through.
- **The two short cave ends** (941 to 960, 928 and 1216 to 1236, 1120) are left out. I agree: rock fills both mouths and the game map draws neither.
- **Free wall ends at 1026,1010 and 1086,1010.** compose may take the gap to the north wall for an opening, where the ends keep their width. I read them as ends in the open.
- **Trees.** The courtyard has real trees, and the map shows two tufts. A tree stencil would lie across the walls, so I raised nothing.

## Checks

- reach: only the courtyard as an island, which the handoff explains: people walk up the stairs under its north wall.
- doors, labels, leaders, decor-check: nothing to raise.
- drops: I did not follow up each of the 115 lines. The tallest lie at the foot of the caves' rock, along walls that are drawn; those in the courtyard I looked at are at its walls and trees.
""")
