import json
p='out/handoff.json'; h=json.load(open(p))
new=[
{"id":"neighbour-ways-west","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[709,1224,828,1402]},
 "text":"Remark neighbour-caves-south, part A: the way through two caves of map 54/5 that joins the openings at (826,1248) and (710,1376). Paler on purpose; people do walk there, the mark data-unreached only thins the lines. Its floor stops 5 px short of this map's floor at both openings, so reach calls it an island. The corridor to the south ends open at y 1400, with no line. The rock inside the cave at about (790,1312) and those in the south-west cave are left out as the remark says. No name and no arrow in it."},
{"id":"neighbour-ways-east","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[955,1282,1022,1406]},
 "text":"Remark neighbour-caves-south, part B: the two small caves of map 54/5 between the openings at (957,1312) and (992,1404), whole. Paler on purpose, floor 5 px short of this map's floor at both openings. The rock inside the southern cave is left out as the remark says. No name and no arrow in it."},
{"id":"south-west-cave-ledge","for":["decorator","reviewer"],"applies_to":{"box":[668,1348,690,1388]},
 "text":"Remark south-west-cave-ledge: ledge-175, high side east (14 to 15 yalm), low side west (8 to 11). People get down over it and not back up over it, but they walk back up south of the rock, in the same cave, from about y 1384. So E-09 asks for no red arrow here (way back up in the same hall), unless a remark of yours says otherwise. The ledge ends in the open at (674,1383) on purpose. The rock at (679,1376) has no outline of its own: the remark gives a line on its west side only."},
{"id":"north-hall-feet","for":["reviewer","editor"],"applies_to":{"box":[1040,528,1136,624]},
 "text":"Unseen walls keep people off the wide pale feet of the pillars in the corners of the north hall (stops.geojson; feet 1 to 3 yalm over a floor at about 9.7, with smooth slopes). They are drawn as plain floor, with no line, as in the drawing approved before. Question: shall the edge of the feet have a line?"},
{"id":"isle-neck","for":["reviewer","editor"],"applies_to":{"box":[812,772,828,793]},
 "text":"stops.geojson has an unseen wall, both ways, across the way from about (816,775) to (824,790). The height map is smooth there, 3D shows open ground and the game map draws the way open, so it stays open. Question: can people walk through here in the game?"},
]
ids={n['id'] for n in new}
json.dump([e for e in h if e['id'] not in ids]+new,open(p,'w'),indent=2)
r=open('out/report.md').read()
top='''# Report, map 54/10 (Arrapago Reef)

## Run of 2026-12-31, round r0 (regeneration ticket)
- south-west-cave-ledge: drawn as ledge-175 along the points of the remark. It fits the height map. The floor south of the rock is open.
- neighbour-caves-south: floor-51 to floor-54 are out. In their place are floor-61 and floor-62 in `context` and five paler lines, wall-170 to wall-174, along the points of the remark. Each line starts on the end of this map's wall. Seen from above in 3D, the shapes fit the caves of 54/5. The openings and the frames at _1ia are as they were.
- The floor of these parts is cut at x 814, x 715, x 965 and y 1397, so that it stays about 5 px away from this map's floor. A narrow strip of paper colour shows at each opening.
- Nothing else in the drawing was changed.

### Unsure
- North hall: unseen walls round the feet of the pillars have no line. Asked in the handoff, north-hall-feet.
- The way at (820,782): the data has an unseen wall across it, while the game map and the ground show it open. Left open and asked in the handoff, isle-neck.
- Where the corridor of the western part ends at y 1400, the floor stops at a straight edge. It is faint, but it does not fade as softly as a way past a passage.
- The brief calls the trims `reef` and `decks`, with no numbers; the pictures are `L0`, `L1` and `L2`, and there is no walls.svg. The heights were read from `L0`. The surveyor's inputs may need a look.
- Of stops.geojson, a script listed the lines more than 5 px from any drawn line; I looked at the largest of those. Not every drop in the `drops` list was looked at again.

# Reports of the run of 2026-12-27
'''
open('out/report.md','w').write(top+r.split('\n',1)[1])
