import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All five drops at the chamber mouths now have their line and their one-way arrow, all drawn alike, so the way in from North Gustaberg no longer reads as closed. Only the low finding for compose is left: the arrows' light border pales the lines beside them."
d['new']=[]
d['changes']=[
{"id":"F004","status":"fixed","why":"one-way.north-east, one-way.middle and one-way.east cross ledge-1, ledge-2 and ledge-3 with the tail on the way and the head free on the lower chamber floor, and touch no wall. This replaces what F002 said of these three."},
{"id":"F003","status":"open","why":"Not changed: at F-12 the border still lies over ledge-5 and the wall beside it. It shows at the three new arrows too, on ledge-1, ledge-2 and ledge-3 and the walls beside them (J-3, H-9, I-8). It comes with the stencil, so moving an arrow does not cure it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 191/1, Dangruf Wadi, after the zone review

F004 is fixed: the three drops at J-3, H-9 and I-8 have their one-way arrows, so all five drops are drawn alike. All 26 cells of this review were looked at. There is no new finding.

## Still open
- **F003** (compose, low): the arrows' light border pales the ledge and the walls beside it. It now shows at all five arrows.

## Unsure, for the editors
- **Geysers.** The brief marks one at the foot of the drops at J-3, H-9 and I-8. If they lift people up, these three are not strictly one way, and the arrows there say too much. The data does not show what the geysers do, and the style guide has no sign for it.
""")
