import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its changed original and keeps what this zone has otherwise: the gate in the west corridor, the hall without its gone pillars, and the pit and tunnel under the trap room. The stairs on the way east came in cleanly. Nothing new is wrong; the statue question and the faint seam at the south passage are still there, both low.",
"remarks":{},
"coverage":{
"S1":"The gate wall stands on both sides of the corridor with an opening as wide as door _2r4, as the height map shows it. The exit way is open and fades out. The new braziers and small wall pieces of places 5 to 8 are too small to draw.",
"S2":"North-west corridors: walls join, all ways into the hall are open, same as the original.",
"S3":"North corridor and its passage: walls join, the way runs on dashed and fades out, no seam.",
"S4":"The four gone pillars are out and the height map shows flat floor there. The flagged drops at (946, 1070), (948, 1038), (952, 1045) and (951, 1067) are thin posts of the new objects, far under 9 square yalms, so they need no line. The two rocks still stand. Door _2ry is a small object in the round room, no opening. The statues of F002 are unchanged.",
"S5":"The stairs on the way east lie between the walls, evenly spaced. The trap room is solid, the pit and the tunnel's end under it are dashed. Lid _2rd lies in the pit's floor and needs no opening. The tunnel's flights match the climb in the height map, with the landings left free.",
"S6":"South-west corridors: walls join, ways into the hall are open, same as the original.",
"S7":"South corridor and small chamber: straight walls, no gaps, ways open.",
"S8":"The tunnel runs on as a covered way and fades out past the passage. The south passage stops short of it, so the two do not look joined. The darker band of F005 is still on floor-5.",
"whole":"Beside the original, the game map and the texture: no way, wall, road, water or building differs that no spot covers. The sides past three passages are dashed here and solid in the original, which F001 settled. The arrow points west out of the exit road, and its name is the nearest one to the tip."},
"new":[],
"changes":[
{"id":"F002","status":"open","why":"The four statue shapes are still drawn at (930, 1056) and (1056, 1124), and the texture and height map show no statue at either. Only an editor who knows the zone in play can settle it."},
{"id":"F005","status":"open","why":"Looked at again at zoom 8: the darker band still starts with a straight edge at x 1140 and runs along the middle of floor-5 to the fade."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review of map 99/1 (loop 3, r0), Castle Oztroja [S]

No new findings. F002 and F005 stay open, both low, for the editors. Nothing sends the map back.

What I am unsure of:

- **The two statues** (F002): this zone's data shows none at (930, 1056) and (1056, 1124), but the game may place them itself. Only a look in play settles it.
- **The darker band at the south passage** (F005): faint, still there. Why compose makes it is not known.
- **The sides past the passages** at G-7, J-8 and I-10 are dashed here, as F001 settled, and solid in the changed original. The two maps now differ in style there; an editor may want one style for both.
- **The fall from the trap room to the pit and the tunnel** is read from the trap door and the lid, not seen in play.
- **The seven stairs to 99/2 inside the hall**, listed in the brief, are not drawn, as the pictures show plain floor. Not confirmed in play.
""")
