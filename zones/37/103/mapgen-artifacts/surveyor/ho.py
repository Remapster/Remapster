import json
S=["cartographer","reviewer"]; A=S+["decorator"]
h=[
{"id":"unseen-bridge-and-disc","for":A,"text":"In both lift rooms the data has flat floor with nothing drawn on it: a bridge between the two rails, rising from the corridor at about -73 to -71.6, and a disc inside the ring at -71.6. The texture shows the dark bottom of the shaft there. It is floor: take its edges from the rails, the ring and walkable.geojson. The two passages stand on or beside the disc, so it is probably the lift or teleporter.","applies_to":{"box":[199,280,313,328]}},
{"id":"shaft-floor","for":S,"text":"Low in each shaft the data has one flat square floor, at -78 in the west and -94 in the east. Nothing is drawn at that height: the drawn bottom lies about 8 yalm lower, at -86 and -102. It looks like a plate that catches what falls, but the data does not say so. The trim shafts shows it inside the shaft; the brief's walker calls it out of reach. I suggest no floor of its own on the map; the reviewer decides.","applies_to":{"box":[201,293,311,323]}},
{"id":"not-floor-behind-walls","for":["reviewer"],"text":"12 notfloor boxes in the trim shafts take 684 square map units of that plate out of the count. About 500 of them lie behind the walls of the room, where nothing is drawn and no trim can show them. The rest, roughly 190, is a strip of open shaft that the straight boxes take along; it still shows in the picture. Without these boxes the cover fails: shafts 70%, all floor 94%.","applies_to":{"box":[200,293,312,323.5]}},
{"id":"shafts-stray-hall","for":["cartographer"],"text":"The trim shafts also shows part of the west hall, as it lies lower than the cut. It means nothing: take the halls from the trim halls.","applies_to":{"box":[176,181,256,255]}},
{"id":"raised-way","for":S,"text":"In each hall a raised way runs south along the middle and climbs from -80 to the gate at -74, with the hall floor at -80 on both sides. Its sides are drops, up to about 6 yalm at the south end.","applies_to":{"box":[208,230,304,254]}},
{"id":"gates","for":A,"text":"Open archways join the two halls (x 256, y 221) and the east hall to its corridor (x 296, y 261). The same archway in the west (x 216, y 261) has a closed gate in it, door _112, so it is an opening. The wall preview runs lines across these three: open them. The gates at the north, side and outer ends of the halls have no exit or door in the brief; they look closed for good, so the wall goes on there.","applies_to":{"box":[176,181,336,265]}},
{"id":"wall-feet","for":["cartographer"],"text":"The lift rooms have sloping wall feet round the shaft, between about -73 and -76. The data counts them as floor and halls shows them, but the wall preview has no line round them or along the shaft. Take both edges from the texture.","applies_to":{"box":[193,289,319,330]}},
{"id":"removed","for":["reviewer"],"text":"There is no game map to compare with. Removed: vaults, the lift rooms of the storeys above, and the upper part of the wall feet. Three floor pieces of 2.7 square yalm at -66.5 in the east, and the like in the west, are the tops of the dark leaf-shaped panels round the ring: ornament, so no trim targets them.","applies_to":{"box":[199,290,313,327]}}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of Temenos, map 37/103, round r0

No feedback, no findings, and no game map to compare with.

## Trims

- **halls**: the two halls, their corridors and the lift rooms with bridge, ring and disc. One cut at 2 yalm over the floor takes away the vaults and the storeys above. At 3 yalm the feet of the walls still hid the edge of the floor.
- **shafts**: the flat floor low in each lift shaft (-78 west, -94 east). It lies under the ring, so it needs its own trim.

| | floor visible |
|---|---|
| halls | 99.3% |
| shafts | 98.3% |
| all floor | 98.2% |

The cover passes. It does so only with 12 `notfloor` boxes in `shafts`: the floor there is a square that runs on behind the walls, where nothing is drawn. They take 684 square map units out of the count: about 500 behind the walls, and roughly 190 of open shaft along the edge, which the picture still shows. Without them `shafts` has 70% and all floor 94%.

"Floor no picture shows" still lists the shafts, the disc and the bridge. Nothing hides them: they have no surface of their own, and the picture shows the shaft bottom below.

The wall preview is clean along the halls. It has almost no lines in the lift rooms, and runs lines across the three archways; both are in the handoff. The defaults for wall lines stay.

## Unsure

1. Whether the floor in the shafts is floor at all. It looks like a plate that catches what falls. If the reviewer agrees, the trim `shafts` can go and the whole plate can be marked as not floor. The style guide does not name such a thing, so I did not decide it.
2. Whether the disc in the ring is a lift or a teleporter. The data only has the floor, two markers and the passages.
3. Whether the gates at the outer ends of the halls ever open. The data has no door or exit there.
""")
json.dump([],open("out/replies.json","w"))
