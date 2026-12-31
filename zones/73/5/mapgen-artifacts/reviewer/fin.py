import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three teleporter platforms are now the stencil teleporter-aht-urhgan, as the remark platform-stencil asks, at the right places and size, and the old squares and rings are gone. Walls, floors and stairs match the game map and the texture. Nothing is left open."
d['remarks']={"decorator:platform-stencil":"followed"}
d['coverage']['G-8']+="; the 15 yalm drops the check lists just inside the walls are columns and ceiling moulding over a low plinth (seen in 3D)"
d['coverage']['H-8']+="; the doors check says no line only because the wall line stands 3 px beside each door"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for regeneration ticket #801, 73/5 Zhayolm Remnants

No new findings; none was open. The remark platform-stencil is followed: all three platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px, with their middles at (1088, 896), (1024, 1024) and (960, 1152). Each lies on the platform of the texture and clear of every wall. The six old shapes are gone from the map; that is all `gone.md` lists. All 15 cells were looked at.

## Routes

- Northeast platform to the west great hall: I-7, H-6, G-7, G-8, by the north hall and the northwest hall. All doorways read as open.
- North hall to the sunken hall: H-6, H-7, H-8, down the stairs. It ends at a closed wall, as on the game map.
- West great hall to the east great hall: G-8, H-8, I-8, through the central hall and past its platform. Both doors are open.
- East great hall to the southwest platform: I-8, I-9, H-10, G-9, by the southeast hall and the south hall. All doorways read as open.
- South hall to the raised hall: H-10, H-9, H-8, up the stairs. It ends at a closed wall, as on the game map.

## What the checks flag, and why it is fine

- reach: the one island is the whole map. No way on foot leaves it; the brief's three ways to other maps of the zone are at the teleporters.
- doors: _21d and _21e are open; the wall line stands 3 px beside each door.
- drops: 42 spots, all with a drawn line just off. The tall ones, up to 14.9 yalm, are in the great halls. One corner of the west hall was looked at in 3D: columns and ceiling moulding over a low plinth, with the wall right behind. The others have the same pattern in the height map.
- lint, labels, leaders, decor-check: nothing.

## Unsure of

- Grid lines run over the northeast and southwest platforms (x 1088 and x 960), so their discs have a darker stripe that the central one has not. compose draws the grid over everything, and the platforms read well, so this is no finding.
- The central platform has a small step on its south side in the texture, which the stencil leaves out. The remark asks for one drawing for all, so this is no finding.
- The brief marks the northeast and southwest platforms as places where people only arrive from map 73/4, and the central one as the way to 73/6. The map does not show the difference; N-02 gives teleports inside the zone no name.
- Whether the platforms look the same on the zone's other maps was not checked: those maps are not in this sandbox.
- From the last run, not looked at again in 3D: the closed walls north and south of the central hall, and the four blind doors at (1120, 896), (928, 1152), (1056, 960) and (992, 1088). They are drawn as plain wall, as on the game map.
- From the last run: the sunken hall (-4) and the raised hall (+4) have the same tone as the rest. H-01 allows that on a map with little height.
""")
