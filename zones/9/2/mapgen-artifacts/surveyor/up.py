import json
p='out/handoff.json'; h=json.load(open(p)); d={x['id']:x for x in h}
for x in h:
    for a,b in (('The upper layer shows','The upper trim shows'),('the lower layer','the lower trim'),('The bottom layer','The bottom trim'),('the upper layer','the upper trim'),('lower and bottom layers','lower and bottom trims')):
        x['text']=x['text'].replace(a,b)
d['shaft-floor-seen-through']['text']+=" It is this map's own floor, not map 9/0's: 9/0 has a closed dome under it, open only at the lift."
d['shaft-floor-seen-through']['for']=['cartographer','reviewer']
d['rooms-over-rooms']['text']=d['rooms-over-rooms']['text'].replace("not a pillar.","not a pillar. A low stone kerb runs round it. The hole's place in the lower room is plain floor.")
d['rooms-over-rooms']['for']=['cartographer','decorator','reviewer']
d['corridor-ends-in-lower']['text']=d['corridor-ends-in-lower']['text'].replace('In the lower layer','In the lower trim')
h+=[{"id":"lift-opening","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[250,250,262,262]},
"text":"The white circle in the middle of the pictures (radius 3.4) is the opening of the lift @091 down to map 9/0. The pictures show no platform in it, because the lift moves and is not in this map's geometry. It is a lift, not a pit."},
{"id":"exit-beyond-zone-line","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[316,187,337,206]},
"text":"The zone line to Beaucedine Glacier lies across the entrance corridor at (320, 204). The floor past it, north to y 189 and then east to x 336, is only the way past the exit. The game map draws this way straight north, fading out at about y 198, and does not draw the bend to the east. The straight end at x 336 is where the data stops, not a wall."}]
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# 9/2 Pso'Xja: survey, r0 of the regeneration of 2026-12-27

`trim.json` is unchanged. It was checked against today's style guide; what the ticket names (walls, floors, exits, holes and pits, labels) is drawn by the later roles. `handoff.json` is brought up to date for them.

## Trims

- `upper`: the whole place from above. The entrance corridor, the west and east rooms (0), the north and south rooms (-16), all corridors, and the shaft with its two curved stairs.
- `lower`: the storey at -16. It is needed for the two rooms under side rooms, at (232, 248) and (280, 264), and for the balconies and stairs of the shaft that lie under other floor.
- `bottom`: the shaft floor at -32.

Each trim has a cut 3 yalms over its floor. `lower` and `bottom` have a second cut at a fixed height, against scraps of the storey above.

## Checked

- The cover passes: upper 99.3%, lower 99.7%, bottom 99.5%, all floor 98.9%.
- "Floor no picture shows" lists 6 patches, all in the round shaft. Five are marked as not floor: four pieces of invisible slabs, and ledges of the dome. The sixth, 261 square map units around (256, 251), is mostly the invisible slab at -16.0 beside the platform, with thin strips of other heights.
- All three trims were looked at from above, and their wall lines previewed. No roof is left standing and no floor is cut open.
- The shaft floor at -32 belongs on this map. Map 9/0 has a closed dome under it, open only at the lift. This was unsure in the last run.

## New in the handoff

- `lift-opening`: the white circle in the shaft is the lift, not a pit.
- `exit-beyond-zone-line`: what lies past the zone line to Beaucedine Glacier, and how far the game map draws it.
- `rooms-over-rooms`: the two floor holes have a low kerb.

## Remarks and findings

None for the surveyor.

## Unsure

- The invisible slabs at -0.8, -16.0 and -16.8. Nothing is drawn there, so they are taken as no floor. The data cannot say whether the game ever closes the shaft there.
- The slab at -16.0 stays in the count and in the walkable data, because the real balconies have the same height. The handoff warns of it.
- The sloping corridors have almost no side wall lines. The last run tried the tracing settings without success; they were not tried again.
- Whether players can reach the shaft floor at -32 other than by falling. The data counts it as reached.
""")
