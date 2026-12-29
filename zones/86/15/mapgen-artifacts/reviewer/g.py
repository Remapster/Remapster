import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['H-10']="Unchanged: the southern dead end is closed all round."
d['summary']="The three side caves are now green ponds, open to the cavern as on the game map, and the rest of the cave is as it was: complete, with open passages and joined walls. Only a blemish is left: the shores of the ponds have hard corners."
d['changes']=[
{"id":"F001","status":"fixed","why":"data-pit is off wall-1, wall-2 and wall-3, their rock walls stay, the mouths are open, and floor-1 ends at the shore in all three."},
{"id":"F002","status":"fixed","why":"Each side cave has one pond in the pond colour, up to its rock wall and out to the shore, with the thin edge along the shore only; no gap shows to floor or wall, and the other hollows have no water."}]
d['new']=[{"role":"cartographer","cell":"J-7/a2","box":[1219,869,1243,894],"ids":["floor-1"],"severity":"low","category":"design",
"title":"The shores of the three ponds have hard corners",
"text":"In the mouths of the side caves floor-1 has only three to five points, so each shore reads as a few ruled strokes beside the uneven walls (M-02: drawn by hand). Right: a soft bend along the same shore, with a few more points on floor-1 between the same two ends on the walls, no more than about 2 px off the present line. The decorator's pond-northeast, pond-south and pond-northwest and their edges then have to follow the new points. Also in: H-9, G-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of map 86/15

F001 and F002 are fixed: the three side caves are ponds now, open to the cavern, with a thin edge on the shore. Nothing else on the map changed.

One new finding, low: the shores of the ponds have hard corners. It needs softer points on floor-1 first, then the same points in the ponds. The map can be used without it.

## Unsure

- That the side caves hold water rests on the data's water flag, the green patches of the game map, the water plants level with the brim and the edge of the walkable floor. The 3D view shows no water surface. A look in the game would settle it.
- The shallow hollows elsewhere in the cave carry the water flag too, but stay plain floor, as on the game map.

## Looked at and fine

- lint: the four loose ends are the boulder's ledges, open where sand ramps lead up.
- drops: the same list as in r0: rock steps on the slopes, the rough foot of the walls, and burrows outside the walls.
- reach and doors: all four passages and both doors are open.
""")
