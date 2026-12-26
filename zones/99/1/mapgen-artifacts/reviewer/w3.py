import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The three fixes are right: all four passages run on dashed, the tunnel is a covered way, and the three small chambers are straight with eight corners. Every way is open and every spot can be reached. Left are the two statues, a question for an editor, and a faint seam in the tone at the south passage, for compose."
d["coverage"]["I-10"]="The way past the passage is dashed and stops short of the tunnel; a faint darker patch lies on its floor, see the new finding. The tunnel runs on as a covered way to its open south end and fades in I-11."
d["new"]=[{"role":"compose","cell":"I-10/c4","box":[1140,1306,1174,1318],"ids":["context.shade.3","floor-5"],"severity":"low","category":"design",
"title":"A darker patch with a straight edge lies on the way past the south passage",
"text":"On floor-5 the floor has a darker band along its middle, from x 1140 to the fade, with a straight edge across the way at x 1140, where the map's own floor goes on lighter. It was there in the last review too. The way past J-8 (floor-4) has no such band. The likely source is the shade picture context.shade.3 that compose lays there; perhaps it takes its tone from the tunnel beside it, 16 yalms lower, but I did not confirm that. E-02 asks for floor that goes on without a seam. Right: one even tone that only fades out, as at J-8."}]
d["changes"]=[
{"id":"F001","status":"fixed","why":"The ways past J-8 and I-10 have dashed sides now, like those at G-7 and I-11, and their shapes are unchanged."},
{"id":"F002","status":"open","why":"Nothing new: the four shapes are still drawn, and only an editor who knows the zone in play can say whether the statues stand in this time. The one in the small round room is clear of its new outline."},
{"id":"F003","status":"fixed","why":"The tunnel has the paper colour and two thin, brown, dashed sides from the trap room to the passage, and fades out in the same style past it. The stairs stay in it. The end under the trap room is still a hidden wall, as it should be."},
{"id":"F004","status":"fixed","why":"All three chambers are straight built walls with eight corners, 32 px wide, and join their corridors without a gap; lint and reach find nothing. This folder has no drawing of 99/2, so the 10 px cut of the corners is not compared with it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Second review of map 99/1 (loop 2, r0), Castle Oztroja [S]

F001, F003 and F004 are fixed. F002 stays open for an editor. One new low finding is for compose. Nothing sends the map back.

What I am unsure of:

- **The two statues** (F002): this zone's data has none at (930, 1056) and (1056, 1124), but the game may place them itself. Only a look in play settles it.
- **The corners of the small chambers** (F004): cut by 10 px, the cartographer's choice. My folder has no drawing of 99/2, so whoever has both maps should compare them at (1056, 1120).
- **The darker patch at the south passage** (new): it is faint and was already there in the last review, where I missed it. Why compose makes it is a guess.
- **The fall from the trap room to the pit and the tunnel** is read from the trap door and the lid, not seen in play.
- **The seven stairs to 99/2 inside the hall**, listed in the brief, are not drawn, as the pictures show plain floor. Not confirmed in play.

In the last review I accepted the tunnel's solid walls. The zone review was right to ask for a covered way.
""")
