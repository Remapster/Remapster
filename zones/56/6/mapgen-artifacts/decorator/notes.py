import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('pools-all-drawn','no-drop-arrows','loft-stairs-drawn')]
h+=[{"id":"pools-all-drawn","for":["reviewer"],"text":"All pools of the cavern are drawn, also where the game map tints one only faintly: it outlines every one, and water.webp has water in each. The four enclosed ones are rm-f-pond, the ravine in the east is rm-f-water as on 56/7 (F003). The drawing's walls are their shore, so they have no edge of their own.","applies_to":{"box":[874,874,1184,1060]}},
{"id":"loft-stairs-drawn","for":["reviewer"],"text":"Ten loft stairs are drawn; the game map leaves them out. The chambers are floor with walls, not rooms, so F-08 lets stairs show. The two lofts nobody can reach have none.","applies_to":{"box":[708,840,1084,1336]}},
{"id":"drop-arrows","for":["reviewer"],"text":"One arrow for each of the four banks that F004 names, though each bank has a ledge on two sides. The stencil is 96 px long, so each stands on the side where it keeps clear of water and of other lines. The spiral chambers and the lofts have none: F004 does not name them.","applies_to":{"box":[845,835,1080,1080]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"water-1 to water-4 are rm-f-pond now. water-5, the ravine, stays rm-f-water.","changed":["water-1","water-2","water-3","water-4"]},
{"id":"F004","reply":"fixed","text":"Each of the four banks has one rm-one-way across its ledge, tail on the bank, head on the lower floor: north-east bank going north at 933,899, north-west bank north at 861,970, south-east bank west at 1034,989, south-west bank east at 1014,1059. They keep clear of the water and cross no line but the ledge.","changed":["drop-north-east","drop-north-west","drop-south-east","drop-south-west"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Periqia, map 56/6, decorator, round r1

## Findings of this round

- F003, fixed: the four enclosed pools (`water-1` to `water-4`) have the greener colour of ponds, as on the other maps of the zone. The ravine in the east (`water-5`) keeps the colour of rivers, as on 56/7.
- F004, fixed: each of the four banks at the rope bridges has a red one-way arrow across its ledge (`drop-north-east`, `drop-north-west`, `drop-south-east`, `drop-south-west`).
- The changes in the floorplan (the rock in the round cave, the paler lofts, the covered north passage) touch nothing of the decor.

## From round r0

- Water: five shapes that end at the cartographer's shore, go round the rocks and run on under the two rope bridges. The east one fades past the map's edge.
- Stairs: the ten flights up to the lofts of the store chambers. Two lofts have no stair in the texture and get none.
- Labels: none. The game map prints no name but the title, and the map has no exits.

## Unsure

- Each bank has a ledge on two sides and has one arrow, on the side with the most room.
- The three spiral chambers have a drop too, from the high way to the low one. No finding asks for an arrow there, and it would hardly fit, so there is none.
''')
