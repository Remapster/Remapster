import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="A clear, simple cave map: every way from the three exits through the five caves is open, and the walls, pillars and pool agree with the data and the game map. Only a blemish is left, at the spur tips where two walls meet."
d["coverage"]["I-7"]+="; two wall ends at d2 and c4 do not close, see the finding"
d["coverage"]["F-9"]+="; the spur tip at d3 has a cut end, see the finding"
d["coverage"]["E-10"]+="; the spur tip at c2 is notched, see the finding"
d["new"]=[{"role":"compose","cell":"I-7/c4","box":[1168,938,1178,950],"ids":["wall-5","wall-t1ed08"],"severity":"low","category":"design",
"title":"Spur tips where two walls meet end in cut, open ends",
"text":"wall-5 and wall-t1ed08 share the end point 1174,942 in drawing.svg, but in map.svg their uneven strokes end in two square cuts side by side, with a slit between them, so the rock spur looks like an open fork. The same happens at three more shared end points: wall-t167a8 and wall-8 at 1205,885 (ragged, blunt tip), wall-tb6669 and wall-t89de2 at 651,1259 (notched tip), wall-3 and wall-t331c8 at 810,1168 (the two ends only touch at a corner). Right would be one closed, rounded tip, as at the spurs drawn by a single path, such as the one at 979,1054 to 967,1034. The end points in the drawing are right and need no change. Also in: E-10, F-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 142/1, Yughott Grotto

All 21 cells were looked at. The ways are open, the three exits are reached, and walls and pillars agree with the data and the game map. One low finding, for compose: four spur tips where two walls meet have cut ends.

## Unsure

- **The two pools look different.** The west pool is a pond, because the game map has a faint darker patch there. The east pool near (1278, 911) has the same dark surface in the texture map, but the game map shows plain ground, so it is drawn as floor. That follows the style guide, and it is no finding. An editor may want both alike.
- **The floor has one tone.** The caves climb about 28 yalms from the west to the north east. The tone's smallest span is 120 yalms (`mg tone`), so the difference hardly shows. I took this as the rule for a map with little height.
- **The ridge line in the great cave** (ledge-t0e864) is not on the game map. The height map shows the ridge there, so I left it.

## What the tools flagged

- lint: the two free ends of ledge-t0e864 are right, because people walk round the ridge.
- drops: 14 spots beside walked floor, each at most 3 yalms long and 2.7 yalms high. I did not zoom in on each one. In the pictures of the cells they lie at the edge of rock or on small bumps, and no longer ledge is missing.
- reach, doors, labels, leaders and decor-check are clean.
""")
