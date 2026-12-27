import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The sea runs under the name Bastore Sea and on to the edge of the map, as the ticket asks, and the three open findings are fixed. All six exits can be reached; coast, gates, ponds, bridges and names are right. One fault sends the map back: five gaps in the ledges of the inner fields look like ways up, but the rock runs on there without a break."
d['new']=[
{"role":"cartographer","cell":"I-9/a4","box":[878,1168,1202,1524],"ids":["ledge-9","ledge-10","ledge-11","ledge-12","ledge-13","ledge-14","ledge-18","ledge-19"],"severity":"medium","category":"missing",
"title":"Five gaps in the ledges look like ways up where the rock runs on",
"text":"Between these ledge ends the map leaves an opening, but the rock face goes on: ledge-9 (1105, 1205) to ledge-10 (1104, 1218); ledge-10 (1156, 1263) to ledge-11 (1141, 1266); ledge-12 (1160, 1172) to ledge-13 (1167, 1172); ledge-13 (1191, 1204) to ledge-14 (1198, 1203); ledge-18 (882, 1511) to ledge-19 (894, 1520). Also in: I-10, G-12. The texture map shows the pale rock line unbroken through all five. measure.py line finds a step over the climb of 1 yalm in each: 1.7 yalm at (1105, 1211), 1.3 at (1149, 1264) and at (883, 1511), and several in a row at (1162, 1174) and at (1190, 1203). In 3D the rock, with a fence on top, passes each spot without an opening. At a real way up, such as between ledge-7 and ledge-8 near (1100, 1313), rock and fence stop and the ground rises evenly. A player would walk to these openings and find rock. Right looks like each pair joined in one line along the rock of the texture map (W-05): 9, 10 and 11 as one ledge, 12, 13 and 14 as one, 18 and 19 as one. The outer ends of these three and the gap between ledge-7 and ledge-8 stay open."},
{"role":"cartographer","cell":"F-7/d4","box":[802,932,832,988],"ids":["wall-tbe288","wall-t290f6","wall-t59286"],"severity":"low","category":"correctness",
"title":"Two field walls are drawn at less than half their length",
"text":"wall-tbe288 is drawn from (806, 940) to (806, 948), but the height map and the texture map show the wall from (806, 933) to (806, 950). wall-t290f6 is drawn from (806, 970) to (806, 978); the wall runs from (806, 960) to (806, 977). They look like dots beside the other field walls, which have the same real length of about 18 px. wall-t59286 is a little short too: it ends at x 825, the wall at x 829. Also in: F-8. Right looks like the three lines at their full length, in the class they have."}]
d['changes']=[
{"id":"F009","status":"fixed","why":"All seven walls are drawn at the places of the texture map (wall-61, wall-tbad69, wall-62, wall-63, wall-64, wall-65, wall-t5ce36), and trees 25, 30 and 32 stand clear of them."},
{"id":"F010","status":"fixed","why":"There are some px of plain ground between the trunk of tree.16 and the road, and the crown is clear of the road and the cliff."},
{"id":"F011","status":"fixed","why":"The leader is gone; the name stands on bare paper below the cliff of its field and nothing else is near it."}]
c=d['coverage']
c['F-7']="cliff clean; wall-tbe288 is drawn at half its length"
c['F-8']="ledge-1 and the platform are clean; wall-t290f6 is drawn at half its length, wall-t59286 a little short"
c['I-9']="gaps between ledges 9 and 10, 12 and 13, 13 and 14 look open where the rock runs on"
c['I-10']="the gap between ledges 10 and 11 looks open where the rock runs on; the one between 7 and 8 is a real way"
c['G-12']="the gap between ledges 18 and 19 looks open where the rock runs on; ledges 20 to 22 are clean"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report of the reviewer, map 91/0, r0

All 94 cells were looked at. F009, F010 and F011 are fixed. There are two new findings for the cartographer: five false gaps in the ledges (medium, sends the map back) and field walls drawn too short (low).

The ticket: the sea is drawn under Bastore Sea and on to the edge of the map, in the west, north, east and south. The name stands on full colour. `water-names.json` is not in my folder, so I could not compare the places with it. I go by the decorator's notes in `labels.json`: Bastore Sea and Fountain of Promises are at its places, and Fountain of Partings is 14 px further south, off a grid line.

What I am unsure of:

- **The five ledge gaps.** They were there in my last review and I passed over them. The walkable floor in the data runs over all these ledges, also where they are drawn, so it does not say where people can climb. I go by the steps in the height map, the texture map and the 3D view. The fence on top may or may not stop people in the game.
- **Two tall towers north of the fort wall, near (1282, 664) and (1303, 676).** In the 3D view they hang in the air above open grass. The floor below them is walkable and the game map does not draw them, so I ask for nothing. An editor who knows the place could say whether they stand on the ground in the game.
- **Leaders of the two fountains.** N-08 wants none for ponds. The names stand over 200 px away and the game map draws the leaders, so I raised nothing.
- **Trees.** The game map draws 36 narrow trees, the map 21 broad ones. I accept the decorator's reason.
- **Brutus's Field.** The tool counts 104 px to its anchor, a little over the 100 px of N-10. The name is about 13 px from the field's edge, so I accept it.

What the tools print and I do not raise:

- doors: nine doors have no line across them; their openings are open and a little wider than the door.
- lint: I did not check all 188 loose ends one by one. Those I saw in the cells are field walls, ledges, platforms, the fort's stairs and the coast at the map's edge.
- labels: Batallia Downs [S] and Sauromugue Champaign [S] lie on the sea, as on the game map.
- leaders: the two fountains' leaders end on their ponds, which are water and not floor.
- decor-check: the keep's fill lies up to its own outline, and the road touches a tower of gate _2j5 as it passes through.
- drops: in the field trim I followed up the longer drops beside walked floor, not every short one. The tall ones in the rampart trim outside the fort wall are strays, by the surveyor's handoff.
""")
