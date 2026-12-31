import json
json.dump({"format":"remapster-review-delta/1",
"summary":"Qulun Dome is on the map: trimmed whole, drawn from the data with both ways down open through doors _2k6 and _2k5, and named. The rest follows the original except where this zone differs. No fault found.",
"remarks":{
"surveyor:dome-in-data":"followed: the tunnels trim shows the dome's whole floor and both ways down to doors _2k5 and _2k6",
"cartographer:draw-the-dome":"followed: floor-13 with wall-t28098 and wall-t9467a closes all round and is open at both doors; no faded ends there",
"decorator:name-the-dome":"followed: Qulun Dome is a place name with a leader into the dome, no arrow and no link; the only landmark, dome-dais, is in the data"},
"coverage":{
"S1":"The chamber is as on the original. The new lamps and ornament of row 3 are thin things on level floor, too small to draw.",
"S2":"The chambers are as on the original and the game map. The gone ground of rows 2 and 4 is a few px wide, with chamber floor there by the cartographer's 3D check (small-changes); the pictures show only the chambers' roofs. Row 5 is a lamp and an ornament. Right to leave all out.",
"S3":"The west tunnel ends at a wall at x 1088, where the gate stands, with nothing behind it (F001, settled). The passage at H-7 is open and fades.",
"S4":"The burnt hole is gone and the dome stands in its place. The passage to 92/1 at K-8 is open. The original's red arrow there is left out: in 3D the tunnel climbs on to its mouth on map 1 without a step in view.",
"S5":"The dome's walls follow the texture and heights, and its north side is closed. Both doors are open necks. The shelf along the walls is no more than about 10 px wide and has no line (W-05). The small drops the check lists at (1533,869) to (1540,876) are the steps of dome-dais, the one at (1520,884) is a pillar's foot. The two fences and three pillars are small and left out (W-08). The name is clear of all lines and its leader ends in the middle of the dome.",
"S6":"The tunnel runs through door _2k4 into the new chamber and north through door _2k5. Both are open, the walls join, and the old arrow is gone.",
"whole":"Beside its original the map differs only at the dome, the new chamber, the closed west tunnel and the exits' names and arrows. The game map and the texture show no other way, wall or water. There are no exits here, so no exit arrows to check. The west tunnels are drawn from the game map, as the walkable data has no floor there. The remaining listed drops, at (1395,867), (1421,924) and by the vents at M-7 and N-7, are rough edges and things of about 1 yalm on ground as on the original."},
"new":[],"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0, fourth loop, of 92/15, Beadeaux [S]

Qulun Dome is trimmed, drawn and named as the remarks ask. There is no new finding and none is open.

## Routes

- The stairs to 92/1 at (1457, 1014) to Qulun Dome, by K-8, L-8, L-7: open through door _2k6. The original has a red arrow at these stairs; I followed the tunnel up to its mouth on map 1 in 3D and saw no step, so none is needed for a drop.
- Qulun Dome to the stairs to 92/1 at (1333, 783), by L-7, L-8, M-8, N-8, N-7, M-7, M-6, L-6, K-6, J-6: open through doors _2k5 and _2k4 and the crossing.
- The stairs to 92/1 at (1035, 881) to the west gate at (1088, 928), by H-7: ends at a wall, as settled in F001.
- The stairs to 92/1 at (779, 975) to those at (1035, 881), by F-8, F-7, G-7, G-8, H-7: open, as on the original.

## Unsure

- **Is the way from the dome up to map 1 at K-8 one-way?** The original marks it so. This zone's 3D shapes show a plain climb, but they cannot show a rule of the game. If it is one-way, the red arrow belongs here too.
- **Do doors _2k4, _2k5 and _2k6 open from both sides?** The data marks no direction. One that opens from one side only needs a red bar and arrow.
- **Does the west gate at (1088, 928) ever open?** The data lists no door there, so the map closes the way. If it opens, F001 is right after all.
- **Can players enter the west part, (714, 842) to (1088, 1011)?** The walkable data has no floor there. It is drawn because the game map shows it and the brief lists two stairs from 92/1.
- The game map is burnt away at the dome and the chamber beside it. Their shapes rest on the texture, the heights and the walkable floor.

One visit to the game would settle the first four.
""")
