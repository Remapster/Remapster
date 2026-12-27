import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map reads well: every tunnel, chamber and passage of the game map is there, open where people walk, and the lava hall and pits match the data. One blemish: the tunnel that climbs 20 yalm to the upper passage has the same tone as the low floor."
d['coverage']['I-8']="bend with its pit and the climbing tunnel are open; the climb has no change of tone"
d['new']=[{"role":"cartographer","cell":"I-8/d2","box":[1172,917,1216,1012],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The tunnel that climbs 20 yalm has the tone of the low floor",
"text":"From about (1185, 1010) to the passage at (1216, 928) the floor rises from 10 to 30 yalm, measured in the height map. In the finished map its colour is the same at both ends (234, 200, 131), so nothing shows that this passage lies a good 20 yalm above the others. H-01 has higher floor lighter, and H-02 has a long ramp go from shade to shade. No heights are set for this map, and mg tone shows the highest at 69.97, far above its real top of 31.7. Right: set the highest to about 31 with mg tone, keep the main floor at 9.97, and see that the ramp gets lighter in steps while the rest stays plain. Also in: I-7, J-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 63/2, Lebros Cavern

All 22 cells looked at. One finding, low: the tunnel climbing 20 yalm to (1216, 928) has no change of tone.

## Checks

- reach, doors, lint, labels, leaders and decor-check: nothing found. labels.json is empty; the game map prints no names and there are no exits to other zones.
- drops lists 49 spots beside walked floor, the tallest 2.8 yalm. I compared the listed positions with the map, and the lava hall closely with the texture and heights: those there are the sloping rock of the rims and columns, just off a drawn line. Two are at the passages (1120, 833) and (1216, 1184), which must stay open. I did not crop each of the others.

## Unsure

- Lava is filled with rm-f-canopy, an ochre borrowed from another use. It follows M-04, and the class rm-f-lava is red. The editors may want an ochre class for lava.
- The 13 lava pits and the four columns are not on the game map. The texture and heights show them, so I left them.
- Whether setting the highest point changes the ramp's tone enough: I did not try it.
""")
