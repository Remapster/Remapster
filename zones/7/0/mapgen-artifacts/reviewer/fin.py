import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ways, bridges, exits, names and gas marks are right, and the arrow drop-z074 changed on master is kept. The Tor is redrawn with thin smooth lines, its ledges stand apart, and both open findings are fixed. One rock at its north-west corner is missing: the map shows ground and a stray curl of line there."
d['remarks']={
"cartographer:tor-fine-lines":"followed, but for the rock at the north-west corner: see the finding. The ledges follow the heights on quarter px, with no zigzag, and stay apart; the lowest ledge from (1352,1134) to (1355,1142), (1319,1035), (1262,1044) and (1377,1166) are right.",
"decorator:tor-fine-lines":"followed: the cliff lines have one thin width, run smooth along the new floor, and the pale rock tone fills the faces. No arrow and no route.",
"reviewer:tor-fine-lines":"followed: I looked at the whole Tor at zoom 9 and at the four named spots at zoom 14 to 16, beside the heights."}
d['new']=[
{"role":"cartographer","cell":"J-8/b3","box":[1259,1023,1267,1032],"ids":["floor-200","cliff-1"],"severity":"medium","category":"missing",
"title":"The tall rock at the Tor's north-west corner is drawn as ground, with a stray curl",
"text":"A tall pillar of rock stands against the Tor's corner from about x 1260 to 1266, y 1024 to 1031, some 40 square yalms or more. The height map shows its rim, 2 to 3 yalms over the ground, as a ring from (1260,1031) by (1260,1025) and (1263,1024) to (1266,1029); inside, the rock is cut off and the ground's height shows. In 3D, from (1252,1032) facing yaw 65 and from (1263,1016) facing south, it is taller than a player and nobody walks there. The hole of floor-200 takes in only a bit of that rim, about 3 px, at (1262,1025), joined by a hair: floor lies where the rock stands, and the cliff line round the bit reads as a stray curl (handoff tor-hook). Right looks like this: the hole of floor-200 takes in the whole rock, along its outer rim and joined to the Tor's foot, and the curl is gone. The ground west and north of it stays open. The decorator's cliff line and rock tone, and the dark ground ways-east, then follow the new edge."},
{"role":"cartographer","cell":"F-8/b1","box":[757,964,771,975],"ids":["wall-627","wall-t97330.1"],"severity":"low","category":"correctness",
"title":"A loose stub of wall where the hill meets the plain's edge at (765,971)",
"text":"wall-627 doubles back on itself between (764,969), (769,968) and (765,972), and wall-t97330.1 starts at (765,972) beyond it. At high zoom a thick stub with a round end sticks out into the land west of the join, with a small notch of paper above it. Right looks like this: the plain's edge ends on the hill's east side near (767,969) and nothing pokes out past it (W-04). The hill stays joined to the land in the south, and no way changes."}]
d['changes']=[
{"id":"F008","status":"fixed","why":"The plain's edge runs in one line from (633,1021) to (633,1030), the rock is a small closed outline of its own, and the gap west of it reads as open."},
{"id":"F009","status":"fixed","why":"The straight edge at x 1377 is gone: the edge follows the rock's uneven outline, takes in wall-532 with no slit of ground, and the cliff line and rock tone follow it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 7/0 (Attohwa Chasm)

All 35 cells looked at. F008 and F009 are fixed. Two new findings for the cartographer: a tall rock at the Tor's north-west corner drawn as ground with a stray curl (medium), and a loose stub of wall at (765,971) (low). The changed remarks tor-fine-lines are followed but for that rock. The arrow drop-z074, changed on master, is kept.

- The checks: the doors flagged are the miasmas, open and unmarked as the remark miasmas asks. The islands and slivers are the Tor's narrow ledges. The drops listed are its cliffs, whose lines the decorator draws, and the feet of the hills. Exit z074 ends in a one-way drop with its red arrow.
- decor-check lists the dark ground and the gas marks on the walls: both lie so on purpose.
- The leader of Parradamo Tor crosses two hills and the cliffs, as it must to reach the top. That of Kabhukka's Claws ends in a hill, as on the game map.

## Routes

- Exit z072 to the west plain: G-7, G-6 over the bridge at (852,816), F-6. Clear.
- West plain north to south: F-6, E-7, E-8, F-9, F-10. The maze reads well, the gas marks read as blocked.
- West plain to the east plain: F-7, G-7, H-8 over the bridge at (976,1004), H-9 over (1012,1136), then I-8. Clear.
- Exit z074 to the east plain: H-7, H-8 down the drop, I-8. The red arrow says it is one way.
- Exit z070 to both plains: G-10, G-9 to the west plain; H-9 over the bridge at (1012,1200), H-10 to the east plain. Clear.
- Round the foot of Parradamo Tor: J-8, K-8, K-9, J-9. Closed at (1371,1055) and (1282,1178); the heights show rock about 3 yalms or more over the ground at both, so this is right. The rock at (1263,1027) is raised.
- From the ground to the lowest ledge: K-9 at (1371,1097) and (1367,1107), both open.

## Unsure

- **The way at (1380,1052)**, east of the Tor: the hill wall-t0fa01 closes it. It is a low saddle in the data, about as steep as the boulder chain at (1470,1124), which the test in the game found closed. Somebody in the game could try it, as for the like spot at (1300,1272).
- **The way up the Tor** above the lowest ledge comes from the heights only.
- **Where a ledge touches the ground** at (1257,1139), (1325,1175) and (1335,1179) there is no line. Whether people can walk up there is not tested.
- **Ledge ways along the chasm**: the short lines at (861,871), (1002,1160) and (1020,1159) are drops of about 20 yalm. If players use them as a way down, each needs a small red arrow (E-09).
""")
print(len(d['coverage']))
