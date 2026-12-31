import json
d={"format":"remapster-review-delta/1",
"summary":"The four gone exits are closed at the right places with nothing left behind them, and the seven names of shut buildings are gone while their gold shapes stay. All else matches the original. One thing is missing: the only way out of this zone, to Windurst Walls at the foot of the tower, has no name.",
"remarks":{},
"coverage":{
"S1":"wall-24 closes the mouth of the canal way where the 3D view shows a shut stone gate; covered way, stairs, name and arrow are gone, and the hill's ledges join up. The House of the Hero keeps its shape without its name; the lost walls are inside it.",
"S2":"Yoran-Oran's Manor: only inner walls and floor are gone, the outside stands in height and texture; gold stays, name and leader gone. Right.",
"S3":"Heavens Tower keeps its gold and loses its name, as N-15 says. The way in under the gold stays hidden (R-06). The exit at its door has no name: see the finding.",
"S4":"Zonpa-Zippa's Manor: inner walls and a step gone, outside unchanged; gold stays, name gone. Right.",
"S5":"Consulate of Jeuno and Shantotto's Manor: only inner parts gone, outlines and porch stand; names and leaders gone. Right.",
"S6":"wall-22 closes the road on the unseen wall at (400,813) to (411,843) and meets both sides; nothing drawn behind it.",
"S7":"Koru-Moru's Manor: inner walls and floor gone, terraces and outside stand; gold stays, name gone. Right.",
"S8":"wall-tbc5ee closes the arch on the unseen wall at x 284; stairs inside, name and arrow gone, the front steps and both mounds stay. Right.",
"S9":"wall-23 closes the road on the unseen wall at (1329,1775) to (1353,1766) and joins wall-15 and wall-te2de4; nothing drawn behind it.",
"whole":"Compared with the original and with this zone's floor and texture: isles, bridges, water and ledges are the same, and no other change was found. No exit has a name or arrow, though the brief lists one to Windurst Walls: see the finding. The new reach line at E-5 (5 px beside the manor) is the same drawing as the original's."},
"new":[{"role":"decorator","cell":"H-7/b1","box":[1002,840,1060,880],"ids":[],"severity":"medium","category":"missing",
"title":"The exit to Windurst Walls has no name",
"text":"The brief's table of exits has one exit here, to Windurst Walls (239) at (1031, 854), set by hand and without an id, so it was not in labels.json from the start. It lies at the archway of the tower, on floor of the data, and the 3D view shows a glowing door at the end of that archway. E-04 asks for a label at an exit through a door that only the list of exits has. With the other four exits closed, the map now shows no way out at all. Right would be: an exit label 'Windurst Walls' of type exit in the look of an exit to a City (E-06), with an arrow or a leader of its own that ends at the archway, so that it does not read as the name of the tower. The tower itself stays without a name (N-15). If the format cannot hold an exit without an id, say so in a handoff for the editor."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 296/0, Dynamis - Windurst [D]

An alternate of 239/0. Looked at: S1 to S9, the whole map beside its original, 3D views of the canal gate, the tower's door, the west and south roads, the Residential Area arch and North Auction House. One finding, for the decorator: the exit to Windurst Walls has no name.

## Routes

- Tower ring (H-7) to the west isle (F-7), by the bridge at G-7: open. The exit at the tower's door has no name: raised.
- West isle to the closed west road (C-6), by the bridge at D-6: ends at a wall, reads as closed.
- West isle to the House of the Hero (G-3), by F-5 and the bridge at G-4: open.
- House of the Hero to the canal gate (H-3), by H-4 and I-4: the way ends at wall-24. The 3D view shows a shut stone gate there: cleared up.
- House of the Hero to the east isle (K-5, K-6, K-7), by the bridge at I-4 and J-5: open.
- East isle to North Auction House (J-11), by J-8, J-9 and I-10: open.
- West isle to H-10, by the bridges at F-9 and G-10: open.
- North Auction House to the closed south road (J-14), by J-12 and J-13: ends at a wall, reads as closed.
- H-11 to the closed arch of the Residential Area (B-13), by G-12, F-13 and D-13: ends at the facade, reads as closed.

## Checks

- lint, doors, labels, leaders and decor-check: nothing but what the approved original has too.
- reach: one new line, 5 px beside Yoran-Oran's Manor (E-5). The drawing there is the original's; no finding.
- drops: the long list is mostly the manors' terrace walls, which the original leaves without a line too.

## Unsure of

- The canal gate is shut in the 3D view, but the data has floor behind it and no door. Not tried in the game.
- The unseen wall in the tower's archway at y 838 lies behind the exit point and under the gold, so it changes nothing people see. The exit's position is set by hand and not exact.
- North Auction House keeps its name. Its door and windows are shuttered here, but the original draws no room there either, so I read N-15 as not taking it out. An editor may see it otherwise.
- This map has no game map, so nothing could be compared with one.
""")
