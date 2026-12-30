import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-10":"cliffs wall-8, wall-9, wall-10 join; clean","J-10":"cliff ends wall-24 and wall-33 taper; clean","I-11":"only the tapered cliff end wall-25; clean"})
d['summary']=("Cliffs, courts, tunnels and exits still follow the data, and every exit has its name. The new second line has not been made room for: the middle Quicksand Caves covers a sand pit, and grid lines run through the other two. "
"Three exits that lie in tunnels under the desert have an arrow on the open sand, where the style guide now asks for a leader to the tunnel's mouth.")
d['new']=[
{"role":"decorator","cell":"G-8/c1","box":[892,953,1192,1031],"ids":["exit.zone_line:z36a"],"severity":"medium","category":"readability",
"title":"The middle Quicksand Caves covers a sand pit",
"text":"The letter Q lies right over the pit ledge-3 (905,970 to 920,979), so the pit reads as a blot in the letter, and the tops of the tall letters touch the grid line y 960. A label crosses no line (N-06) and lies between two grid lines (N-05). This is what the ticket asks to put right: the second line pushed the name up. Right is: name and number in one piece, clear of both pits (ledge-3, ledge-4), the court and the dashed tunnel, between y 960 and 1088, close to the way they belong to. No free box of 300 x 78 px is near, but by the letters I measured one place that should fit: the label's middle at about 1125,1027 (offset about [45, -43.5] from the present anchor). The name then runs from about x 979 to 1271 below the pits, and the number stands right of the tunnel. The present arrow would run into the number there, so it has to go or turn; see the finding on the exits under the desert. Check it on the preview, as the box check will still report the box. Also in: H-8, I-8."},
{"role":"decorator","cell":"J-6/d1","box":[1215,677,1515,756],"ids":["exit.zone_line:z366","exit.zone_line:z368"],"severity":"medium","category":"design",
"title":"Grid lines run through two Quicksand Caves labels",
"text":"With the second line, two exit labels no longer lie between two grid lines (N-05). The north-east one (z366): the line y 704 runs through the foot of the name. The south one (z368): the number Map #2 stands on the line y 1472, which cuts the tail of its p. Right is: each name with its number between two lines, still near its arrow. By svgq.py labelspot the south one is free 10 px higher (box 789,1391 to 1089,1469). For the north-east one, about 30 px lower fits between the lines (box about 1215,707 to 1515,785), right above and beside the arrow's tip at 1276,772; keep the tip clear of the letters. Also in: J-5, K-6, G-11, H-11."},
{"role":"decorator","cell":"H-8/d4","box":[943,1041,1123,1387],"ids":["exit.zone_line:z36a","exit.zone_line:z36c","exit.zone_line:z368"],"severity":"medium","category":"design",
"title":"Three exits under the desert have an arrow on the sand above",
"text":"The exits to Quicksand Caves in the middle (z36a) and the south (z368) and to the Cloister of Tremors (z36c) lie in tunnels that run under the open desert. Their arrows start on the sand above, at 1080,1071, 943,1303 and 1037,1136, so that a player looks for a way out in the middle of open ground, where there is none. For a tunnel under other floor the style guide wants the exit shown at the tunnel's mouth: its name with a leader, and no arrow on the floor above (E-08, 2026-12-29). Right is: take these three arrows away and lead each name to its mouth in the sunken court: about 1013,1040 for z36a, 979,1076 for z36c, 979,1236 for z368. The leaders are slanted, run along no wall or dashed side, and cross at most one line. Without its arrow Cloister of Tremors can also move left, away from the cliff wall-8. The arrows of the west, east and north-east exits stand on land outside the floor and stay. Also in: H-9, G-10."}]
d['changes']=[{"id":"F002","status":"open","why":"Looked at the finished map at F-9/d3: pond.garidav and its edge are unchanged, still straight pieces with sharp corners. It stays a blemish; round it only if the hole in floor-1 stays covered all round."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of map 114/0, regeneration ticket

The ticket's fault is still on the map. Three new findings, all medium, all for the decorator; F002 (the pond's hard corners, low) stays open.

- The middle Quicksand Caves covers a sand pit with its Q and touches a grid line.
- Grid lines run through the north-east and the south Quicksand Caves label.
- Three exits in tunnels under the desert have an arrow on the sand above; the style guide now asks for a leader to the tunnel's mouth (E-08).

All 39 cells were looked at. Walls, floors, courts, tunnels and landmarks need nothing.

## Routes

- West exit (E-9) to the oasis and the Outpost (F-9, F-10): open, clear.
- West exit to the north exit (F-8, G-7, H-6, I-6): open. The cliff across the north tunnel lies above it; its mouth is open.
- North exit to the north-west court (G-6, G-7): open at both ends. It leads to no exit, and the data has no tunnel there.
- Desert to the north-east exit (J-8, J-7, K-7): round the cliff, into the court, by its gate into the dashed tunnel. The name is cut by a grid line: raised.
- Desert to the east exit (J-8, K-8, K-9): mouth open, clear.
- Desert to the middle court and its two exits (H-8, H-9): both gates open. The arrows on the open sand mislead: raised.
- Desert to the south exit (G-9, G-10, H-10, G-11): court open, gate open. Arrow and grid line: raised.

## Unsure

- **Arrows under the desert.** E-08 says this in a paragraph that begins with jungle tunnels. I read "such a tunnel" as any tunnel under other floor. The north exit's tunnel also ends under open ground, but the game map prints an arrow for it, so I left it out of the finding. An editor could settle both.
- **Place for the middle label.** I worked out the proposed place from the letters' measures, not from a drawn preview. No free box of its size is near.
- **Middle court, H-8.** The data counts its floor as not reached. An earlier session saw a sand ramp up its east arm in the heights and in 3D, and the game map draws that end open. I did not look at it in 3D again.
- **Five sand pits** (ledge-1 to ledge-5). They have the fill of a hole (W-11), and people can drop in. The data shows no way out, so the brown of a pit (W-12) could be meant instead. I raised nothing.
- **Ground outside the cliffs.** The data has walkable ground there. The map ends at the cliffs as the game map does.

## Checks

- Reach: only the seven places that handoffs call meant.
- Loose ends: 27, all cliffs that run on outside the ring or open arms of the courts.
- Doors: none on this map. Leaders and decor: OK.
- Drops without a line: 391 reported. I read the 40 tallest; they lie at the roofs over the tunnels and past the exits. For the rest I rely on the pictures and on the earlier review, which sorted them; the drawing's lines are the same in the pictures.
- Labels: Cloister of Tremors is flagged for its box; its letters stand about 4 px clear of the cliff.
''')
