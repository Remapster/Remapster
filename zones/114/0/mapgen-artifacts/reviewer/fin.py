import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ring of cliffs, the four sunken courts and the seven tunnels follow the data, and every exit is open and named. One landmark is missing: the pond of the Oasis of Garidav lies hidden under floor-1. Nothing else needs a change."
d['new']=[{"role":"cartographer","cell":"F-9/d3","box":[786,1158,824,1212],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"The pond of the Oasis of Garidav is hidden under floor-1",
"text":"The finished map shows bare sand where the oasis has its water; only the palms and the name are left. The game map draws a green pond here, the texture shows two joined pools, and the brief lists the water at 786,1158 to 824,1212. The decorator has drawn the water and its edge (pond.garidav and pond.garidav.edge in decor.svg), but floor-1 runs over both without a hole. Right is: cut a hole in floor-1 along the outline of pond.garidav, so that the water and its thin edge show inside the sand. Add no wall line there: the edge is the decorator's (S-04)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 114/0

One finding: floor-1 hides the pond of the Oasis of Garidav (medium, cartographer).

## Unsure

- **Middle court, H-8.** The data counts the floor of this court as not reached from the desert (brief, "Floor nobody walks" and "Warnings"). The heights and the 3D view show a sand ramp up its east arm, about 10 yalms, partly beside fallen stones, and the game map draws that end open. I left it as drawn, open. Somebody who knows the zone could say whether players walk in and out there, or only drop in.
- **Five sand pits** (ledge-1 to ledge-5). They are in the data, 6 to 8 yalms deep, and the game map does not show them. The reach check says people can drop in and not get back. E-09 asks for a red arrow at a drop that works one way; I raised none, as the arrow would be larger than the pit and the pits lead nowhere. At a glance the small rings could be taken for rocks.
- **Ground outside the cliffs.** The data has walkable ground there. The map ends at the cliffs as the game map does; I agree with that.
- **Palms.** They stand some 20 to 40 px from the pond, looser than in the texture. I will look at them again once the pond shows.

## Checks

- Loose ends: all are either cliffs that run on outside the ring, or the open arms of the courts.
- Drops without a line: the tallest are the crowns of the palms round the pond; I looked at the tallest ones in the list, not at each of the 1802.
- Labels: Cloister of Tremors is flagged for its box; the letters are clear.
""")
