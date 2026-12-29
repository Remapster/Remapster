import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['H-10']="Unchanged: the southern dead end is closed all round."
d['summary']="The map is complete and nothing is left to change. The ponds have soft shores, the walls round the two flooded caves step back, and all four passages are open."
d['changes']=[
{"id":"F003","status":"fixed","why":"All three shores are soft bends between the same ends on the walls, and the ponds and their edges follow them with no gap or overlap. It is no duplicate of F001: that one was about pit marks and walls across the mouths, which stay fixed; this one was only about the shape of the shore."},
{"id":"F004","status":"fixed","why":"wall-1 and wall-2 are pale round the two flooded caves; the walls beside walked floor keep full strength up to the mouths, and so does wall-3 round the small pond."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 86/15, after the zone review

F003 and F004 are fixed, and there is no new finding. F003 is not a duplicate of F001: F001 was about the pit marks and the walls across the mouths, F003 only about the shape of the shores.

## Unsure

- That the side caves hold water rests on the data's water flag, the green patches of the game map, the water plants level with the brim and the edge of the walkable floor. The 3D view shows no water surface. A look in the game would settle it.
- The shallow hollows elsewhere in the cave carry the water flag too, but stay plain floor, as on the game map.
- Very close up, the pale walls of the two large ponds show two tones, as the pond ends under the middle of the see-through line. At normal size it does not show, so it is no finding.

## Looked at and fine

- lint: the four loose ends are the boulder's ledges, open where sand ramps lead up.
- drops: the same list as before: rock steps on the slopes, the rough foot of the walls, and burrows outside the walls.
- reach and doors: all four passages and both doors are open.
""")
