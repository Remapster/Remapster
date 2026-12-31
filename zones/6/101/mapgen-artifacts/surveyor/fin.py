import json
h=[
{"id":"ice-is-floor","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[182,166,330,307]},"text":"The green ground in the middle is a sheet of clear ice at about -0.7 yalm, and people walk on it. The white shapes in it are snow-covered patches of the same ice at the same height, no islands. The texture and height maps show the bed under the clear ice instead, down to about -10 yalm in places, because mg does not count a see-through surface as the top. Take the floor and its height from walkable.geojson here. The cover lists three patches of this ice as shown by no picture for the same reason."},
{"id":"ice-stray-lines","for":["cartographer","reviewer"],"applies_to":{"box":[203,195,313,282]},"text":"The wall lines round the white ice patches, and the one at -10 yalm near (251, 268), follow the bed under the ice. Nothing stands there: they are no walls."},
{"id":"rim-without-lines","for":["cartographer","reviewer"],"text":"The preview has wall lines on only a small part of the cave's rim. The settings for natural lines that were tried changed nothing, and all lines came as built ones although this is rock. Draw the rim and the closed outlines of the pillars from the edge of walkable.geojson and the height map, as natural walls."},
{"id":"lake-bank","for":["cartographer","reviewer"],"text":"The ground round the ice is a shelf about 1.5 to 2.5 yalm higher. brief.md calls four parts of the map out of reach (J-9, J-6, F-8, G-6) and lists rock faces at F-5, F-6, I-8 and J-9. In 3D the shelf at G-6 and I-8 has a low rounded bank to the ice. Whether people can climb it is not settled; they can drop from it. All of it shows in the trim."},
{"id":"pit","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[326,363,350,385]},"text":"A pit with steep sides in the south-east cave: its floor is at about -8.6 yalm, the ground beside it at -1 to 3. The thin blank crescents along its edge are where the cut took the upper part of its sides, not floor that is missing. The data has no exit in it, and what it is for is not known."},
{"id":"pillar-way","for":["cartographer"],"applies_to":{"box":[266,342,294,363]},"text":"A narrow way at 2 to 3.5 yalm runs round the small pillar through two low openings in the rock. It is floor; the pillar is a closed outline. The larger pillar south of it stands free too."},
{"id":"stalagmites","for":["cartographer","reviewer"],"applies_to":{"box":[291,170,308,189]},"text":"A group of ice spikes (boss_part01), cut off at the top. The level 1 piece P30 of 3 square yalm lies on their flank: it is no bridge and no upper floor. A few more spikes stand on the shelf round the ice."},
{"id":"removed","for":["reviewer"],"text":"The trim removes the cave roof with its icicles and the pillars and rock from 2 yalm over the floor. There is no game map of this map to compare with."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Survey of Bearclaw Pinnacle, map 6/101, round r0

One trim, `arena`, with one operation: a cut at CUT yalm over the floor, which removes the cave roof, the icicles and the upper rock. The floor has no second storey, so one trim shows it all. At 3 yalm the cover passed too, but rock still hid parts of the narrow way round the pillar at I-11; at 2 yalm those patches are gone from the list.

COVER

There were no remarks and no findings. There is no game map to compare with.

## What the pictures get wrong

- The clear ice in the middle is floor at about -0.7 yalm, but the height map shows the bed under it, down to about -10 yalm. Three trims were tried on copies: a `keep` on the ice changed nothing, and dropping what lies below left that floor empty and failed the cover. So the bed stays, and the handoff says where the floor is.
- The preview has wall lines on a small part of the cave's rim only, and some stray ones round the white ice patches. `waist_yalm`, `cliff_drop_yalm`, `reach_yalm`, `gap_yalm` and `jump_yalm` changed nothing; `shortest_line_yalm` 5 added one line. No tracing setting is saved.

## Unsure

- Why the natural lines are missing. It may be a fault in mg; running the city-wall-tracer alone gives the same 30 lines at the default settings.
- Whether people can climb from the ice to the shelf where brief.md says out of reach.
- What the pit at J-11 to K-12 is for.
''')
