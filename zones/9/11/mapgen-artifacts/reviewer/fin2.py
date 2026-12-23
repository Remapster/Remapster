import json
d={"format":"remapster-review-delta/1",
"summary":"The map now holds only the two north rooms and their three corridors, each up to its warp, as note north-rooms-only asks. It fits the measured floor, the walls join, the doorways are open, and nothing of the hall, the wings, the south rooms or the glacier label is left.",
"notes":{r+":north-rooms-only":"followed" for r in ("surveyor","cartographer","decorator","reviewer")},
"coverage":{
"H-7":"both north rooms are whole, the three measured 10 px doorways are open, walls join; the south corridor ends open at the warp at (992, 928), as the note asks",
"I-7":"both east corridors end open at the warps at x 1136; the loop's far end past them is left out, which fits the note"},
"new":[],
"changes":[{"id":"F001","status":"withdrawn","why":"Note north-rooms-only takes the glacier passage and its label off this map. Both are gone from the drawing and labels.json, so no exit or link is needed here."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/notes.md','w').write("""# Review 1 after note north-rooms-only, map 9/11

No new finding. F001 (no link for the exit to Beaucedine Glacier) is withdrawn: the note takes that exit off the map.

Unsure of:

- The far end of the north-east loop, east of x 1136, is left out. The note says "up to the warps" but does not name this piece. In 3D the floor goes on there and joins the two corridors. I read the note as the surveyor and the cartographer did.
- The three corridors stop with a straight, open end at the warps, with no fade and no mark. The fade is drawn only on floor past an exit, and the note wants none there. A player may read the ends as unfinished; that is for people to judge.
- That a player never gets past the warps is a guess in the note itself. Nothing in this folder can check it.
""")
