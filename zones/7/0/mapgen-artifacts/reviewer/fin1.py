import json
c={"H-7":"unchanged, covered way and mountains clear","I-7":"unchanged, mountains only","J-7":"only floor-200 was redrawn, border, rocks and hill ends as before","K-7":"border and leader as before","H-8":"unchanged, drop, red arrow, pit and bridge right","I-8":"wall-568 now holds both hills, its west side runs on without a gap","J-8":"the way at (1220,1042) is closed at its west mouth and open as a dead end from the east; the loose chips are gone","K-8":"the two hills at (1386,998) are one outline, the ground under the rock span south of them stays open to the south; the leader still reads over it","L-8":"unchanged, east rim right","H-9":"unchanged, bridges and ledge ways right","I-9":"the joined hill wall-568 is closed all round, rocks as before","J-9":"chips gone, the Tor's cliffs and ledges as before","K-9":"wall-516 stays open inside and the ways on both sides of it are open; chips gone","L-9":"unchanged, right","H-10":"unchanged, covered loop right","I-10":"unchanged, border right","J-10":"unchanged, hills and rocks right","K-10":"unchanged, hills and south border right","L-10":"unchanged, border right"}
json.dump({"format":"remapster-review-delta/1","summary":"All three findings are fixed: the two blocked ways between hills are closed, the loose chips of ink on the Tor are gone, and the small rock wall-516 stays open. Nothing else changed for the worse, and there is no new finding.","remarks":{},"coverage":c,"new":[],"changes":[
{"id":"F005","status":"fixed","why":"Both ways are closed: wall-525 and wall-568 each run round the two hills as one outline. I held the new floor against walkable.geojson again: no way is open any more that the data blocks, and all ground of the plains is still joined."},
{"id":"F006","status":"fixed","why":"The eight chips are gone, and four more of the kind. The faint paper specks left in the floor under them hardly show at zoom 8 and mislead nobody, so they may stay."},
{"id":"F007","status":"fixed","why":"The outline is higher and shows paper inside at zoom 12, and the ways to wall-502 and wall-507 beside it are open."}]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 7/0 (Attohwa Chasm)

All 19 cells looked at. F005, F006 and F007 are fixed, and there is no new finding. The checks flag the same as in r0, for the same reasons.

## Unsure

- **Fourteen gaps between hills** are drawn shut because the walkable floor has a hole right across each. In 3D nothing visible stands there, only cracked ground. Somebody who knows the zone should walk one, for instance (695,888) or (1323,1224): if it is open in the game, the others probably are too.
- **The Tor's cliff lines** follow the data in steps of about a quarter px and look like a staircase when zoomed in very far. The remark tor-cliff-lines asks for no simplifying, so I raised no finding.
- **The way up the Tor**: the ledges are there, but how people get from the ground to the lower ones is not proven by the data.
- **Ledge ways along the chasm**: the short lines at (861,871), (1002,1160) and (1020,1159) are drops of about 20 yalm. If players use them as a way down, each needs a small red arrow (E-09).
- **The leader of Parradamo Tor** now runs close beside the joined hill wall-525 for about 31 px. It still reads clearly and points as on the game map, so I let it stand.
""")
