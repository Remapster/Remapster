import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ways, ledges and covered ways sit on the data and the game map, all three exits can be reached, and the new Outpost label stands as the feedback asks. The Uleguerand way now has its sides. Two rules of the style guide are not met: the far cliffs are as dark as those of the field, and the crevasses in the west look like rocks because they are not filled as pits. Two small cliff faults remain."
d['remarks']={"decorator:outpost-name":"followed"}
d['new']=[
{"role":"cartographer","cell":"H-10/b1","box":[809,1192,1367,1344],
 "ids":["wall-35","wall-36","wall-37","wall-38","wall-39","wall-40","wall-41","wall-32","wall-31","wall-33","wall-34","wall-t5adc2","wall-22","wall-23","wall-24","wall-25","wall-26","wall-27","wall-28","wall-42"],
 "severity":"medium","category":"design","title":"The far cliffs are as dark as the edge of the field",
 "text":"W-06 wants the far cliffs of high land that nobody gets to pale, and names this map: those south and east of the field, G-10 to J-10. None of them has data-unreached, so all are drawn at full strength, and beside the southern ways they read as more walls to walk along. Right: data-unreached=\"1\" on wall-35 to wall-41 in the south and on wall-31 to wall-34 in the east. By the same check (can people walk up to it, from above or below?) also on wall-t5adc2 (G-9), wall-22 to wall-25 (H-5, H-6, I-5), wall-26 and wall-27 (G-6), wall-28 (F-6) and wall-42 (E-9). Their shapes stay. The lines that bound walked floor keep their strength, and so do the mesas inside the field with their inner lines. Look at the short stretches where wall-26, wall-27, wall-31 and wall-t5adc2 meet the field's edge: that edge stays dark. Also in: E-9, F-6, F-7, F-9, F-10, G-6, G-9, G-10, H-5, H-6, H-9, I-5, I-6, I-7, I-8, I-9, I-10, J-5, J-6, J-7, J-8, J-9, J-10, K-7, K-8, K-9, K-10."},
{"role":"cartographer","cell":"E-7/c3","box":[534,840,702,1040],
 "ids":["wall-t1f216","wall-ta51dd","wall-tbc40b","wall-t1282b","wall-tefd66","wall-tb2e1a","wall-t9b6af","wall-t7ee2f","wall-t647e0","wall-t88482","wall-t30145","wall-td00fe","wall-t8bbeb","wall-tb30b7","wall-t7e1b3","wall-t1d323"],
 "severity":"medium","category":"design","title":"The crevasses look like rocks, not like pits",
 "text":"The long shapes between x 550 and x 702 are deep cracks: mg view from (662, 945) and (555, 945) shows the snow breaking off into dark chasms, the texture map is black in them, and no walked floor lies below. On the map they have bare paper inside, the same as the mesas, so a player takes them for rocks. W-12 makes a crack that people can neither walk in nor cross a pit, filled brown. Right: data-pit=\"1\" on the seven closed ones, wall-t1f216, wall-ta51dd, wall-tbc40b, wall-t1282b, wall-tefd66, wall-tb2e1a and wall-t9b6af. The others open into the edge of the field and are part of its outline: close each as a pit of its own, along its two sides and across its outer end where the texture map shows the crack stop at the rock. They are the two beside the castle's way, x 550 to 570, north and south of (560, 944); those at (598, 905), (598, 1000), (630, 1010), (662, 865) and (695, 890). A crack narrower than 12 px is drawn 12 px wide (W-12), so most need widening; keep the ways between them open, above all at (560, 944). Also in: D-7, D-8, E-8."},
]
d['changes']=[
{"id":"F006","status":"fixed","why":"map.svg now draws dashed sides along floor-13 that fade out at its east end near (787, 850), and the arrow starts there; mg view shows snow and rock over the way, so dashes are right"},
{"id":"F007","status":"open","why":"the cartographer has not run since; wall-t7e1b3 still passes behind the spur at (681, 883), and the height map still shows the rock there on the floor side"},
{"id":"F008","status":"open","why":"the cartographer has not run since; the line still breaks off between (1337, 940) and (1329, 978), where the game map draws one cliff. It is a far cliff, so the new part is to be pale like wall-33 and wall-34 (W-06)"},
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 112/0 (Xarcabard), 2026-12-30

Two new medium findings for the cartographer: the far cliffs are not pale (W-06), the crevasses are not filled as pits (W-12). F006 is fixed; F007 and F008, both low, stay open, as the cartographer has not run since. The remark outpost-name is followed. All 39 cells were looked at.

## Routes

- Beaucedine Glacier to the field, K-9, J-9, I-8: open all the way, the way past the exit fades and the arrow leads on from it. Nothing raised.
- The field to Castle Zvahl Baileys, H-8, G-8, F-8, F-7, E-7, D-7: round the north end of the ledge at (727, 883), then between the crevasses and over the neck at (560, 944). The crevasses look like rocks: raised.
- The field to Uleguerand Range, F-7: up to the west ledge and down its ramp to the mouth at (752, 862). The ledge crosses over the mouth, and the dashed side below shows that the way goes on. Cleared up by the handoff uleguerand-mouth.
- The field to the plateau, G-7, H-7, I-7, I-6: the ramps at x 880 and x 1040 are open at both ends. The heights confirm the slope at x 1040 (7 to 24 yalm on the line measured).
- The plateau to the north way, I-6, I-5: a covered dead end. The far cliff over it is dark: raised.
- The field to the north-east and east ways, J-7, J-6, J-8: open mouths, covered dead ends. Nothing new; F008 lies here.
- The field to the southern loop and the south ways, G-9, G-10, G-11, I-9, I-10: all open. The dark far cliffs beside them read as walls: raised.
- Outpost, H-9: the dot stands on open snow and nothing is drawn there, as the remark asks.

## What I am unsure of

- **How many far cliffs W-06 means.** It names those south and east of the field. I listed those in the north and west too, by its check whether people can walk up to a cliff. The rings at (1024, 768) are among them, though the game map stresses them.
- **The crevasses.** The game map leaves them out, and no editor has spoken about them here. W-12 is a new rule of 2026-12-29. Widened to 12 px, the narrow ones may crowd the ways between them.
- **The spur at (681, 883), F007.** The walkable data goes in under this rock, while the height map shows none of that floor there. I went by the rock.
- **Barricades and beams on the snow** and **Castle Zvahl's towers** are left out, as on the game map. I raised nothing.

## Checks

- reach: all three exits can be reached. Three islands are parts of covered ways that a cliff on the land above crosses; the fourth, at (1152, 855), is a sliver where two lines meet.
- lint: the listing was cut after 11 of 36 loose ends. Those are far cliffs and the ends of ledges that run out into a slope; the rest I judged from the pictures.
- drops: 57 beside walked floor with no line. I read the tallest 17; they are the barricades and beams on the snow.
- stops: only unseen walls, no drop, so no red arrow is due.
- labels, leaders, decor-check, doors: nothing to raise.
- "Beaucedine Glacier" is spelled as on the game map; the brief now has it so too.
""")
