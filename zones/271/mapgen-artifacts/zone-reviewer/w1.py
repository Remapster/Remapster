import json
R='./'
d={"format":"remapster-review-delta/1",
"summary":"Both changes on maps 7 and 9 are right, and their passages to the other maps are as they were. The 18 maps fit together. One blemish is left: the red arrows on map 12 are smaller than the one on map 7, at the same kind of drop.",
"new":[{"map":"271/12","role":"decorator","cell":"H-9","box":[840,1005,980,1130],"ids":["drop.west-pocket","drop.south"],"severity":"low","category":"design",
"title":"The two red arrows are the small size, the one on map 7 has the full size",
"text":"drop.west-pocket and drop.south are 72.8 x 26 px, drop.ledge-1 on map 7 is 112 x 40 px, at the same 10 yalm drop in a way of about the same width. The small arrow is only for a way narrower than its head (L-06). The full head is about 21 px wide and both ways here are over 30 px, so the full size is right, as on map 7 (Z-01). Keep the anchors at 892,1024 and 957,1087 and the turns. If the head of a full one comes too close to the end of the west pocket or to the bend in the south, keep that one small and say so. Also in: G-8."}],
"changes":[
{"id":"F001","status":"fixed","why":"drop.ledge-1 crosses ledge-1 from the upper floor in the east to the lower floor in the west, clear of both walls. The line now reads as a drop, as on map 12. The full size follows L-06; my text pointed to the small size of map 12, which was wrong, and map 12 has its own finding now."},
{"id":"F002","status":"fixed","why":"The free line is gone, the cave wall west of it is as it was, and the lip looks as on maps 13 and 17."}]}
json.dump(d,open(R+'out/review-delta.json','w'),indent=1)
open(R+'out/report.md','w').write("""# Zone review r1, zone 271

Looked at maps 7 and 9, which changed, and at map 12, which map 7 meets. F001 and F002 are fixed. One new finding: map 12 (low, decorator), the size of its two red arrows.

## Unsure of

- **Size of the red arrows.** In r0 I pointed to map 12's small arrow as the measure. By L-06 the full size on map 7 is right and map 12 is the one that differs. In map 12's west pocket a full arrow is a tight fit.
- **Ropes at the drops.** A rope hangs at the drop on map 7 and at both on map 12. If people can climb it, the drops are not one way and all three arrows are wrong. The data does not say; an editor who knows the zone can.
- **Map 4, east end (about 1236,795).** The game map lets this way fade out at about 1180,835, ours goes on to a closed end, as the floor and the 3D view do. `passages.json` has no passage there. A warp would not show in the data I have.
- **Map 4, same way.** The floor changes tone in a small visible step at about 1193,803. It is a blemish inside one map, so it is no finding here.
- **Map 18** meets no other map in `passages.json`, and neither the floor nor the game map shows a way out. People must get there by a warp.
""")
