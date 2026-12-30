import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map follows its original well and shows what the game has otherwise here: four closed tunnels end at their lids, the way behind the closed gate in K-5 is gone, four camp towers and the name Nashron's Fist are out, and the ramp in I-11 is open. What the original changed on master is in the map too. No findings.",
"remarks":{},
"coverage":{
"S1":"F-4: the tunnel ends at its lid with wall-201, where the texture stops too; nothing is drawn behind it, no name and no arrow",
"S2":"G-5, G-4, F-4: tower-ludiwa is gone; heights show the same cliffs, ledges and dead end as the original. The new ground is camp ground of the same shape, nothing to draw. Gate _2b0 is open",
"S3":"K-5: the map ends at the gate wall wall-ta0cec, clean at zoom 8 on both sides, nothing behind. tower-east-fort is gone. People reach the fort by the tunnel in J-6 (stops.png), so its full lines are right. Rows 7, 16, 19, 20: small camp gear on the same ground, nothing to draw",
"S4":"E-7: the tunnel ends at its lid with wall-202, nothing behind it. Gate _2b2 is open; row 18 is a small thing on the same ground",
"S5":"D-10, D-11: the tunnel ends at its lid with wall-203; tower-southwest-fort is gone, the gate walls still stand in the 3D view and stay drawn, gate _2b3 is open as the data lists a door",
"S6":"E-10: walls and ledge fit the heights; the new ground is of the same shape, nothing to draw",
"S7":"G-10: the tower and the name Nashron's Fist are gone; the 3D view and the texture show a grass island. The wooden bridge still stands and is drawn; row 23 is too small to draw",
"S8":"I-9: walls fit the heights; the 3D view shows only planks and bare ground on the same floor, too small to draw",
"S9":"D-12: the dead end fits the heights and the game map; only camp gear differs. The red arrow in E-12 stands as in the original",
"S10":"I-11: the ledge is open at the ramp; floor runs through from 47.6 to 39.9 yalm with no step over 1 yalm, so no arrow is right. ledge-126 and ledge-127 taper at the opening, which are the two loose ends lint lists: meant",
"S11":"J-12: the tunnel ends at its lid with wall-204, nothing behind it, no name and no arrow",
"whole":"Beside the original only the listed things differ: exits with names and arrows, towers, Nashron's Fist, the way in K-5, the ramp in I-11, title and compass. Water, bridges, trees, lighthouse and the red arrows in F-5, E-12 and F-12 are alike. The game map shows no road, water or building that is missing. No exit is left, so there is no exit name to check"},
"new":[],"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 217/0 (regeneration ticket #227)

No findings, none open. The 11 spots and the whole map were compared with the original, the data and the game map.

## Routes

- Ludiwa Spring (F-5) to the closed tunnel in F-4, by the gate in F-4: open, and the tunnel reads as a dead end.
- F-5 to E-7 and its closed tunnel, by F-6 and the bridge in F-7: clear.
- E-7 to Lake Jaroia, by E-8, F-8, F-9 and G-9; over the footbridge to the island in G-10: clear.
- Lake Jaroia to D-11 and its closed tunnel, by F-10, F-11 and E-11: clear.
- D-11 to the dead end in D-12, and from E-12 by the tunnel to Memjar Spring (F-13): clear; the drop in E-12 has its arrow.
- Lake Jaroia to the closed tunnel in J-12, by H-11 and the ramp in I-11: the ramp reads as open. Its heights confirm it.
- G-5 to the fort in K-6, by H-5, the bridge in H-6, I-7, the gate in I-6 and the tunnel in J-6: clear. I doubted that people reach the fort, as the game map does not draw it; stops.png shows that they do.
- The fort to the north, K-5: closed at the gate, nothing behind it.

## Unsure of

- **The gates.** In the 3D view the gates in I-6, D-11 and K-5 look alike, all with their wings shut. The first two, like those in F-4 and E-7, are drawn open because the data lists a door there; K-5 has none and is drawn closed. Whether the four doors open in this zone I could not see in the data.
- **K-5.** The original draws the way behind the gate with pale lines. It stays out here by E-11, as finding F001 settled.
- **Drops without an arrow.** stops.geojson also has places where people only get down in G-9, E-10 and E-11, where the map has no red arrow. The approved original has none there either, and the game does not differ, so I raised nothing.
- **The lighthouse in L-5.** The game map does not draw it. It stays as in the original.
- **Drops without a line.** The tool lists 360 beside walked floor that the original's list does not have. I looked at the start of that list only, not at each: the tallest are on the shore and cliffs in K-5, out of reach, and at the gates.
""")
