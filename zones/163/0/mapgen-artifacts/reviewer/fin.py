import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clear and true to the data: one way leads from the exit through the antechamber and the open door to the chamber with its eight pillars. Walls join, no way is shut by mistake and the exit has its name and arrow. Two low points are left: the second line of the title, and the ruler-straight end of the south-east corridor."
d['coverage']['F-6']="both wall lines on the rock foot; the hanging cloth and its pole are rightly left out"
d['coverage']['L-9']="wall-6 closes the corridor where the ground ends, right by E-01, but as a straight line with square corners (low finding); wall-7 clean"
d['coverage']['M-9']="wall-5 and wall-6 meet; no exit or floor in the data behind the end. The straight end is the low finding of L-9"
d['new']=[
{"role":"data","cell":"H-2","box":[835,190,1215,235],"ids":["title.line"],"severity":"low","category":"wrong",
 "title":"The title's second line says Map #1 - West Entrance",
 "text":"The line under the title reads 'Map #1 - West Entrance'. The brief knows one map of this zone (the game's map 0, 'Remapster map none'), and no file given to me has the name West Entrance. A number and an entrance make a player look for a second map, and the map shows the whole way from the exit to the chamber, not only an entrance. I cannot see zone.json, so please check there whether the line is meant. If the zone has only this map, the title needs no second line."},
{"role":"cartographer","cell":"L-9/d3","box":[1553,1176,1648,1192],"ids":["wall-6"],"severity":"low","category":"design",
 "title":"wall-6 ends the rock corridor with a straight line",
 "text":"wall-6 closes the south-east corridor in the right place, but as one straight stroke of 95 px with two square corners. Ground and sides are rock there, so by W-01 the line is uneven, and the style guide's picture for E-01 shows such an end uneven too. As it is, it looks like a built wall or a cut-off picture. Right would be one or two points between the ends, a few px off the straight line and inside the floor's edge at y 1184, with floor-1 following the same points. The way stays closed. Also in: M-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 163/0, Sacrificial Chamber

All 31 cells were looked at. Two new findings, both low: the title's second line (data) and the straight end of the south-east corridor (cartographer).

## Routes

- Exit to Temple of Uggalepih to the antechamber: D-8, E-8, E-7, F-7, F-6, F-5. Open all the way. The tunnel climbs about 11 yalms to the exit as a smooth slope, so no line across it is right.
- Antechamber to the chamber: G-5, H-5, I-5, J-5, K-6. Door _4j1 reads as a narrow open doorway. `svgq.py doors` calls it "wall through" because the door's box is wider than the floor between the rock piles; the heights show about the drawn 42 px.
- Round the chamber: K-5, L-6, L-7, K-7, J-7, J-6. Eight closed pillars, open ground between them and behind them.
- Chamber to the south-east end: L-7, L-8, M-8, L-9, M-9. A closed end without a name. Raised: its line is straight in a rock cave.

## Checks

- lint, reach, labels, leaders and decor-check are clean.
- Drops: those at 958,654, 964,552 and 986,554 are props and rock beside the door, outside the walls. Those at 530,994 and 448,1068 are banks beside the way at the exit. The three farther south lie behind the zone line, where nothing is drawn.
- No large piece of ground is out of reach. There is no red arrow, and none is needed.

## Unsure

- South-east end (1600, 1184): in 3D the corridor simply stops at an open edge. The data has no exit or floor behind it, so E-01 closes it. Whether players in the game see a wall there or are stopped earlier, the data does not tell.
- Title line "Map #1 - West Entrance": I have no zone.json, so I cannot tell whether it is meant.
- There is no game map, so landmarks and names could not be compared with one.
""")
