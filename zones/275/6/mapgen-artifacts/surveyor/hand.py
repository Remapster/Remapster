import json
C,R="cartographer","reviewer"
h=[
{"id":"closed-doorways","for":[C,R],"text":"Three round halls have an open doorway to another map which the game map and the wall lines both show as closed wall: north side of the hall at 192,256 (to 275/9), west side of the hall at 240,192 (to 275/9), east side of the hall at 272,192 (to 275/0). In 3D each is an open arch with a corridor behind it. brief.md lists them as passages, so the wall should be open there. The data does not tell whether the event keeps these doors shut.","applies_to":{"box":[184,184,281,263]}},
{"id":"west-corridor-end","for":[C],"text":"The corridor ends at u 166 because the data is cut there: it is the passage to 275/8 (door _pm1), not a wall. The game map draws a closing line there.","applies_to":{"box":[164,300,172,308]}},
{"id":"great-hall-plinths","for":[C,R],"text":"Eight narrow strips stick out of the corners of the great hall, in the picture and in some wall lines. They are ends of wall plinths behind the walls: nobody gets there and the game map does not draw them. They are marked as not floor, but still stand in the picture. Do not draw them as floor or walls.","applies_to":{"box":[265,265,318,318]}},
{"id":"great-hall-bank","for":[C,R],"text":"The north-west corner of the great hall lies 10 yalms lower (180) than the rest (190). Between them runs an L-shaped bank, from u 288.7 to about 291 and from v 288.7 to about 291, at about 45 degrees. The data counts it as walkable, and no stairs were seen. The long L-shaped line in the preview (near u 286, v 287) follows a step of about 0.4 yalms in the lower floor, not a wall; the short strokes beside it are ornaments on the bank. The game map draws none of this.","applies_to":{"box":[270,269,293,293]}},
{"id":"roots","for":[C,R],"text":"In the middle of two round halls roots break through the floor and rise to the ceiling, with rubble and tilted slabs round a small pit about 4 yalms deep. The trim cuts the roots 3 yalms over the floor; the black spot in the picture is the pit. The game map does not draw it.","applies_to":{"box":[221,254,227,260]}},
{"id":"roots-north","for":[C,R],"text":"The same roots and pit as in item roots, in the hall at 240,192.","applies_to":{"box":[237,190,243,196]}},
{"id":"door-jambs","for":[C],"text":"The short strokes at the doorways of the round halls are door jambs. The gaps between hall and corridor lines are only the thickness of the door: the way runs through.","applies_to":{"box":[184,184,328,328]}},
{"id":"walls-over-doors","for":[C,R],"text":"P1 and P2 in brief.md (height 216) are no bridges: they are flat tops over the north and west doors of the great hall, 26 yalms up, with nothing drawn there. P63 and P64 are the top ends of the roots at the ceiling. The other upper pieces are door heads, lamps, wall brackets and wall ornaments, except P113 and P114, the broken floor round the roots, which is floor. Draw nothing else on floor-L1 or floor-L2.","applies_to":{"box":[184,184,328,328]}},
{"id":"removed-shapes","for":[R],"text":"The trim removes ceilings, door heads, lamps, wall brackets and the upper roots. The game map draws none of them."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 275/6, Outer Ra'Kaznar [U1], round r0

## Trims

One trim, `halls`. No walkable floor lies over another here, so one picture shows it all: the round halls, the corridors and the great hall. The cover passes: 99.4% of the target and 98.5% of the whole floor are visible.

- `cut` 3 yalms over the floor: ceilings, door heads, upper roots.
- `drop` of the wall brackets (`me1_enter02`), which hid the edges of the halls.
- `notfloor`: door heads, lamps, brackets and wall ornaments; the wall tops over two doors; the root ends at the ceiling; plinth ends behind the walls of the great hall. Without these the cover failed (whole floor 90.1%).

The cover still lists two places under "Floor no picture shows" (P1 and P2 in the brief). They are the flat tops over two doors of the great hall, 26 yalms up. Nothing is drawn there.

The wall lines were previewed with the default settings and need no change.

## Remarks and findings

None this round.

## Unsure

- Three doorways to 275/0 and 275/9 are open in the data, but closed on the game map. I advise openings (handoff `closed-doorways`).
- The bank between the low corner and the rest of the great hall is about 45 degrees. The data says it is walkable; I could not confirm that people walk it in the game (handoff `great-hall-bank`).
- The plinth ends are taken as unreachable from the 3D views and their place behind the walls (handoff `great-hall-plinths`).
""")
