import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('shut-gates-drawn','tone-heights')]
h+=[{"id":"shut-gates-drawn","for":["decorator","reviewer"],"text":"Remark shut-gates: the gate between the two north halls (1024, 788 to 812) and the one between the two south halls (1024, 1364 to 1388) never open and are drawn as wall lines, wall-73 and wall-74, though the walkable floor runs on under them. The gate between the two square halls at (1024,1184) is open. The floor on both sides of each shut gate is reached by other ways and keeps its full strength.","applies_to":{"box":[1000,770,1048,1400]}},
{"id":"tone-heights","for":["reviewer","editor"],"text":"No heights are set for the tone, see F001. mg tone widens every span to at least 120 yalm with 30 on each side of the main floor. Within that limit the halls between -5 and 6 yalm all get one shade: five settings were tried and the picked spots had the same colours each time. Only a smaller least span in mapgen would make the levels differ.","applies_to":{"box":[640,400,1408,1645]}}]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F001","reply":"refused","text":"The halls do look level, but the drawing cannot change it. I tried -5 / 0 / 6: mg tone calls the points too close and uses -54.55 / 0 / 65.45, as its span is at least 120 yalm with 30 on each side of the main floor. I then tried spans at that limit (-90/0/30, -30/0/90, -35/-5/85, -85/6/36) and -60/3/63. Floor at -5, -4, 0 and 6 yalm had the same colour in every one (241,218,164). The setting itself works: with the main floor at 40 the whole map gets darker, but still evenly. So I cleared the heights again. Showing these levels needs a smaller least span in mapgen, which is for compose and the editors to decide; H-01 says that a map with little height hardly changes colour.","changed":[]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, cartographer, map 37/125, round r0 (regeneration ticket)

Two wall lines were added. Everything else in the drawing is as the last run left it.

## Remarks and findings

- **shut-gates**: done. wall-73 closes the gate between the two north halls, (1024, 788) to (1024, 812); wall-74 the one between the two south halls, (1024, 1364) to (1024, 1388). Both are built walls, like the jambs they join. The 3D view shows a closed door leaf in both. The gate between the square halls, the door at (928, 1472) and all other openings are as before.
- **F001** (levels have one tone): not solved, reply "refused". The suggested heights -5 / 0 / 6 are widened by mg tone to its least span of 120 yalm. None of the other settings tried set the halls apart either, so no heights are set. It needs a smaller least span in mapgen, if the editors want one.

## Done on purpose, from the last run

- The west half follows the traced corners; the east half is its mirror image. The two square halls and the two portals are shifted copies instead, as in the height map.
- Left out: the shallow niches of the doors that never open, bulges of about 3 px in the walls, pillars, and the traced pieces of the slanted plates and struts at the portals.
- Drawn as ledges: the sides of the ramps, the balconies, the terraces of the square halls and the sunk floor of the north hall.
- Each portal has a walkway and disc as floor, with a pit round it.

## Unsure

- Whether the editors want the levels of this map to differ in tone (F001).
- From the last run, not looked at again: doorways are 24 px wide by the collision data, while the arches one sees are about 16 px; the sunk floor in the north hall is only 1 yalm lower and may not need lines; whether people can stand on all six slanted plates round the portal shafts; the shafts are pits because the pictures show a dark backdrop, though the data has an unseen plate across each.
- The marker map_to_a lies far south of all floor (F003, not the cartographer's).

## Checks

`svgq.py finish`: drops OK; reach OK, with the one island the handoff says is meant, as the map has no exit. Still listed, as in the last run: ledges that end at ramps (loose ends), the door jambs (stubs), four ends at the doors at y 1472 that do meet a wall, and door _j1e without a wall.
''')
