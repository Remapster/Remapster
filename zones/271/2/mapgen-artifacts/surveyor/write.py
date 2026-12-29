import json
t=json.load(open('out/trim.json'))
t['trims'][0]['ops'][0]['why']="cave ceilings, roots and the overhanging upper part of the rock walls; the caves' floor lies at about -31 to -28 everywhere, so one height serves the whole map"
t['trims'][0]['ops'][1]['why']="narrow terraces on the rock walls and the tops of roots, along the edge of the caves and over about -26, where the caves' floor is at about -30; the game map draws none of them"
json.dump(t,open('out/trim.json','w'),indent=1)
h=[
{"id":"rock-is-natural","for":["cartographer","reviewer"],"text":"The traced wall lines all carry the class for built walls, but every wall here is cave rock: seen in 3D there is no laid stone. Draw them as natural walls.","applies_to":{"box":[210,175,332,306]}},
{"id":"wall-line-gaps","for":["cartographer"],"text":"The traced lines have gaps that are no openings, mostly in the tunnels and in the east loop. The floor in the texture and height pictures is whole there: close the walls along it. The only openings to other maps are the five passages in brief.md.","applies_to":{"box":[210,175,332,306]}},
{"id":"line-across-south-passage","for":["cartographer","reviewer"],"text":"A traced line runs across the passage to 271/6 at the south-west (px 956,1216), where the data ends. It is no wall: leave the passage open.","applies_to":{"box":[235,300,243,306]}},
{"id":"east-pocket","for":["cartographer","reviewer"],"text":"The game map draws the walls of the small end cave and of the tunnel east of it so close that they touch at about (311, 264). In the data they are apart, with rock between: the end cave is reached only by the loop to the north.","applies_to":{"box":[296,255,318,272]}},
{"id":"terraces-not-floor","for":["cartographer","reviewer"],"text":"The data counts narrow terraces on the rock walls and tops of roots, above -26, as walkable, and brief.md lists them as pieces of L1 and L2. The trim cuts them off and does not count them as floor. They are no bridges: draw nothing for them. Whether a player could climb one from the floor was not tested.","applies_to":{"box":[210,175,332,306]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Survey of 271/2, Cirdas Caverns [U], round r0

## The trim

One trim, `caves`. The caves and tunnels lie on one level, with the floor at about -31 to -28 yalm. No way crosses over another.

- `cut` at the fixed height -26: removes the ceilings, roots and the overhanging upper rock walls. A cut 3 yalms over the floor also passed (98.8% visible), but left overhangs in the tunnels and gave more broken wall lines.
- `notfloor` above -26: narrow terraces on the rock walls and the tops of roots. This takes 566.6 square map units out of the count, about 16% of what the data calls reached floor.

Cover: passed, 99.8% of the counted floor visible. No patch of 20 square map units or more is missing. This share holds only with the `notfloor` above.

The wall lines were previewed with the default settings: 20 lines, with some gaps and one line across the passage to 271/6. Both are in the handoff.

## Remarks and findings

None in this round.

## Unsure of

- The `notfloor` rests on the pictures, the heights and the game map. In the data, terraces of level 0 join the caves' floor. Whether a player can climb one was not tested.
- The game map has no measured shift against the data, so positions were compared by eye only.
''')
