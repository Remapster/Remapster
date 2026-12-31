import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The banner of Jeuno is there and stands clear on the open sea, and the five new remarks are followed. Ways, coasts, tower and the three exits are right. Open are four things: a crystal link that nearly shuts the only way to Port Jeuno, a missing name for the outpost, and the leaders of the two teleport names."
d["remarks"]={k:"followed" for k in ["cartographer:north-west-cave-covered","cartographer:south-cave-tunnel-covered","cartographer:crystal-chain-walls","decorator:tower-front-view","decorator:crystal-ridges-as-chains"]}
d["new"]=[
{"role":"decorator","cell":"J-8/a3","box":[1220,1024,1246,1060],"ids":["chain-corner"],"severity":"medium","category":"correctness",
 "title":"The crystal link nearly shuts the way into the south cave",
 "text":"At (1226, 1043) the west side of chain-corner leaves only about 2 px between it and the end of wall-tbadb1.3. This is the only way to Port Jeuno, about 7 px wide in the walkable data, and at normal size it looks shut. The texture shows the ridge farther north-east, beside the way: its middle runs from about (1225, 1027) to (1243, 1053), so the second point in crystal-ridges-as-chains, (1238, 1056), is about 6 px off. Right: the link along the ridge's true middle, so that the way beside it stays clearly open. If that is not enough, move it 1 or 2 px more to the north-east."},
{"role":"decorator","cell":"F-6/d3","box":[806,740,945,812],"ids":["great-wall-south"],"severity":"medium","category":"missing",
 "title":"The outpost has no name",
 "text":"The zone's markers have an outpost at (828, 786), beside the south buttress of the great wall. N-02 asks for its name, also where the game map prints none. Right: a label Outpost on the snow field near it, east of the buttress, clear of the buttresses, the chain and the plateau's wall and between the grid lines y 704 and 832; with a leader if it stands too far off. Also in: G-6."},
{"role":"decorator","cell":"G-8/a1","box":[684,955,860,1056],"ids":["teleport.undulating_confluence:288"],"severity":"medium","category":"readability",
 "title":"The leader of Escha - Zi'Tah ends on a wall and crosses the coast",
 "text":"The dot at (851, 964) sits on wall-tadf49, so it is unclear whether the teleport is on the snow or on the rock. The leader comes from the sea and crosses the coast wall-t5ca2f and then wall-tadf49, where N-11 allows one line. Right: the dot on the walked floor east of the wall, at about (866, 968), and the name near it, for example in two lines on the plateau at about (918, 1050), so that the leader crosses only wall-t4e779. Also in: E-8, F-8."},
{"role":"decorator","cell":"E-5/d3","box":[676,648,692,758],"ids":["teleport.swirling_vortex:25"],"severity":"low","category":"readability",
 "title":"The leader of Misareaux Coast runs along the cave's side",
 "text":"From about y 651 to 683 the upright leader at x 682 runs 0 to 5 px beside the dashed side wall-te125b, and its dot at (682, 746) touches the same line. N-11 keeps a leader clear of lines that run alongside, dashed ones too, and a dot off every line. Right: the dot in the middle of the cave's arm, at about (684, 752), and a slanted leader, or the name moved a little, so that it only crosses the cave's sides. It cannot reach the arm from the north without crossing some of them. Also in: E-6."},
{"role":"data","cell":"H-7/d3","box":[1025,882,1045,902],"ids":[],"severity":"low","category":"missing",
 "title":"The way to Dynamis - Qufim has no name",
 "text":"The brief's table of exits has Dynamis - Qufim (41) at (1035, 892), but exits.json has a name only for the other two teleports, to Misareaux Coast and Escha - Zi'Tah. N-02 names teleports, vortices and Cavernous Maws and does not say whether the hieroglyphics of Dynamis count. If they do, the name belongs here in the lettering of a door. For the editors to decide."}]
d["changes"]=[{"id":"F007","status":"fixed","why":"The round plan of the tower is gone. Both ledges now end under the outline of the tower drawn from the front, and no gap shows at either end."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 126/0 (Qufim Island)

All 58 cells looked at. Five new findings: three medium and one low for the decorator, one low for the editors. F007 is fixed, and all five new remarks are followed.

## The ticket

The banner of Jeuno is there, at full size on the open sea in J-9 to L-11. `svgq.py banner` finds nothing under it. Its words stand between two grid lines and clear of the other names.

## Findings

- **J-8, medium:** the crystal link chain-corner leaves about 2 px of the only way to Port Jeuno. The points in crystal-ridges-as-chains lie up to 6 px off the ridge in the texture.
- **F-6, medium:** the outpost at (828, 786) has no name (N-02).
- **G-8, medium:** the dot of Escha - Zi'Tah sits on a wall, and its leader crosses the coast and the plateau's edge.
- **E-5, low:** the leader of Misareaux Coast runs along the cave's dashed side.
- **H-7, low, for the editors:** the way to Dynamis - Qufim has no name.

## Routes

- Behemoth's Dominion to the snow field, D-5, E-5, F-5, G-5: reads as a covered way; its two dead-end arms are closed. The leader of Misareaux Coast raised.
- Snow field to Lower Delkfutt's Tower, G-6, F-6: the way through the great wall is open and ends at the tower.
- Snow field to the south-west beach, G-7, G-8, F-8: open. The leader of Escha - Zi'Tah raised.
- Snow field round the water hole to the east field, G-6, H-6, H-7, I-7, and by G-7, G-8, H-8: all ways between the plateaus open, also round the ends of the crystal chains.
- East field to Port Jeuno, I-8, J-8, I-9, I-10, I-11: the covered way reads well; the link at its east mouth raised.

## What I am unsure of, for the editors

- **Dynamis - Qufim:** N-02 does not say whether its hieroglyphics count as a teleport.
- **The crystal link in J-8:** the finding asks for other points than Bev's remark gives. An editor may want to settle it.
- **Ice floes in the water hole:** by the walkable data people can step onto them. The map shows plain water; nobody has tried it in the game.
- **The leader of Delkfutt's Tower** crosses both sides of the cave, where N-11 allows one line. No way from the free land in the north avoids that, and it reads clearly.
- **Lower Delkfutt's Tower's arrow** starts on the far side of the tower from its entrance, because the way in ends under the tower.
- **The coast far west and east** is from the game map alone, as the data has no ground there.

## What the checks still print

- **Labels:** Lower Delkfutt's Tower is flagged by the box round its three lines; its letters touch neither the grid line, the coast nor the tower. Port Jeuno stands on water, as there is no land near the exit.
- **Reach:** the two islands in F-6 are the feet of the great wall's buttresses, hidden under it.
- **Loose ends:** the open coast ends and pale ledges are open on the game map too; the ends of wall-15 and wall-16 are the ends of the crystal ridges.
- **Drops:** 21 with no line, at most 3.8 yalm high and 3.4 long. I went by the list and did not open each spot. The four of `stops.geojson` lie at the crystal ridges, and all have a way back up.
- **Decor on walls:** the great wall and the tower lie over wall lines on purpose.
""")
