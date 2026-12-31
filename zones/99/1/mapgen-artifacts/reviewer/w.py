import json
d={"format":"remapster-review-delta/1",
"summary":"The map follows its original and shows what this zone has otherwise: the open middle arch, the hall without the gone pillars, the gate, the fire stand, and the pit and tunnel under the trap room. The ways past G-7, J-8 and I-10 have solid sides that fade, as E-02 now asks. No new findings; only the faint tone band for compose stays open.",
"remarks":{
"cartographer:middle-arch-open":"followed: no line crosses the arch, ledge-1 is gone, and the two wall bumps at (918, 1032) and (918, 1079) stand",
"decorator:hall-no-statue":"followed: both shapes at (930, 1056) are gone, plain floor, nothing in their place",
"decorator:round-room-fire-stand":"followed: one plain circle fire-stand at (1056, 1120), radius 5, paper fill, no dot and no label; the statue shapes are gone",
"reviewer:no-statues-here":"followed: neither statue is drawn, and I raise nothing about them, the unlabelled circle or the small fire stands and banners"},
"coverage":{
"S1":"gate wall-t5a587 and wall-t7d070 stand where the height map has the gate, with an opening between them; the exit way is open, solid and fades; the new torches and wall pieces are too small to draw",
"S2":"north-west corridor closed all round, its ways into the hall open; clean",
"S3":"middle arch open, no ledge or statue; gone pillars are plain floor in texture and heights too; the two rocks stand; tall posts near (947, 1072) are thin fire stands in 3D, too small for a line",
"S4":"corridor to 99/6 open, sides past G-7 solid and fading; clean but for a very faint tone step at x 898, noted under F005",
"S5":"hall outline and its openings are right; fire-stand is a plain circle in the round room, as the remark asks; no statue",
"S6":"trap room solid, pit and tunnel end dashed under it, tunnel a covered way with its stairs; trap door and lid are plain floor (R-07); door _2ry is the small object in the fire stand",
"S7":"sides past J-8 solid and fading, stairs east in place, door _2r0 open into the trap room; clean",
"S8":"south-west corridor closed all round, its ways into the hall open; clean",
"S9":"south corridor and the way to the small chamber join without gaps; clean",
"S10":"sides past I-10 solid and fading, short of the tunnel; tunnel dashed as a covered way and fading at I-11; the darker band of F005 is still there",
"whole":"same plan as the original but for the listed places; walkable floor holds nothing the map lacks except the bend beyond the exit, which the original leaves out too; the exit arrow points west to its name"},
"new":[],
"changes":[
{"id":"F002","status":"fixed","why":"Settled by the remarks hall-no-statue and round-room-fire-stand: neither statue stands in this zone. All statue shapes are gone, and the plain circle fire-stand is at (1056, 1120)."},
{"id":"F005","status":"open","why":"Looked at again at zoom 8: on floor-5 the darker band still begins with a straight edge at x 1140 and runs along the middle to the fade. The ways past G-7 and J-8 have a much fainter, even step in tone, at about x 898 and x 1278. For compose; low."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review of map 99/1 (loop 4, r0), Castle Oztroja [S]

No new findings. F002 (the statues) is fixed. F005, low, stays open for compose. Nothing sends the map back.

The ticket's reason is met: the sides of the ways past G-7, J-8 and I-10 are solid and fade out. The tunnel at I-11 stays dashed, as it is a covered way (E-08, F003). All four changed remarks are followed.

## Routes

- Exit to Meriphataud Mountains [S] to the great hall, F-8, G-8: through the gate's opening and the open middle arch; clear.
- West corridor to the hall by its other openings, G-7, G-8, G-9: all open; clear.
- Hall to the passage to 99/6, H-8, H-7, G-7: open to the fade; clear.
- Hall to the small round room, H-8, H-9: open; the circle is the fire stand, unlabelled as the remark asks.
- Hall to the trap room and the passage to 99/2, H-8, I-8, J-8: open through door _2r0 and up the stairs; clear.
- Hall to the passage to 99/5, H-9, H-10, I-10: open; F005 lies on its last piece.
- Hall by the south chamber to the trap room, H-9, I-9, I-8: open; clear.
- Trap room to the tunnel and 99/5, I-8 to I-11: only by the trap door and the lid, which the map does not mark (R-07). The dashes show that the tunnel lies below.

## What I am unsure of

- **The darker band at the south passage** (F005): its cause in compose is not known. The other two hall passages have a much fainter step in tone.
- **The fall from the trap room to the pit and the tunnel** is read from the trap door and the lid, not seen in play.
- **The seven stairs to 99/2 inside the hall**, listed in the brief, are not drawn, as the pictures show plain floor. Not confirmed in play.
- **The roof at J-8**: my one 3D view there did not settle what lies over the way. The solid sides rest on E-02 and the cartographer's handoff.
""")
