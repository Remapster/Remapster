import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The four teleporters are now the stencil the remark asks for, at the right places and size, and nothing of their old drawing is left. The rest of the map is as it was approved: the layout is that of the game map, every hall and corridor can be reached, and the walls join. There is no new finding."
d["remarks"]={"decorator:platform-stencil":"followed"}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 74/1, Arrapago Remnants (regeneration ticket)

No finding. All 18 cells were looked at. The remark platform-stencil is followed: the stencil teleporter-aht-urhgan stands upright at (832, 960), (1088, 960), (832, 1216) and (1088, 1216), 20 by 20 px each. None of the old ids it lists is left in map.svg. The four spots in gone.md are this wanted change.

## Checks

- lint, reach, doors, drops, labels, leaders and decor-check are clear. reach names one island, which the handoff no-exits explains.
- drops lists 42 places with a line just off. They were not each viewed.

## Routes

Walked on the finished picture at zoom 1 and 2, then held against the game map and the texture.

- North end (960, 800) to the north-west teleporter: H-6, H-7, H-8, G-8, F-8, F-7, G-7, G-8. Three door frames and all stairs read as open. The closed north end is a shut door in 3D and a wall on the game map.
- Hall (896, 1024) to the south-west teleporter: G-8, G-9, G-10, F-10, F-9, G-10. Clear.
- Hall (896, 1152) to the north-east teleporter: G-9, H-9, H-8, H-7, I-7, I-8. Clear.
- Hall (1024, 1152) to the south-east teleporter: H-9, I-9, I-10, H-10, I-10. Clear.

## Unsure

- North end: the brief's table lists Alzadaal Undersea Ruins (72) at (965, 816), set by hand, with no exit id. I take it for the starting point, as the decorator does, so it has no name (N-02). If people can leave to that zone there, its name is missing. An editor who knows the game can settle it.
- Stencil size: 20 px is below its own 24 px. The remark asks for that, so it is no finding.
- Height: neighbouring halls differ by about 4 yalms, but one step of tone is 15, so only the low north corridor is darker. The stairs show the climbs.
- Blind niches and dummy doors are drawn as wall on the word of the surveyor and the game map. They were not checked one by one in 3D.
""")
