import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="Both stone gates now have their red one-way arrow, from the road through the opening to the street, as the two new remarks ask; gates, openings and road are as they were. Nothing new is wrong in the 45 cells. One low finding stays open, the islet's line; the one on the narrow gate openings is accepted, as the remarks want the openings kept as drawn."
d["remarks"]={"decorator:west-gate-one-way":"followed","decorator:south-gate-one-way":"followed"}
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"accepted","why":"The remarks west-gate-one-way and south-gate-one-way, newer than this finding, say that each gate and its opening stay as they are drawn. The openings are still about 6 and 8 px wide, but the arrow through each shows that it is a way and which way it works."},
{"id":"F002","status":"open","why":"Looked at again: wall-t28aa7 is unchanged, as the cartographer did not run; the islet's line is still at full strength."}]
c=d["coverage"]
c["G-8"]="West gate: the red one-way arrow goes through the middle of the opening, head on the street with room round it; walls, towers and opening are as before, as the remark asks."
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review of map 94/2, Windurst Waters [S], regeneration run, r0

All 45 cells looked at. The remarks west-gate-one-way and south-gate-one-way are followed: a small red arrow goes through each gate, from the road to the street, and touches no wall. No new findings. F001 is accepted, F002 (low, cartographer) stays open because that role did not run.

## What I am unsure of

- **F001, the narrow gate openings.** They are 6 and 8 px wide on the map, the piers leave about 10. I accepted this because both remarks say the opening stays as it is drawn. If the editors only meant that the gate must not be closed, the finding can be opened again.
- **F002, the islet's line.** The cartographer kept it at full strength as coast (S-04). I read F-03 and S-02 as half opacity for every part nobody can reach. The editors may see it otherwise.
- **The roads behind the gates.** The tester found no way onto either road from the street. If they cannot be reached from anywhere, F-03 would make their lines paler. The remarks say the road stays as it is drawn, so I raised nothing.
- **Blacktea River's name** stands about 145 px from the river's end, nearer to the lake. Its position is a given one, so I raised nothing.
- **What else changed.** The sandbox has no copy of the last run's files, so I could not compare the drawings shape by shape. `gone.md` says nothing is gone, and walls and floors (`drawing.svg`) are the same file as in the last review.

## The checks

- labels, leaders and doors: nothing listed.
- lint: three free ends, all meant (the river's open north end, the ledge above the Rhinostery's stairs).
- reach: the ways to 94/1 it lists are wooded banks or covered river without floor on purpose. The big island is the whole town: this map has no exit to measure from.
- drops: 19 beside walked floor. Walls and floors are unchanged since these were judged in the last run; I did not judge each one again.
- decor-check: the four towers and the two beds on walls, all meant.
""")
