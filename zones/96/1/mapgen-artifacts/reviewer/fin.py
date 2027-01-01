import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both changes of this run are on the map: the western covered way opens where the tunnel really is, and the western valley is open under its three towers. Every way, exit sign, gate and covered way reads right. What is wrong is inside the open fields: about 20 rock steps of 2.5 to 3 yalm have no line, while five low stone walls are drawn as if they were the drops."
d["remarks"]={"cartographer:west-tunnel-mouth":"followed","decorator:west-valley-open":"followed"}
d["changes"]=[{"id":"F004","status":"fixed","why":"On the map wall-64 ends at (712,1155) and wall-65 at (705,1163), with the mouth open between them. Both dashed sides start there and follow the tunnel floor of the texture map up to x = 736. Nothing lies across the mouth."}]
d["new"]=[
{"role":"cartographer","cell":"K-9/a1","box":[1382,1104,1405,1111],"ids":["floor-2","floor-3"],"severity":"medium","category":"missing",
"title":"Rock steps of 2.5 to 3 yalm in the open fields have no line",
"text":"The fields have curved rock steps with a sheer face that people cannot walk up, and the map shows plain floor there (W-05). In the height map each is a thin grey arc with a jump of 2.5 to 3.2 yalm across less than 1 px; the texture map and the 3D view show bare rock. Example: at (1393,1105) the floor goes from 15.8 to 19.1 yalm, and mg view from (1385,1095) at yaw 180 shows a rock face above eye height. svgq.py drops does not list them, as the height map is empty on the face itself; barriers.geojson has 2 to 3 yalm faces at most of them. Right: a short natural ledge along each arc, its ends open, as people walk round them. The steps of 18 px and longer, each by end, middle, end: "
"G-4 (939,558) (948,562) (956,554); G-5 (907,590) (916,594) (924,586) and (946,619) (942,628) (950,636); G-7 (836,950) (847,945) (857,947); H-8 (1063,1049) (1073,1048) (1078,1037); I-9 (1190,1139) (1200,1137) (1212,1142); I-10 (1165,1226) (1176,1231) (1177,1241), (1131,1266) (1140,1262) (1148,1270) and (1131,1294) (1140,1298) (1148,1290); F-10 (774,1319) (776,1329) (787,1334) and (804,1322) (812,1330) (821,1326); F-11 (774,1351) (776,1361) (787,1366); E-12 (586,1500) (593,1493) (590,1483); E-13 (659,1689) (657,1679) (662,1668); K-9 (1382,1107) (1392,1105) (1404,1110) and (1355,1106) (1364,1102) (1372,1110); L-9 (1546,1124) (1554,1132) (1550,1141). In H-5 one more runs about 3 px east of ledge-t2961a, by (978,590), from 28.3 down to 25.2 yalm. The points are good to about 1 px; take the exact course from the height map. Shorter steps, or those of about 2 yalm and less, can stay out if they read as specks. No way is closed by any of them, so no red arrow is needed."},
{"role":"cartographer","cell":"I-9/d2","box":[1196,1147,1212,1151],"ids":["ledge-t2961a","ledge-t34cad","ledge-t4d6fa","ledge-tebc27","ledge-t57dc2"],"severity":"low","category":"wrong",
"title":"Five ledges in the fields are low stone walls, not drops",
"text":"The handoff low-drops takes these five lines for drops of 1.6 yalm. They are free-standing stone walls with posts, about 1.6 yalm high and under 1 px thick, with the ground at nearly the same height on both sides: at (1204,1148) it is 28.1, 29.7 and 28.1 yalm. mg view from (1204,1162) at yaw 0 shows the wall of ledge-t57dc2 with its four posts, and from (990,590) at yaw 270 that of ledge-t2961a standing above the real rock step. They are 12 to 16 px long, the game map draws none, and others of the same kind, such as at (808,1320) and (1408,1078), are left out, so W-08 leaves them out. As drawn they look like cliffs and the real steps beside them are missing. Right: take out these five ids. Where a rock step runs close by, as at ledge-t2961a, its own ledge takes the place. Also in: G-5, H-5, G-6."}]
c=d["coverage"]
new="Rock steps of up to 3 yalm in the field have no line: new finding. "
for k,v in {
"G-4":"The field's wall is whole. "+new+"Here at (948,562).",
"G-5":"Both ways round the rock are open. "+new+"ledge-t34cad is a low stone wall, the second finding.",
"H-5":"The way to z2o6 is open. ledge-t2961a is a low stone wall; the real rock step 3 px east of it has no line. Both raised.",
"G-6":"The way to the northern gate is open, its deck over the road (F-07). ledge-t4d6fa is a low stone wall, raised.",
"G-7":"The road goes on from the gate into the wide canyon, walls whole. "+new+"Here at (847,945).",
"H-8":"The red arrow drop-north-yard points east, about 2 px off wall-12; the canyon is open. "+new+"Here at (1073,1048).",
"I-9":"The eastern gate reads right and wall-25 is a closed small rock. ledge-tebc27 and ledge-t57dc2 are low stone walls and the rock step at (1200,1137) has no line: both raised.",
"I-10":"The slope is open, its sides whole. "+new+"Three here.",
"F-10":"The mouth of the covered way is open. The spot at (809,1321) that drops lists is a low stone wall. "+new+"Two here.",
"F-11":"The field narrows to the open mouth of the covered way. "+new+"Here at (776,1361).",
"E-12":"The narrow way south is open all along. "+new+"Here at (593,1493).",
"E-13":"The ring round the rock is open, wall-24 closed. "+new+"Here at (657,1679).",
"K-9":"Walls whole, the way goes on east to the ledge. "+new+"Two here; the spots of drops at (1405,1078) and (1421,1120) are low stone walls.",
"L-9":"The ledge has its one red arrow east, the valley behind is whole. "+new+"Here at (1554,1132)."}.items(): c[k]=v
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 96/1, Fort Karugo-Narugo [S], regeneration ticket

