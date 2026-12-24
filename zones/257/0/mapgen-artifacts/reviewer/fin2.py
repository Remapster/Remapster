import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is ready for the editors. Every way people walk is open and drawn, the round terrace on the ramp now too, and the landmarks and names of the game map are in place. Two low findings on tone are left, both for compose."
d["changes"]=[
 dict(id="F008",status="fixed",why="No line crosses the mouth at x 1141 any more, and the ledge starts at y 1049, where the drop passes 1 yalm. The terrace is open to the ramp; the aqueduct's wall is whole north and south of it."),
 dict(id="F007",status="open",why="Unchanged: the portico is a step lighter than the ramp, the ramp's steps have slanted and notched edges, and the aqueducts have the plain tone of the street at 0."),
 dict(id="F009",status="open",why="Unchanged: the road past x 1811 still starts in the plain tone beside the near white floor."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r2 of Eastern Adoulin, 257/0

F008 is fixed: the round terrace is open to the ramp. Nothing new was found. Open are F007 and F009, both low and for compose.

## Checked and left as it is

- `reach` lists two islands: the part east of the west aqueduct, whose solid edges lie over the street as a bridge's do, and the east aqueduct, which nobody reaches.
- `lint`: the gap at (710,906) is the waterway's mouth; the free ends are the shore lines, the ramp's divider and the stairs' line at x 1236.
- `drops` beside walked floor: lamps, planters, carts and furniture.

## Unsure, for the editors

- The castle road follows the data, longer than the game map's shortened form. Its stretch at y 620 to 668 has only parapets in the data.
- Whether bridges nobody reaches should take the tone of their height (part of F007) is not settled in the style guide.
""")
