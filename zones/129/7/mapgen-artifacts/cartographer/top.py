import json
h=[
{"id":"plateau","for":["decorator","reviewer"],"text":"The rock plateau in the main chamber, 3 to 4.5 yalm over the floor, is drawn from the height map; the game map does not show it. It reaches the wall on both sides, so people cross between the north and south parts over its two ramps only. The ramps are slopes without steps: no stairs.","applies_to":{"box":[968,1024,1072,1084]}},
{"id":"ramp-sides","for":["decorator","reviewer"],"text":"The loose ledge ends at 975,1032, 987,1041, 1028,1071 and 1039,1071 are meant. They are the sides of the west and south ramps and end where the drop falls to about 1 yalm. Both ramp feet are open.","applies_to":{"box":[968,1024,1072,1084]}},
{"id":"rock-pillars","for":["decorator","reviewer"],"text":"Left out on purpose, as on the game map: three small rock pillars at 963,1021, 1178,987 and 1186,997, and two rock columns on the plateau at 1001,1057 and 1055,1039. They are solid rock, not holes.","applies_to":{"box":[955,980,1195,1062]}},
{"id":"east-shelves","for":["decorator","reviewer"],"text":"The rock shelves in the wall of the east chamber cannot be reached and have no line. The chamber's edge follows the texture, not walkable.geojson, which has square corners there.","applies_to":{"box":[1176,964,1214,1006]}},
{"id":"passages","for":["decorator","reviewer"],"text":"All five passages are open and run on about 34 px past the door, as the style guide asks; the game map draws them closed and rounded. The north way bends north-west and the south way south-east, as in the zone's 3D view (about 2 px of doubt). The west and south-east ways open into wider caves on the next maps; only a strip as wide as the door is drawn.","applies_to":{"box":[860,924,1196,1188]}},
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: 129/7 Ghoyu's Reverie, r0

There were no remarks and no findings.

## Drawn
- One cave floor on natural ground, with natural walls. The five traced wall lines were moved by up to about 3 px onto the edge of the texture.
- The south side of the way to the east chamber, and the chamber's south-west side, were missing in the traced lines. They follow the points the surveyor gave.
- The plateau in the main chamber, with its edge as ledges. The two ramps are open at the foot. Their sides have lines too, as the drop there is up to 3.7 yalm.
- All five passages are open, with about 34 px of floor past each door. The north way bends north-west there and the south way south-east; the others go straight on.

## Different from the game map, on purpose
- The game map does not show the plateau.
- The game map draws the ends of the passages closed.

## Left out
- Three rock pillars, two rock columns on the plateau, and the rock shelves in the east chamber.

## Unsure
- The bends past the north and south doors are read from the zone's 3D view, with about 2 px of doubt.
- The two rock columns on the plateau are about 6 px wide, close to the size from which a rock gets an outline.
- The plateau has the same floor tone as the ground below; its line and the shadow at its foot show the height. The tone heights are as mapgen works them out.
- `lint` still names two loose ends, at 975,1032 and 987,1041: the sides of the west ramp, meant.
- `drops` still names small spots at pillars, columns, plants and shelves; none is a ledge.
''')
