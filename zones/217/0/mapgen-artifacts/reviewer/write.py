import json
new=[
{"role":"decorator","cell":"E-7/c3","box":[636,891,647,903],"ids":["gate-west-2","gate-southwest-1"],"severity":"medium","category":"missing",
"title":"Two of the four gates have only one of their two lines",
"text":"A gate that stands shut across an open way is two thin lines close together, straight across the way from wall to wall (R-03). The gates in F-4 and I-6 have both (gate-north-1 and -2, gate-east-1 and -2). The gate in E-7 has only gate-west-2: its line on the north-west side is missing, so the mark is a bracket open to the tunnel. The gate in D-11 has only gate-southwest-1: its south line is missing. Also in: D-11. The original has both lines at each (gate-west-1, gate-southwest-2); the brief lists the two under 'Not carried over'. The game does not differ here: the data has a door at each (_2b2, _2b3), and in the 3D view both gates stand there with their wings shut. The exit that is gone in E-7 lies farther on, at the lid of the tunnel, and what is gone in D-11 is the tower, not the gate. Right: add gate-west-1 as M638.06,897.06 L642.06,893.06 L643.12,894.12 L639.12,898.12 Z and gate-southwest-2 as M557,1378.25 L563,1378.25 L563,1379.75 L557,1379.75 Z, both rm-f-ink on decorations, where the original has them. Keep the two lines that are there, and the openings in the walls."},
{"role":"compose","cell":"F-3/d3","box":[703,378,837,406],"ids":["teleport.maw_abyssea_right:104"],"severity":"low","category":"readability",
"title":"The name of the Maw stands far from it",
"text":"Jugner Forest names the zone that the Cavernous Maw in F-4, at (768, 496), leads to. Such a name stands beside the Maw (N-02), but this one is centred at (770, 392), about 104 px above it and a grid line away, with no leader. With only the map one cannot tell what it belongs to. There is bare paper nearer: right above the way in F-4, for example centred near (840, 464), below the grid line at y 448."}]
cov={
"S1":"the tunnel of the gone exit ends at its lid with wall-201, nothing behind it, no name or arrow of the old exit; the name of the Maw stands far off (raised for compose)",
"S2":"tower-ludiwa is gone as in the game; the gate in F-4 has both lines; new ground in G-4 and G-5 is camp ground of the same shape, so walls and floor stay",
"S3":"the map ends at the closed gate wall-ta0cec, whole and joined at both ends, nothing north of it; the tower is gone; the gate in I-6 has both lines; the other places are camp gear too small to draw",
"S4":"the tunnel ends at its lid with wall-202; the gate at door _2b2 lacks its north-west line, gate-west-1 (raised)",
"S5":"the tunnel ends at its lid with wall-203, the tower is gone; the gate at door _2b3 lacks its south line, gate-southwest-2 (raised)",
"S6":"only camp gear and the ground under it differ; cliff and ledge fit the height map as in the original",
"S7":"tower and name of Nashron's Fist are gone, the texture shows bare grass on the island; the footbridge is there in the texture and stays",
"S8":"new ground is camp ground in the same shape; the walls fit the heights, the dead end stays",
"S9":"only small camp gear differs; the dead end and the drop with its red arrow are as in the original",
"S10":"the ramp between ledge-126 and ledge-127 is open: unbroken floor from 47.6 to 39.9 yalms, so no red arrow; both ledges end at the smooth slope",
"S11":"the tunnel ends at its lid with wall-204, nothing behind it, no name or arrow left",
"whole":"ways, coast, water, bridges, trees and lighthouse are as in the original; the four exits with names and arrows, four towers, Nashron's Fist and the way in K-5 are gone with reason; no further way, road or building in the texture or game map. Two gates lack a line and the Maw's name is far from it (both raised)"}
json.dump({"format":"remapster-review-delta/1","summary":"The map follows its original well: the four closed tunnels end at their lids, the way behind the gate in K-5 is gone, and the ramp in I-11 is open. The gates in E-7 and D-11 have only one of their two lines, and the name at the Maw in F-4 stands far from it.","remarks":{},"coverage":cov,"new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 217/0 (regeneration ticket #1933)

Two findings. One is medium, for the decorator: the gates in E-7 and D-11 have only one of their two lines. One is low, for compose: the name Jugner Forest stands far from the Maw in F-4. The 11 spots and the whole map were compared with the original, the data and the game map.

## Routes

- Ludiwa Spring (F-5) to the closed tunnel in F-4, by the gate in F-4: open up to the gate, which has both lines; the tunnel reads as a dead end. Raised: nothing ties the name Jugner Forest in F-3 to the Maw.
- F-5 to E-7 and its closed tunnel, by F-6 and the bridge in F-7: clear up to the gate in E-7. Raised: it has one line.
- E-7 to Lake Jaroia, by E-8, F-8, F-9 and G-9; over the footbridge to the island in G-10: clear.
- Lake Jaroia to D-11 and its closed tunnel, by F-10, F-11 and E-11: clear up to the gate in D-11. Raised: it has one line.
- D-11 to the dead end in D-12, and from E-12 by the tunnel to Memjar Spring (F-13): clear; the drop in E-12 has its arrow.
- Lake Jaroia to the closed tunnel in J-12, by H-11 and the ramp in I-11: the ramp reads as open. Its heights confirm it.
- G-5 to the fort in K-6, by H-5, the bridge in H-6, I-7, the gate in I-6 and the tunnel in J-6: clear; the gate has both lines.
- The fort to the north, K-5: closed at the gate, nothing behind it.

## Unsure of

- **The gates.** The 3D view shows the gates in E-7 and D-11 with their wings shut. Whether the four doors open in this zone I could not see in the data. They keep their openings, as the data has a door at each; K-5 has none and is drawn closed.
- **Place of the Maw's name.** The spot the finding proposes, near (840, 464), is an example read off the picture. I did not test it with a tool.
- **Drops.** From the last run's report, not looked at again: G-8, E-10 and E-11 have drops in stops.geojson without a red arrow. The original has none there either, and the game does not differ.
- **The lighthouse in L-5.** The game map does not draw it. It stays as in the original.
""")
