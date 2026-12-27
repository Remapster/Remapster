import json
d={"format":"remapster-review-delta/1",
"summary":"The map is clean and reads at once. The one-way arrow in the hall now has the stencil's own size and crosses the ledge clear of every line. Only its light border is a blemish: it pales the wall and the pillar beside the head.",
"remarks":{},
"coverage":{
"G-7":"Unchanged: the exit doorway is open at its true width, the way past it fades out below the arrow. Reach calls the exit shut only because the zone line's box is wider than the doorway.",
"H-7":"Unchanged: corridor walls, stairs and the doorway at (992, 960) are clean.",
"G-8":"Unchanged: the corridor's south wall and the doorway at (928, 960) are clean.",
"H-8":"The larger arrow starts in the middle of the hall and passes between two teleporters without touching them. Door _202 is open; the flagged drops are pillar bases.",
"G-9":"Unchanged: only paper; the balcony outside has no walkable floor.",
"H-9":"The arrow's head lies on the lower floor, clear of the pillar and the walls by a little; its light border pales both, which is the new low finding. Ledge, pillars and south wall are as before and right.",
"I-9":"Unchanged: only paper; the arrow's empty box reaches in, but no ink or border does."},
"new":[{"role":"compose","cell":"H-9/d1","box":[1044,1078,1088,1118],"ids":["one-way-hall","wall-t95597","ledge-te43c2","wall-ta004d"],
"severity":"low","category":"design","title":"The light border of the one-way arrow pales the walls beside it",
"text":"The light border of one-way-hall lies over the ink. wall-t95597 beside the head, ledge-te43c2 on both sides of the shaft and the pillar wall-ta004d turn from dark brown to a washed-out grey brown, so the wall looks fainter there than everywhere else. Right: the border lightens only the floor and its tone, and the wall lines keep their full ink, as L-06 has it for the halo of a symbol (it takes away from every fill, but no line). Only the red arrow itself covers the ledge. The arrow's size and place are fine. Also in: H-8."}],
"changes":[{"id":"F001","status":"fixed","why":"The arrow is 112 by 40 px, the stencil's own size, and runs from the upper floor across the ledge to the lower one. Its ink touches no platform, pillar or wall. How it compares with 72/9 cannot be seen in this sandbox."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
