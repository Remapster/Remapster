import json
json.dump({"format":"remapster-review-delta/1",
"summary":"All three findings are fixed and nothing new came up. The three ways between 161/1 and 161/2 are open on both maps, 161/16 now looks like the rest of the castle, and the outer wall is the same line on both maps. Whether the middle gate really opens is not proven by the data; that is for the editors.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"On 161/1 the wall is open from y 985 to 999 between two short pieces, and the way's floor runs on to the west and fades. It meets the middle way of 161/2, which has its sides at y 986 and 998 and the same short pieces at the same place. No data shows that the gate never opens."},
{"id":"F002","status":"fixed","why":"161/16 has laid floor and straight built walls, at the same positions and with clean corners. It now matches 161/15 above it."},
{"id":"F003","status":"fixed","why":"On 161/2 the outer wall is 3 px wide and tapers to a point at both far ends, like wall-2 and wall-3 on 161/1. The short pieces between the ways have the same width."}]},
open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, zone 161

All three findings are fixed. There are no new ones.

## For the editors to check

- **Does the middle gate between 161/1 and 161/2 open?** Both maps now show the way open (161/1 at px 730, 992; 161/2 at px 1178, 992). For it: the walkable floor runs through, passages.json lists the passage, and the two listed doors of 161/1 have the same kind of bars. Against it: `doors.md` of 161/1 does not list this gate, and 161/2 has no list of doors at all. If it never opens, the way has to be closed on both maps.
- **161/16, built or natural.** It is now drawn as built, like the other three maps. The stone looks rough everywhere in this castle; if you want it natural, that goes for all four maps.

## Looked at and left

- 161/16 has no walked way back up in the data. The four round pads there may be warps; signs for warps are not built yet.
- At the open end of a way there is a very faint sliver of floor past the fade, on 161/1 near (674, 996) and on 161/2 near (1204, 977). It shows only when zoomed in.
""")
