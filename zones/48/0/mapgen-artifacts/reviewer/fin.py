import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Al Zahbi reads well, and all 19 names stand where labels-after-sketch puts them, with their leaders and arrows; walls, floors, water and landmarks show no new fault. One dot misses its place: that of Chocobo Stables touches the outside of a closed wall, because the remark counts on a doorway that is not there. The shadow in the Hall of Binding (F012, compose) is still on the wrong level."
d['remarks']={"decorator:labels-after-sketch":"followed"}
d['new']=[{"role":"decorator","cell":"G-9/b4","box":[852,1205,884,1227],"ids":["shop.chocobo"],"severity":"low","category":"correctness",
"title":"the dot of Chocobo Stables touches the outside of a closed wall",
"text":"The dot stands at 861,1216, as labels-after-sketch gives it. The remark means it to stand in the middle of an open doorway in the outer wall. There is none: wall-tdbf2a closes x 864 from y 1205 to 1227, the height map and the texture show unbroken walkway behind it, and walkable.geojson has no floor at 861,1216. So the dot lies on bare paper against the wall. The stables are the dashed alcove at street level, x 870 to 883, open to the alley on the east; the game map's own leader ends at its mouth, about 881,1216. Right would be the dot in the middle of the alcove, about 877,1216, with the name and the bends of the leader where they are now. This differs from a given position, so an editor has to agree first; until then the dot stays. The wall is right and stays closed."}]
d['changes']=[{"id":"F012","status":"open","why":"still so: at y 701 the walkway darkens from x 1474 to 1510 by about 3 to 9 of 255 levels, and the hall's floor beside it at y 690 has no shadow"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Al Zahbi (48/0), regeneration ticket #398

All 19 labels of labels-after-sketch are on the map with the positions, leaders and arrows it gives. Walls, floors, water and landmarks show no new fault.

## Open
- New (low, decorator): the dot of Chocobo Stables touches the outside of a closed wall.
- F012 (low, compose): the shadow in the Hall of Binding lies on the walkway instead of on the hall's floor below it.

## For an editor to decide
- Chocobo Stables: the remark puts the dot at 861,1216, in an open doorway. The data has no doorway there. The stables are the dashed alcove behind the wall, so 877,1216 would be the place. May the dot move?

## Checks
- reach: one island, the lower floor of the hall, which nobody reaches.
- leaders: the lines crossed by Blacksmith, Goldsmith and the stalls are meant by the remark. The labels that svgq says are crossed or overlap are clear in the picture; only their boxes touch.
- labels: the three arrows that start 71 to 101 px past the road are meant by the remark.
- doors, lint, drops: covered streets, the open ends of stairs, stalls and the gold buildings; right as drawn.
- decor-check: the six gate towers lie on the wall on purpose.

## Unsure of
- Weapon Shop's leader passes about 2 px from the walkway's outer corner at 1312,800 and over the wall's corner at 1279,864. It stands as given, so it is no finding.
- Moat stands on the plaza beside the water, as on the game map, 4 px higher than its given place to clear the grid line.
""")
