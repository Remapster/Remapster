import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="Both findings are fixed and nothing new came up. The two spiral stairs now have one way in each, the open foot on the east side, and the south exit fades out like the other ways. The map is clean in every cell looked at."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"Both top ends have a line from the core to the ring that joins cleanly at each end, with the shadow of a drop on the hall side. The feet at v 832 and v 1216 are open, no ring runs round the hall floor beside them, and the dashed wall-908 is still there. reach lists no way as shut."},
{"id":"F002","status":"fixed","why":"The sides of floor-4 are solid and fade out, as at the north passage and the basement stairs and as on the game map."}]
json.dump(d,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Review r1 of map 184/1, Lower Delkfutt's Tower

22 cells looked at. Both findings of r0 are fixed, none is new, none is open.

## For the editors to know

- **Top ends of the spirals.** A line now stands across each passage to map 2 at u 704. W-05 (a line at a drop) went before E-01 (a passage is open), as the passage leads on 12 yalms above the hall. If you want another sign for a passage that leaves on a higher level, these two spots need it.
- **West corridor.** It goes on under the south-west spiral into the hall. The map tells this only by the dashed line of its south side; the ring over its mouth and the new line are solid, as edges of the stairs above. That is right by F-07, but a player may take the corridor for a dead end.
""")
