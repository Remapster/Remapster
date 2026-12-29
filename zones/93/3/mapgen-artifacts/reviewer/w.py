import json
d={"format":"remapster-review-delta/1",
"summary":"The map is clean and can be followed: four tunnels, the cavern with its footbridge, the western decks with their stairs and the three gates are all in place and joined as in the data. Every passage and door is open, and the levels read by tone and ledge. One low blemish is left, the line round the planks of the south-west deck.",
"remarks":{},
"coverage":{
"G-7":"The wide north-west cave and its neck to the south follow the texture and the game map; clean.",
"H-7":"The northern tunnel narrows and bends south as in the data; clean.",
"G-8":"Passage to 93/15 at (896, 992) is open and fades out; the junction and the dead-end western cave are right. The dark patch at the junction is not on the game map, so leaving it out is fine.",
"H-8":"Decks, top platform, covered way (dashed) and the four flights checked against heights and in 3D: each flight is open at both ends and closed at its sides. Footbridge edges solid, with a faint line below it. The bank and shelf in the north-west cannot be walked to, so that island is right; the 1.1 yalm drop that the tool lists at (1010, 1002) is part of the slope of that bank and needs no line. The other listed drops have their line just off, at the tunnel mouths.",
"I-8":"Gates _kl1 and _kl2 are open, with dashed sides fading out. The banks between them are 5 to 6 yalm high with steep sides, so their ledges are right. The gallery that the game map shows farther east is on map 93/4, about 20 yalm up; rightly left out.",
"G-9":"Only the passage to 93/15 at (960, 1120): open and fading; clean.",
"H-9":"South landing, tunnel and fork are right and joined. wall-7 beside the planks of the south-west deck is drawn as natural (low).",
"I-9":"Gate _kl3 is open, and the bank south of it is closed by its ledge; clean.",
"H-10":"Passage to 93/15 at (992, 1216) is open and fades out; the south-east tunnel bends as in the data; clean.",
"I-10":"Passage to 93/4 at (1088, 1248) is open and fades out like the others; clean."},
"new":[{"role":"cartographer","cell":"H-9/b1","box":[990,1092,1018,1105],"ids":["wall-7"],"severity":"low","category":"design",
"title":"wall-7 beside the planks is drawn as a natural wall",
"text":"wall-7 is the south edge of the south-west deck, whose floor (floor-10) is planks, but it has the natural class and shows as an uneven line. By W-01 a wall beside planks is built and straight, as at the south landing of the footbridge and the other sides of this deck. Right: the class rm-s-wall_built on wall-7, on the same course from (1016, 1103) to (992, 1094) in one or two straight strokes, with floor-10 ending on it. The tunnel wall wall-11, which starts at its west end, stays natural."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 93/3, Ruhotz Silvermines

All 10 cells looked at. One finding, low: wall-7 beside the planks of the south-west deck has the natural class.

Unsure of:

- **The gallery in the east.** The game map draws a strip at x 1114 to 1148, on this map too. In 3D it is a wooden gallery about 20 yalm up, over the three gates. It belongs to map 93/4 and this map has no floor there, so I took leaving it out as right (F-04, Z-02). An editor who wants the outline of the game map would decide otherwise (F-06).
- **The south edge of the south-west deck.** The planks end at uneven rock there, and the game map draws a curve. W-01 goes by the ground, so I asked for a built line, but only as a low finding.
- **The banks between the gates.** The game map leaves them out. They are 5 to 6 yalm high and mostly too steep to walk up, so their ledges follow W-05. The cartographer says that a few short spots are gentler; I did not measure these.
- **The dark patches at two tunnel junctions.** They may be damp ground. Neither the game map nor the brief has water there, so nothing is drawn.
""")
