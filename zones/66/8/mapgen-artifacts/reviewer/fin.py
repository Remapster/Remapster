import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"J-9":"way to 66/9 is dashed past the passage; ledge-37 stops where its bank does and the clay oven is gone","J-10":"bare paper but for the faded end of the way to 66/3; clean"})
d['summary']="The map shows every hall, tunnel, ramp and passage of the data, now with the log bridges at the hall corners and dashed ways past the passages, as on the other maps of the zone. A player can find the way through it. One small blemish is left: a tree in front of a tunnel mouth."
def c(i,s,w): return {"id":i,"status":s,"why":w}
d['changes']=[
c("F001","fixed","Head and tail stand clear of the walls, and the arrow crosses ledge-30 from the high side to the low one."),
c("F002","fixed","ledge-37 ends at (1277, 1155), where the step in the heights runs out. It narrows as far as so short a line can."),
c("F003","fixed","All 32 bridges are there, eight in each hall, and lie on the planks of the texture map. The ledges are open at both ends of each, and the gully's sides run under them, short and faint."),
c("F004","fixed","The ways past all six passages have dashed sides that fade out."),
c("F005","fixed","jar-cell has the lighter line and r 4, and does not touch the wall."),
c("F006","fixed","The circle is gone and the floor there is plain."),
c("F007","accepted","Trees stand in the west, east and south halls. The decorator's reason for the other four trunks holds: at their true places a tree would cover the corner steps or the mound, and the nearest clear spots are 17 to 26 px off, against M-03. That tree-3 stands too near a tunnel mouth is a finding of its own.")]
d['new']=[{"role":"decorator","cell":"H-9/c2","box":[1009,1140,1039,1193],"ids":["tree-3"],"severity":"low","category":"readability",
"title":"tree-3 stands in the mouth of the tunnel from the middle hall",
"text":"The tip of the tree, at about (1024, 1143), lies between the two wall corners of the tunnel mouth at (1018, 1144) and (1030, 1144), and its crown stands right before it, so the way into the south hall looks blocked. The tree is already 8 px south of its trunk at (1022, 1182), and ledge-13 begins close below its foot, so it cannot go much farther south. Right: the mouth and the ground before it are free. If no clear spot is near the trunk, leave this tree out, as the four trunks where a tree would cover lines."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report, review r0 of map 66/8, after the zone review

All 25 cells were looked at again. F001 to F006 are fixed, F007 is accepted. One new low finding, on tree-3; nothing sends the map back.

## Looked at and right

- lint's 4 gaps and the new loose ends are the ledges' ends at the log bridges. They are open on purpose: people walk across there. The other loose ends are the ramps' sides and the short banks, as before.
- The 5.3 yalm drop at (1280, 1157) is a small object on the floor beside the clay oven, not a bank.
- Door `_jup` belongs to the barred jar, not to a wall, so it needs no opening.
- The islands reach lists are the terraces and mound of the middle hall, as the handoff says.

## Unsure

- The log bridges have no edge lines, though F-07 gives a bridge solid edges. The zone review asked for them as on 66/4. That map is not in my folder, so I could not compare.
- Four big trunks have no tree. If likeness to 66/9 counts for more than the true place, the decorator's reply to F007 names the nearest clear spots.
- I took the decorator's word that the trunks are conifers; I did not check them in 3D.
""")