All 61 cells looked at. F004 is fixed, and both remarks of this run are followed: west-tunnel-mouth and west-valley-open. Two new findings for the cartographer: rock steps in the fields without a line (medium), and five low stone walls drawn as ledges (low).

## Routes

- West Sarutabaruta [S] (D-14) to the southern gate: D-13, E-13, E-12, E-11. Open; both sides of the rock in E-13 can be walked.
- Southern gate to the eastern gate: covered way E-11 to F-11, then F-10, G-11, H-11 or H-10, I-10, I-9. Open. Raised: rock steps without a line.
- Eastern yard to the northern gate: I-8, H-8, H-7, G-7, G-6. Open. Raised: rock steps.
- Northern gate to the three northern exits to Meriphataud Mountains [S]: G-5, then H-4, I-5 or H-6 and H-7. Open, each ends at its sign.
- Eastern yard to the fourth exit to Meriphataud Mountains [S]: covered way J-9, K-9, L-9, M-8. One way, over the ledge with the red arrow.
- The ways to map 96/2: F-8, G-8, F-10, G-10, two in H-9, and F-9. All mouths open.
- Western valley: from the covered way in F-9 through E-9 to the shore. Open now; the towers no longer look like a barrier.
- The three bays in F-5, E-7 and D-12: each ends at its ledge above the shore.

## What I am unsure of

- **The severity of the missing steps.** I call it medium, as W-05 asks for a line and about 20 are missing. Nobody loses a way through them: people walk round each. The game map draws none, and the earlier reviews did not raise them: mine of 2026-12-28 said it had looked at only three drops. An editor may prefer the fields plain.
- **How the steps were found.** A script looked for thin gaps in the height map. I looked at three spots in 3D and at most of the others in the texture and height maps, not at every one. Whether people can climb one was not tried in the game.
- **Small hollows with water** (D-11, F-5, E-7 in the brief). They lie at the foot of the banks at the three bays, over 22 yalm down. I take them for the sea and ask for no pond.
- **Cliff lines on the headlands.** The game map has a few short lines inland of the coast, at about F-5, D-8 and D-9. Ours has none. Nobody gets there and W-06 leaves it open, so I raised nothing.
- **The door to the western valley** (_2op on 96/2). As before: I cannot see from the data whether it opens for players.
- **Exit z2o2.** As before: the data has no path east of the ledge at (1497,1152); the pictures show the ground.

## Checks that are not clean

- Lint: 12 loose ends. Two are the coast's open ends, meant; ten are the ends of the five stone walls.
- Drops: 13 spots. The tallest, and those I looked at in K-9, are low stone walls, not drops. The real steps are not in its list.
- Decor check: 5 fills on a wall, all explained by handoffs.
- Reach, doors, labels and leaders are clean.
""")
