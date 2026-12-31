import json,re
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The one new remark is followed: the Blacktea River's south end is open, its two banks stop apart and the water fades out between them, as at the north end. F007 is fixed. The earlier remarks still hold, every way reads right, and nothing new is wrong in the 45 cells."
d["remarks"]={"cartographer:blacktea-south-end-open":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F007","status":"fixed","why":"The line across is gone. wall-t475e6 tapers to its end at (1581,755) and wall-t475e6.1 at (1613,755), and in the finished map the water has faded to paper between them, with no hard edge. The banks' course and the north end read as before."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
r=open("out/report.md").read()
routes=r[r.index("## Routes"):r.index("## What I am unsure of")].rstrip()
open("out/report.md","w").write("""# Review of map 94/2, Windurst Waters [S], regeneration run for ticket #901, r0

All 45 cells looked at. The new remark blacktea-south-end-open is followed and F007 is fixed: the river's banks stop apart in the south and the water fades out between them. The earlier remarks (islet-paler-line, grove-yard-paler-lines, pond-green-water, river-name-on-water, west-gate-one-way, south-gate-one-way) still hold. No new finding.

"""+routes+"""
- Blacktea River: L-3, L-4, L-5, M-5, L-6, M-6. No way for people; both ends are open and fade out.

## What I am unsure of

- **The river's south end.** It ends about 80 to 135 px north of where the game map ends it, because ground lies over it in the data. The east bank turns inward for its last 20 px, as the water's edge does in the data, so the open end is narrower than the river. I took this as right.
- **The grove yard.** The cartographer asks an editor to confirm it (handoff paler-parts-ask): the floor data is missing in an exact rectangle there, which may be a gap in the data. I judged only that the remark is followed.
- **The roads behind the gates.** The data calls both out of reach. The remarks keep them as drawn, so their full strength is no finding.
- **Colour of 94/1.** The remark pond-green-water says its waters turn green as well. That map cannot be seen from here.
- **What else changed.** The sandbox has no copy of the last run's files, so I could not compare the shapes one by one. `gone.md` lists nothing gone.

## The checks

- labels, leaders and doors: nothing listed.
- lint: five free ends, all meant (the four ends of the river's banks, the ledge beside the Rhinostery's stairs).
- reach: ten places, all with a handoff; I agree with the reasons.
- drops: 19 beside walked floor with no line. I cropped two places: at (944,986) it is a small raised thing on the street, about 14 by 7 px, and at (1250,928) a small platform; neither is a ledge. The others I judged by place and size only: under the gold houses, at the gate towers, on wooded ground nobody gets to, or short pieces.
- decor-check: the four towers and the two beds on walls, all meant.
- For the cells I read the map pictures, not the data sheets beside them. I compared the river's south end and the two drops above with the data.
""")
