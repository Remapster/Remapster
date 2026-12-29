import json
h=[x for x in json.load(open('out/handoff.json')) if x['id'] not in('one-way-wider-than-tunnel','tube-halves-differ')]
for x in h:
    if x['id']=='altar-not-on-game-map': x['text']=x['text'].replace('has a flat rock tone and no edge','has a flat rock tone with soft outlines and no edge')
h+=[{"id":"one-way-small","for":["reviewer"],"applies_to":{"box":[848,828,882,898]},"text":"The one-way arrow on ledge-1 now has 65 % of its size, as L-06 allows where the head is wider than the way. It points north, down the rock step. That the step cannot be climbed is read from the data, not tried in the game."},
{"id":"tube-both-filled","for":["reviewer","cartographer"],"applies_to":{"box":[876,1044,990,1068]},"text":"Both closed halves of the tube are filled with paper, west of wall-7 and east of wall-6, as the remark tube-west-like-east asks. Neither has a one-way arrow. The gap between them stays open floor."},
{"id":"tube-fill-meets-ink","for":["reviewer"],"applies_to":{"box":[876,1044,990,1068]},"text":"decor-check names both tube fills as lying on walls. That is meant: compose paints decorations over the walls, so each fill follows the inner edge of the finished ink and goes about half a px under it in place of up to the middle of the wall. If the tube's walls change, both fills must be traced again."},
{"id":"tube-ends-blunt","for":["reviewer"],"applies_to":{"box":[917,1048,940,1064]},"text":"On F002, which is for compose: a trial without dark-ground made the end of wall-5 taper, so a fill without an edge line counts there as a line the wall meets. dark-ground was kept as far from wall-t9c383 as before, so that end still tapers."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F003","reply":"fixed","text":"The paper now follows the inner edge of the wall ink on all four sides and goes about half a px under it, so no floor shows between. It does not go to the middle of the walls, because decorations are painted over them and would thin the ink. The new fill of the west half is made the same way.","changed":["tube-east-inside","tube-west-inside"]},
{"id":"F004","reply":"fixed","text":"All three patches are traced again from the texture map with curved outlines, in the same places and about the same sizes, flat and without an edge line.","changed":["dark-ground","dark-ground-west","dark-ground-east"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 152/0, r0

## Remark

- **tube-west-like-east**: done. The west half of the tube is filled with paper up to the new line at x 912, like the east half. There is no one-way arrow at either half. The old handoff tube-halves-differ is gone.

## Findings

- **F003**: fixed. The paper in the tube reaches under the wall ink on all sides.
- **F004**: fixed. The three patches of dark ground have soft outlines, traced from the texture map.

## Also changed

- The one-way arrow in the north tunnel has 65 % of its size, by the new part of L-06, as its head was wider than the tunnel.

The crystals, the broken pieces and the two exit labels are as they were.

## Unsure

- Whether the rock step in the north tunnel really cannot be climbed: it is read from the data, not tried in the game.
- decor-check still names both tube fills as lying on walls. They go only about half a px under the ink. If the tube's walls change, they must be traced again.
- F002 is for compose and still open: two of the four broken tube ends are blunt. In a trial without the dark ground, the end of wall-5 tapered.
''')
