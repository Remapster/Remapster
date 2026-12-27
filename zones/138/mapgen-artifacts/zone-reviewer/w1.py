import json
json.dump({"format":"remapster-review-delta/1","summary":"Map 138/3 now has its twelve red arrows in the rotundas, and nothing else on it changed, so the passages to maps 138/2 and 138/4 are as they were. The shadows in the rotundas are still missing; that is for compose.","new":[],"changes":[
{"id":"F001","status":"fixed","why":"Each of the twelve mouths has its red arrow across its inner edge, tail in the corridor, head on the rotunda floor, and the three heads in a rotunda keep apart. They are small, 28 % of the stencil's size, but they read at zoom 3, and at full size none would fit. No arrow touches a wall other than the edge it crosses."},
{"id":"F002","status":"open","why":"Still so: the rotunda floor along ledge-1 to ledge-12 has the same even tone as the mouths, with no shadow, while the great hall has one. The arrows did not change that, and compose has not answered."}]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 138

F001 (red arrows in the rotundas of map 138/3) is fixed. F002 (no shadow at the foot of the same drops, compose, low) is still open, for the editors. Nothing new. Only the arrows changed on map 138/3, so the passages stand as r0 found them.

## For the editors

- The decorator says that the original of this map, 161/15, has no red arrows at these drops, so the two maps now differ. I cannot see 161/15 from here. I asked for the arrows by E-09 without knowing of it. Either 161/15 gets them too, or they go here.
- The arrows stand at 28 % of the stencil's size, against L-06. At full size not one fits in a rotunda.

## Unsure

- The great hall of map 138/3 has four more drops of about 4 yalms without stairs (ledge-13 to ledge-16) and no arrows. By E-09 they may need them. I did not raise it, as the answer on 161/15 decides it too. Their shadow does show which side is lower.
- That nobody can climb back up is from the heights, not from the game itself.
- Map 138/4 has no passage in the data but the hole above it. Its four round pads look like the way out by a warp; I did not verify that.
""")
