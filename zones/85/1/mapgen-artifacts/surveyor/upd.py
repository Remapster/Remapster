import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['ledge-south-of-pond']['for']=["cartographer","decorator","reviewer"]
d['ledge-south-of-pond']['text']+=" A fence closes the top of the drop from rock to rock, so it does not look like a way down either: by what I see no red arrow (E-09) is due. The data was not tested for whether one can get past the fence."
i=h.index(d['dark-hollows'])
h[i]={"id":"dark-hollows","for":["cartographer","decorator","reviewer"],"text":
"Four real pits, one at the end of each of four dead ends, with a black bottom about 12 yalms down. No floor in them. The data flags the bottom as water; what one sees is only black. The mouth of each, in map units: west x 148 to 155.8, y 248.1 to 252.5; south x 244.2 to 252, y 307.5 to 311.8; east x 392.2 to 396.5, y 276.2 to 284; north x 280.2 to 284.5, y 180.2 to 188. Each is a drop shape, wide at one end and narrow at the other, with the floor's edge on one side and the rock wall round the rest. The trim cuts that rock low, so a second black strip shows outside the thin rim of rock, on the side away from the floor (west pit: south of it; south pit: north of it; east and north pits: east of them). The strip is the pit's bottom under the rock and no part of the mouth: the wall goes round the mouth, not round the strip. The game map fills the west, south and east pits with gold; it does not draw the north one, nor the dead end it lies in."}
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Surveyor's report, La Vaule [S] (85/1), round r0

## Trims

One trim, `fort`, unchanged from the last run. The map lies in the open and has almost no floor over other floor, so one version shows it all.

| operation | why |
|---|---|
| drop the trees, bushes and grass, by name | they hid about a tenth of the floor |
| cut 3 yalms over the floor | eaves and shed roofs, overhanging river banks |
| keep walls and main roof of Bellenorgue Abbey | the game map draws it as a gold building; its porch, lean-to and towers stay cut, they hide floor |

Cover, run again: 99.8% of the floor shows. It passes. "Floor no picture shows" names two patches, at 774,897 px and 1340,1219 px. The last run found both to be plank roofs of sheds; I did not look at them in 3D again.

The wall lines were previewed with the default settings: 109 lines. No setting is saved.

## The ticket

I read today's style guide pages in this folder against the trim. Nothing in them asks for other geometry to be removed or kept. What changed is the handoff:

- `dark-hollows`: the four pits now have the extent of their mouths, for the rules on holes and pits. It also warns of a black strip outside each rim, which the cut lays bare and which is no part of the hole.
- `ledge-south-of-pond`: a fence closes the top of the drop, so it does not look like a one-way drop.

## Remarks and findings

None for this role. F002 (Devil's Finger) and F006 (a line in the river's bend) are open for others.

## Unsure

- South of the pond, near (312, 264) in map units, a cliff of about 7 yalms has no wall line. The cartographer must draw it. That the fence stops people is my reading of the 3D view, not tested in the data.
- The rock pillar at the pond, (313, 261), is probably the Devil's Finger of the game map. No data names it.
- The north pit, at about (282, 184), and its dead end are not on the game map.
- The abbey's roof has small holes where the towers and the porch were.
- The west of the game map (Maison de Beaulaurand) is not in this map's data; it belongs to map 85/0.
- The wall lines along the river are doubled and stepped in places, from the banks.
""")
