import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three faults for the roles are fixed: the way north-west of the pit is open, the arrow to Behemoth's Dominion has only its own label near it, and the coast runs unbroken. The other narrow ways are wider too, and the changes broke nothing. Only the stepped slope shading, a low finding for compose, stays open."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"At zoom 7 a clear strip of floor runs all along the way, about 9 px wide at (976, 904). The bend at (977, 1028), the way at (902, 1003) and the mouth of the south cave are open as well."},
{"id":"F002","status":"fixed","why":"Delkfutt's Tower now stands in two lines above the tower, clear of the cave's sides. Nothing stands between the exit arrow and Behemoth's Dominion."},
{"id":"F003","status":"fixed","why":"The shore is one unbroken line through (817, 1004); at zoom 8 the notch is gone."},
{"id":"F004","status":"open","why":"The stepped lines still show on the snow fields from zoom 4. compose has not changed them; it is for the editors."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 126/0 Qufim Island

F001, F002 and F003 are fixed. There are no new findings. F004 (low, compose) stays open for the editors.

What I am unsure of:

- **Slope shading (F004).** The stepped lines hardly show at normal size. Whether they matter is for the editors.
- **Delkfutt's Tower.** The west cave runs between the name and the tower. The name is about 40 px above the tower's crown and reads as the tower's, so I accepted it without a leader.
- **The exit label Lower Delkfutt's Tower.** The label check still flags it for the grid line y 832 and for touching the tower. The letters are clear of both, so I raised no finding. An editor may see it more strictly.
- **Widened ways.** At the narrow spots the walls now stand a few px outside the data's floor, so that the ways read as open. I think that is right at this scale.
""")
