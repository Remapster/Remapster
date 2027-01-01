import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The bare earth at the three broken edges now has the natural floor colour, in the shape the texture map shows and with no line towards the paving. The rest of the map is a closed piece that is easy to follow, and nothing blocks a way. No finding is left."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed"}
d["changes"]=[{"id":"F001","status":"fixed","why":"floor-2, floor-3 and floor-4 are natural floor now. Their outlines follow the pale earth of the texture and height maps at all three edges, floor-1 is cut out beneath them, and no line stands between earth and paving."}]
json.dump(d,open(p,"w"),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index("## Routes"); j=s.index("## Checks")
s="""# Review r0, map 182/102

No new finding. F001 is fixed: the bare earth at the three broken edges has the natural colour (floor-2 at H-5 and I-5, floor-4 at F-10, G-9 and G-10, floor-3 at I-10, I-11, J-10 and J-11). Each piece follows the pale earth of the texture map, with no line towards the paving. The ticket's remark is followed.

"""+s[i:j].replace("The trees and the pointed stones were compared with the 3D view.","The trees and the pointed stones were compared with the texture map; the 3D view was used in the run of 2026-12-31, not in this one.")+"""## Checks

- lint, drops, doors, labels and leaders: nothing. reach: one closed piece, meant (closed-map); the reason holds.
- decor-check lists the six pointed stones on the wall line: they stand on the rim, so that is right.
- The large unreached floor at -31.95 and -49.95 yalm is a flat plane with nothing drawn on it, by the surveyor's handoff; no picture of the halls shows it.

## Unsure

- The smaller patches of earth inside the halls (H-5 to H-6, H-6, G-8, F-9 to G-9, G-10, I-10 to I-11) keep the laid floor's colour. F001 allowed that and the ticket names only the three edges. Read strictly, F-01 would colour them too; the one at H-6 (about 1045,755) even touches the south wall. An editor may want them alike.
- The title says "Map #1", while the brief calls this Remapster map 2. The number comes from zone.json and can differ from the other numbers, so it is not raised.
- The east hall with the fountain, far below, is left out. The floor data has nothing there (F-04, T-06), so I agree. An editor who wants it as a part nobody can reach (F-03) would have to say so.
"""
open(p,"w").write(s)
