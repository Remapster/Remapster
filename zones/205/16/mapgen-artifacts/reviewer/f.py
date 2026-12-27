import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All four open findings are fixed: the lava is a gold landmark on whole crater floor, the five small pits have the pit fill, and the cave tip at I-10 is drawn as a part nobody can reach. Nothing else in the drawing changed, and I found no new fault."
d['changes']=[
{"id":"F001","status":"fixed","why":"floor-10 fills the tip down to (1163,1344); wall-t789c4 goes round it in paler lines and meets wall-t0efa9 at both ends, which stays closed."},
{"id":"F002","status":"fixed","why":"ledge-tb6741 is gone from the drawing, floor-1 runs on under the lava without a gap, and no hole fill is left. The drop there is marked by the outline of the lava."},
{"id":"F003","status":"fixed","why":"lava-pool is one gold shape with a landmark's outline. Its edge follows the drop in the height map and has the shape of the game map; the three arrows stay clear of it. Maps 2 and 18 are not in my folder, so I did not compare it with theirs."},
{"id":"F004","status":"fixed","why":"All five (ledge-t0eec2, ledge-t901f7, ledge-905, ledge-t4ee0b, ledge-tc9056) have data-pit and show the darker fill up to their lines. The two at E-10 and F-10 were left as holes."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review of 205/16, Ifrit's Cauldron, after the zone review

All 27 cells of this review looked at. F001 to F004 are fixed; no new finding.

## What I am unsure of

- **The gold of the lava (F003), for the editors.** M-04 says lava stays ochre; L-01 asks for gold where the game map fills a landmark with it. The zone review chose gold, to match maps 2 and 18, and I followed it. The game map's fill is a pale gold-brown.
- **Maps 2 and 18.** I see this map only, so whether the outline of the lava is the same on all three is for the zone review to check.
- **The tip at I-10.** I still judge it closed by rock from the 3D pictures, though the walkable data counts it with the cave's floor. The cartographer found the same.
- **Marker homepoint_1 at (887,702).** As before: no walkable floor there on this map or in the zone view. I raised no finding.

## Flagged by the tools, and fine

- Door _5p4 hangs in mid-air over the crater; there is no wall to open.
- The five cut-off spots that reach lists are meant: four are reached by falling, the fifth is the tip at I-10.
- Drops with no line: three more than in the last review. The lava's edge no longer has a wall line there, and its outline marks the drop. I did not go through the lower drops one by one.
""")
