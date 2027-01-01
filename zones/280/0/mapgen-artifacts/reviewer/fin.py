import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right and easy to read, and both points of the ticket are in it: the cove's floor and wall run round the corner of sand, and the ore boulder reads as a boulder. Nothing new to raise. Whether players get onto the grove, and whether the cove leads on, only the editors can say."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
 {"id":"F001","status":"fixed","why":"wall-1 and floor-3 run round the corner of sand on the same points, 508,974 to 482,950 to 480,992. The texture map shows the sand ending within about 3 px of that line, the 3D view shows the same triangle, and the cove stays closed."},
 {"id":"F002","status":"fixed","why":"The facet lines make ore-boulder read as a rock at zoom 1 too, and its outline fits the boulder in the texture map. The rock face meets it on both sides without a gap. Keeping the outline instead of the rm-rock stencil is fine: the remark allows either."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
for a,b in [
("The map is right and readable. Two low findings, none that sends it back.","The run for the regeneration ticket. Both of its points are in the map, F001 and F002 are fixed, and there is no new finding."),
("Raised: the ore boulder reads as a niche (low).","The ore boulder now has facets and reads as a rock, joined to the rock face on both sides (F002 fixed)."),
("and the 3D view shows an unbroken rock face","and the 3D view of the last run showed an unbroken rock face"),
("but the 3D view shows sky from end to end","but the 3D view of the last run showed sky from end to end"),
("Raised: a corner of sand is left out in the north-west (low).","The corner of sand in the north-west is now inside the line (F001 fixed)."),
("on purpose, as in 3D.","on purpose; the texture map has it there."),
("- No names:","- The cove's pointed corner is the edge of the data, so it looks a little odd, but the ticket asks for it.\n- The height map here has nothing at that corner, so I judged it by the texture map and a 3D view.\n- No names:")]:
    assert a in r,a
    r=r.replace(a,b)
open('out/report.md','w').write(r)
print(len(d['coverage']))
