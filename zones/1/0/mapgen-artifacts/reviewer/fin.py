import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the ship's deck clearly: the outline is closed and joined, and the ramp, the walkway round the closed cabin and the paddle wheel are at their true places. No water is drawn, as the editors want. One blemish is left, for compose: two ledges end in the open cut off square."
d['remarks']={"decorator:no-sea":"followed"}
d['new']=[{"role":"compose","cell":"G-9/c3","box":[904,1164,940,1204],"ids":["ledge-t7cf6a","ledge-1"],"severity":"low","category":"design","title":"Two ledges end in the open cut off square","text":"The free north end of ledge-t7cf6a at (922, 1172) is cut off square at full width. W-10 wants a wall line that ends in the open to taper to a point over its last 28 px, and compose does that. In map.svg both ledges are plain strokes with a butt end. The lines themselves are right: they stop where the drop falls under 1 yalm. Right: both free ends run out to a point. Also in: I-9, the south end of ledge-1 at (1114, 1136)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 1/0

One finding, low, for compose: the free ends of `ledge-t7cf6a` and `ledge-1` are cut off square (W-10). Nothing goes back to a role.

The remark `decorator:no-sea` is followed: the paper round the ship is plain.

## Unsure

- **Square ends.** compose may take the end of `ledge-1` for the side of an opening, as the cabin wall is 32 px away. Then its full width is right. That does not explain `ledge-t7cf6a`.
- **Bow steps.** The three lines are 25 px apart, F-08 says 4 to 6. They lie on the real edges in the height map, so I accepted them.
- **East walkway.** The data reaches it only down to y 1190. The floor is drawn on to the stern, as the planks go on without a step.
- **West walkway.** A nook about 20 px wide goes on south of y 1299, beside the wheel frame. It is left out, which W-07 allows.
- **The change on master** (`zones/1/0/settings.json`). The file is not in the sandbox, so I could not check that nothing of it got lost.
""")
