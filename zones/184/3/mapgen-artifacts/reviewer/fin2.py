import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The three findings of the zone review are fixed: the stair runs on to the curved ledge, the block in the hall is the square of the game map, and Third Floor has its label. The rest is unchanged and clean. Two low blemishes in the stair chamber stay open for compose."
d["coverage"].update({
"I-9":"unchanged channel and stair chamber; the shadow still lies on the upper floor (F001)",
"J-9":"unchanged, corridor opens into the stair chamber; east end of the same shadow (F001)",
"I-10":"ten new treads carry the flight to the curved ledge, even and faint; the free end of the ring is still square (F002)",
"J-10":"treads go on without a gap or a double line at x 1216, clean"})
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"open","why":"The shadow still lies north of the ring and the curved edge, on the upper floor, and the lower side has none. For compose. By the data of 184/2 the lower side goes down to about 24 yalms at the ledge, so the drop there is larger than the finding says."},
{"id":"F002","status":"open","why":"The end at (1209, 1234) is still square at full width. For compose."},
{"id":"F003","status":"fixed","why":"stair-13 to stair-22 run on in the same fan and spacing over floor-5, up to the curved ledge and clear of it. The 3D view of the zone shows steps there."},
{"id":"F004","status":"fixed","why":"wall-tb970d is a closed square, 966 to 1082 both ways, as on the game map, and the floor ends on its line. The cut corners of the data are given up on purpose, for the same shape on all three maps."},
{"id":"F005","status":"fixed","why":"Third Floor stands at (1024, 416) as a place label, where the game map prints it, clear of the grid lines and 47 px from the tower outline."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 184/3, Lower Delkfutt's Tower, after the zone review

All 14 cells asked for were looked at. F003, F004 and F005 are fixed. No new finding. F001 and F002, both low, stay open for compose: the shadow in the stair chamber lies on the upper floor, and the free end of the ring is not tapered.

## Corrected from the last review

The last review took the south-west part of the stair chamber for flat floor at 28 yalms. It is the lower half of the flight, down to about 24 yalms by the data of 184/2.

## Unsure

- 184/1, 184/2 and 184/15 are not in this folder. That the square block and the label match them rests on the texts of F004 and F005; here they were compared with the game map only.
- The game map has a small circle at the foot of each warp ramp. The map shows the two rails of the ramp instead. Nothing was raised; an editor may want the circle.
""")
