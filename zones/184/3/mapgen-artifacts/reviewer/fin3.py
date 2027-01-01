import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Middle Delkfutt's Tower now stands beside both warp platforms, small and pale, type door, without an arrow, and the round room at J-8 has no name, as the ticket asks. The rest of the map is clean and every way is open. One low finding: the four channels have the colour of a river, where the style guide now asks for that of a pond."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[{"role":"decorator","cell":"H-6","box":[995,739,1065,808],"ids":["water.north","water.west","water.southwest","water.southeast"],"severity":"low","category":"design",
"title":"The four channels have the river colour, not the pond colour",
"text":"water.north, water.west, water.southwest and water.southeast are filled with rm-f-water. The brief lists all four under \"Hollows with water\" (deep, 1.9 yalms under the floor), and W-12 (2026-12-31) asks that each hollow of that table is a pond, filled with rm-f-pond. Right: the same four shapes with the class rm-f-pond; outline and place stay as they are. The game map's own fill is a grey-green close to the present colour, so this is a matter of the rule, not of a wrong shape. Also in: F-8, G-9, I-9."}]
d['changes']=[{"id":"F001","status":"fixed","why":"Seen at zoom 5 in I-9, J-9 and I-10: the upper floor north of the ring and of the curved edge is even in tone, the shadow there is gone. The finding allowed for none at all."},
{"id":"F002","status":"fixed","why":"The free end of the ring at (1209, 1234) now narrows to a point (W-10)."}]
for c in ("H-6","F-8","G-9","I-9"): d['coverage'][c]+="; its fill has the river colour instead of the pond colour (raised under H-6)"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 184/3, Lower Delkfutt's Tower, for the regeneration ticket

All 25 cells were looked at. The ticket is followed: Middle Delkfutt's Tower stands over the chamber at G-6 and under the one at F-10, type door, without arrow or leader, clear of every wall. The round room at J-8 has no name. Third Floor is still there.

F001 and F002, open for compose since the last run, are fixed. One new finding, low, for the decorator: the four channels are filled with the river colour, and W-12 now asks for the pond colour.

## Routes

- Warp platform G-6 to the hall, by F-7, G-7, H-7: open. The name above the chamber says where the platform leads.
- Hall to the south chamber, by H-9, H-10: open. The dark hole in the middle reads as a drop.
- Hall to the round room J-8, by I-6, J-6, J-7: open. The room has no sign of the arrival from 157/4, as N-02 wants it.
- J-8 to the spiral stair, by J-9, J-10, I-10: open. The stair runs down to the curved ledge that covers the rest of it.
- South-west chamber, F-10: no way on foot, which the handoff south-west-island says is meant. The name under it explains the platform as the way in and out.
- The four channels, H-6, F-8, G-9, I-9: closed, and read as water.

## Checks that flagged something

- lint, five free ends: four are the rails of the two warp ramps, which end at an opening; the fifth is the end of the ring, which tapers.
- drops, two of 2.1 yalms: the mouths of the two warp platforms, where the ramp leads down.
- labels, the name at F-10 is 40 px from its platform: that is within N-10, and no other thing is near it.

## Unsure

- The game map fills the channels with a grey-green close to the present colour. If an editor prefers that, the new finding can be dropped. 184/1, 184/2 and 184/15 are not in this folder; if they have the same channels, they should get the same colour.
- 157/4 is not in this folder either, so the lettering of its name was not compared.
- The game map has a small circle at the foot of each warp ramp. The map shows the two rails of the ramp instead. Nothing was raised; an editor may want the circle.
""")
