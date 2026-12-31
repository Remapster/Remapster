import json
P=[545,434,1470,1615]; B=[0,0,2048,2048]
h=[
{"id":"pond-is-water","for":["decorator","reviewer","editor"],"text":"The drawing has no floor on purpose. The pond and stream are deep water in the data (terrain 9), so by W-12 they are water. wall-1, wall-2 and wall-3 together are the shore: fill the pond and the stream between them with water, down to the south edge of the map. The large rock (wall-2) stays paper. For the editor: the portal and the three geas_fete_pop markers stand on the bed, so people probably arrive in the pond and wade there. That is not proven. If you want the bed to show as floor, its outline is the same shore.","applies_to":{"box":P}},
{"id":"markers-on-water","for":["decorator","reviewer"],"text":"eschan_portal_9 (1144, 1040) and geas_fete_pop (1116, 924), (1036, 928), (1040, 992) lie on the water. That is their real place, not a mistake.","applies_to":{"box":[1010,900,1170,1065]}},
{"id":"shore-is-a-wall","for":["decorator","reviewer"],"text":"The shore is a full wall line, not the light line of S-04: it rises about 0.9 yalm, more than the 0.5 people can climb, and the bank behind it stands at about 45 degrees and soon steeper. The line runs at the top of that rise, so it lies about 5 px outside the traced lines, which follow its foot; their pieces are joined into one line.","applies_to":{"box":P}},
{"id":"bank-sliver","for":["reviewer"],"text":"The two pieces of walkable floor in the data are not drawn: a strip of about 7 square yalms on the steep east bank, and the top of a small rock at (1389, 1588), about 1 square yalm. The first is cut off from the pond by the rise of the shore, and drawn alone it would look like a mistake.","applies_to":{"box":[1375,1120,1495,1605]}},
{"id":"small-rocks","for":["decorator"],"text":"Two small rocks stand in the water at the mouth of the stream and have no outline: one of about 28 px round (1390, 1588), one of about 40 px against the east bank round (1432, 1584). Draw them as rocks, with the large one, if you want the narrows to show. Irises and water plants stand in the water at the north-west shore, about (560, 460) to (850, 720).","applies_to":{"box":[1375,1550,1450,1612]}},
{"id":"stream-open-south","for":["decorator","reviewer"],"text":"The stream runs on past the south edge of the map, so wall-1 and wall-3 end open there; lint names both ends. The data has no exit or passage here, so it gets no arrow and no label. Whether people can get past the rocks into the stream is not known: beside the large rock about 1.4 yalms stay free, between the smaller rocks less.","applies_to":{"box":[880,1600,1450,2048]}},
{"id":"land-outside","for":["decorator","reviewer"],"text":"The land round the pond is steep bank and bamboo slope that nobody is known to reach. It stays paper, and the straight ends of the terrain are not drawn.","applies_to":{"box":B}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 291/104 Reisenjima, r0

No remarks and no findings to answer.

## Drawn
- The shore of the pond and the stream, as a natural wall (`wall-1`, `wall-3`), taken from the height and texture maps. The traced lines had gaps and follow the foot of the rise; mine runs at its top, about 5 px further out.
- The large rock at the mouth of the stream (`wall-2`), a closed outline with paper inside.

## Left out on purpose
- Floor. The data has deep water here, and W-12 lets the data decide, so the pond is left for the decorator to fill.
- The two pieces of walkable floor in the data, 8.4 square yalms: a strip of steep bank and the top of a small rock.
- The two small rocks, the slopes round the pond and the straight ends of the terrain.

## Unsure
- Water or floor: the portal and the three markers stand on the bed of the pond, so people probably wade there. An editor who has been there can tell.
- Whether people can get past the rocks into the stream. It is drawn open to the south edge, with no exit, as the data lists none.

## Checks
`svgq.py finish`: reach, doors and drops are OK. lint names two loose ends, both where the stream leaves the map at the south edge. There is no game map to compare with.
''')
