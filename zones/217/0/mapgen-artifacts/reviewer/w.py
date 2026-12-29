import json
cov={
"S1":"Rows 3 and 26: the covered way ends at the lid at y 480 with wall-201, which joins both sides; no floor, name or arrow is left behind it. Right.",
"S2":"Row 4: tower-ludiwa is gone, and the 3D view shows only planks on grass there, so nothing replaces it. Rows 13 and 22 are small camp gear; the cliffs still fit the heights. The gate in F-4 is open.",
"S3":"Row 17: a paler way is still drawn behind the closed gate wall-ta0cec, see the finding. Row 8: tower-east-fort is gone, rightly. Rows 6, 15, 19 and 20 are small gear and change no way; the gate at I-6 is open.",
"S4":"Rows 14 and 25: the covered way ends at the lid at y 896 with wall-202, nothing behind it. Row 18 is one small object, too small to draw. The gate in E-7 is open.",
"S5":"Rows 2 and 24: the covered way ends at the lid at x 544 with wall-203, nothing behind it. Row 5: tower-southwest-fort is gone; the 3D view shows planks and a low camp structure, and the gate wall still stands as drawn.",
"S6":"Row 12: only a small camp structure is gone; cliff and ledge fit heights and texture as in the original, so no change is right.",
"S7":"Rows 1 and 23: the island is bare grass with its bridge in the texture, so tower and name are rightly gone; this game map does not print Nashron's Fist. Shore and bridge fit.",
"S8":"Rows 7 and 11: camp gear and the ground under it; the dead end and the cliffs fit heights and game map, so no change is right.",
"S9":"Rows 10 and 21: camp gear only; the dead end in D-12 fits heights and game map. The one-way arrow in E-12 is as in the original.",
"S10":"Row 9: the ground runs from 47.6 to 40 yalms with no step over 1 yalm, so the open ramp between ledge-126 and ledge-127 is right and the red arrow is rightly gone. Their two free ends, which lint names, are the sides of the ramp. Rows 16 and 27: the covered way ends at the lid at y 1505 with wall-204, nothing behind it.",
"whole":"Compared with the original, the game map and the texture: only the listed places differ. Exit names, arrows, four towers and Nashron's Fist are gone; no exits here. Coast, bridges, lake, springs and their three names are as on the game map. The lighthouse stands as in the original. Beyond the finding at K-5 nothing is left over."}
f={"role":"cartographer","cell":"K-5/a4","box":[1342,648,1380,709],
"ids":["floor-100","floor-23","wall-74","wall-151","wall-136","wall-137","wall-205"],
"severity":"medium","category":"design","title":"A way is still drawn behind the closed gate in K-5",
"text":"The gate wall wall-ta0cec closes the north side of the fort without an opening, and reach finds the way behind it cut off (1321.5 yalm2). On an alternate nothing is drawn behind a closed gate: no floor, no pale lines, no dashes (E-11). Paler lines for unreached parts (F-03) are for the other maps, so that the original has them is no reason here; the game also closed the tunnel behind this gate (row 17). Right: the map ends at wall-ta0cec. Take out floor-100, wall-74, wall-151, wall-136, wall-137 and wall-205, and cut floor-23 back to the line of wall-ta0cec, from (1342, 692) round to (1378, 694), leaving only bare paper north of it. Keep wall-ta0cec whole and joined to the cliff at both ends, and trim the short cliff end that pokes past it near (1346, 696)."}
json.dump({"format":"remapster-review-delta/1","summary":"The map follows its original well: four closed exits end at their lids, the four camp towers and Nashron's Fist are gone, and the new ramp in I-11 is open. One thing is left: the way behind the closed gate in K-5 is still drawn.","remarks":{},"coverage":cov,"new":[f],"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 217/0

One finding, medium, for the cartographer: the way behind the closed gate in K-5 is still drawn.

Unsure of:

- **K-5.** The original shows this way with paler lines, and the cartographer kept it for that reason. E-11 speaks of what people can "no longer" reach, and this way was shut in the original too. I read the rule as leaving out everything behind a closing on an alternate. An editor may see it otherwise.
- **The gates in E-7 and D-11.** They are drawn open because the data lists a door in each. I did not see in the data whether those doors open in this zone. In F-4 and I-6 there are markers behind the gates, which speaks for open ones.
- **The lighthouse in L-5.** The game map does not draw it. It stays because the approved original has it; I relied on the decorator's 3D view that it still stands.
- **Drops.** The tool lists 562 beside walked floor with no line that the original's list does not have. I looked at the spots, not at each of these; the tallest are at the gates.
""")
