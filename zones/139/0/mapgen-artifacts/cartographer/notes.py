import json
A=['decorator','reviewer']
h=[
{"id":"pond-edge","for":A,"text":"The closed line round the hollow in the south of the arena is the pond's edge (W-12, hollow with deep water in the brief). It has no mark and the floor is left out of it: the decorator fills it with rm-f-pond and needs no second edge.","applies_to":{"box":[920,1400,1250,1600]}},
{"id":"south-unseen-wall","for":["decorator","reviewer","editor"],"text":"The inner south line stands where the floor data is cut in steps of its grid from wall to wall, also on nearly flat ground (1066,1625), and where stops.geojson has a piece of unseen wall and barriers.geojson a face of 3.8 yalms. I read this as one unseen wall along the whole south side. stops.geojson confirms only 1.5 yalms of it, and reachable.geojson has the rim behind it as reached. If people can get onto the rim in the game, the floor should go on to the outer line.","applies_to":{"box":[900,1520,1260,1630]}},
{"id":"south-rim-bare","for":A,"text":"The strip between the two south lines is the low rock rim, bare paper on purpose (F-05). The outer line is the top of the cliff that falls about 10 yalms or more to the far land. Nothing is drawn beyond it.","applies_to":{"box":[888,1541,1252,1656]}},
{"id":"west-shelf","for":A,"text":"The shelf at 44 to 46 yalms on the west side is floor: its east edge is a ledge of up to 3 yalms, and the opening at its south-east corner is a smooth slope of about 37 degrees (41.7 to 44.4 yalms) that the data counts as reached. People can walk back up there, so the ledge needs no one-way arrow.","applies_to":{"box":[870,1290,940,1390]}},
{"id":"bank-ledges","for":A,"text":"The two ledges in the middle of the arena are steep banks of 1.5 to 2.5 yalms, low side towards the middle and, for the east one, the south. Their free ends are meant: the banks run out into slopes people walk. No one-way arrow is needed, as there is a way round to both.","applies_to":{"box":[945,1230,1290,1410]}},
{"id":"exit-short","for":A,"text":"The cave goes on west and north past the exit line at x 971, to about (815,396). Players change zone at the line, so only a short piece is drawn as context (E-02). Its sides are solid, as it is a cave (data-covered=no).","applies_to":{"box":[750,390,975,615]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Horlais Peak, map 139/0, round r0

There were no remarks and no findings. There is no game map to compare with, so all shapes come from the floor data, the height map and the 3D view.

## Drawn
- The cave from Yughott Grotto, the arena, its rim, the pond's edge and four ledges: two banks in the arena and two at the west shelf.
- Edges are natural lines on the edge of the walkable floor. Spikes and small nooks are left out.

## Left out on purpose
- The cave past the exit line, but for a short piece.
- The two straight traced lines at y 1404 (cut end of the far land) and the traced line at (772,484), which lies past the exit.
- The rock lip over the cave mouth, and the small floor patches up on the rock at (862,1395), (866,1422), (1022,1000) and (1131,700).
- Steep spots in the cave and rocks round the pond of about 1 yalm: small, and people walk round them.

## Unsure
- **The south rim.** I closed the arena at what looks like an unseen wall along the whole south side. The data confirms only a short piece of it and counts the rim behind as reached. Someone should try it in the game.
- **The west shelf.** The data and the slope say people can walk up at its south-east corner. This is not tried in the game either.
''')
