import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and easy to read: the cavern, the pond with its streams, the island's tree, the five passages and the exit are in place, and every wall joins. One question is left for the editors: whether people can climb the steep falls in the north, west and east passages. Nothing is asked of the roles."
d['new']=[{"role":"data","cell":"H-6/b1","box":[1008,704,1037,750],"ids":["floor-7","floor-8","floor-9"],"severity":"low","category":"missing",
"title":"Can people climb the falls in the north, west and east passages?",
"text":"Past the lip of the north passage the ground falls from about 16.6 yalms at y 750 to 4.9 at y 704, at its steepest about 50 degrees, down a bare rock face in the 3D view. The map shows this as plain, level floor. The west and east passages fall the same way. Also in: F-8, J-8. The evidence disagrees: the walkable floor breaks off on the slope in all three (in the north between about y 742 and 736), which speaks for a drop nobody can walk up; but the hand-placed markers there are map_from_f, map_from_c and map_from_b, while the two level passages have map_a and map_d, which may mean that people arrive by these three. Somebody who knows the zone or can try it in the game has to say. If people can only go down, each needs a ledge line at its top (W-05) and a red one-way arrow down (E-09). If they can walk both ways, the map is right as it is."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 153/2 (The Boyahda Tree)

All 33 cells were looked at. The walls join, the passages and the exit are open, and the label and arrow are clear. There is one finding, low, for the editors (`data`).

## What I am unsure of

- **The falls in the north, west and east passages.** The ground drops about 12 yalms there and the map does not show it. The walkable floor breaks off on the slope, but the markers `map_from_b`, `map_from_c` and `map_from_f` may mean that people arrive that way. I could not settle it from the files, so no ledge or arrow is asked for yet.
- **Wading.** The northeast floor, the island and these three passages are reached only through the water. That it can be waded is assumed by the cartographer; I found nothing against it, and nothing that proves it.
- **The pond.** The game map shows plain ground there. Texture, heights and the 3D view agree on dark water or a dark stream bed, so I accept it as drawn.
- **The end of the southeast tunnel.** The data has more floor past the exit to Cloister of Storms, down to a chamber. It is left out on purpose, and I agree: the zone line lies across the tunnel before it.

## Checks

- lint, doors, labels, leaders and decor-check: nothing to look at.
- reach: two islands, the northeast floor and the tree's island, both explained by the water.
- drops: 74 spots with no line, the tallest 3.8 yalms. I looked at the 14 tallest in the list: they are the rock foot along walls already drawn, the tree's trunk, or floor past the exit that is left out. The list leaves out the falls in the three passages.
""")
