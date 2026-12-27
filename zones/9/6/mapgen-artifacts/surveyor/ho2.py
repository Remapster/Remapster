import json
C=["cartographer"];A=["cartographer","reviewer"];D=["cartographer","decorator","reviewer"]
def n(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
n("lift-shaft",D,"Replaces the older note lift-disc, which asked for a full round floor: do not follow that one. The circle about (256,256), radius about 14, is the shaft of lift @093. The only floor the pictures show in it is the balcony along the south wall, about (246,266) to (267,266), with its way to the south room; on its north side is a parapet, then the drop. F003 settled it so: balcony as floor, the rest open. The walkable data also has a patch at -16.8 in the southern part of the circle, x 241 to 271, y 257 to 266. No geometry lies there, even untrimmed, so no trim can show it; it may be the lift's platform. The game map fills the whole circle. The style guide says a lift is a plain platform with the label \"Elevator\": whether that asks for more here than F003 left is for the reviewer. The wall line at (259..271, 258..266) follows the edge of that data patch and is no wall.",[241,241,271,271]),
n("east-stairs",A,"The staircase of the east hall climbs from the hall floor (-16) at (282,256) west to a landing (-12), then north and east along the walls to about (283,244), towards map 9/5. It has steps, and stands over the hall floor: halls shows the staircase, under-stairs the same storey without it. The game map draws the hall without a staircase.",[273,241,287,271]),
n("under-stairs-trim",C,"under-stairs differs from halls only in the east hall. Everything else on it is the same floor again. Its wall lines are worth a look all the same: the preview shows some there that halls lacks, such as the south side of the way to Beaucedine Glacier (y 291, x 277 to 307), the west side of the east hall and the north-west passage from y 212 to 235.",[273,241,287,271]),
n("open-pits",D,"Four pits, seen in 3D: in the north hall (246..266, 229..238), in the west hall (230..238, 246..267), in the north room at (262..266, 210..218) and in the west room at (210..218, 261..266). Each is open down to a floor of the map below. The floor of this map ends at them with a low parapet. The thin lines and half circles beyond are the far walls and pillars, cut low. The two trims remove the ceiling slabs over them (el_ten00, el_ten00j): no floor of this map is under those.",[209,209,271,271]),
n("floor-hole",D,"The small square in the floor of the south-east room at (264,296) is a real hole with a raised stone rim, open to a floor of the map below. The marker drop_l stands on it. The game map does not draw it.",[262,294,266,298]),
n("trap-floor",C,"The door _i9x of the brief lies flat in the floor of the west room, a strip about x 219 to 222, y 258 to 270. It is walked on at -16 and shows as floor in both trims: plain floor, no pit.",[218,257,223,271]),
n("stepped-passages",C,"The wall lines have gaps along the two stepped passages: the way to Beaucedine Glacier (x 307 to 349, y 285 and 291, then south at x 349 and 355 to y 304) and the north-west passage (x 213 and 219, y 226 to 238). The edge of the floor is straight on both sides there: take the walls from it. No tracing setting that was tried closed the gaps. The line across the north-west passage at x 224, y 212 to 219, is where the data was cut, no wall: the passage to 9/5 is open there.",[213,213,356,305])
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Pso'Xja 9/6, surveyor, r0 of the regeneration

## Result
`trim.json` is unchanged. The ticket is about how the map is drawn, and both trims still show what the style guide asks for. What changed is `handoff.json`.

## Trims
- `halls`: the whole storey. Cut 2 yalms over the floor, the ceiling slabs over the pits dropped by name, the staircase of the east hall kept.
- `under-stairs`: the same storey without that staircase, because hall floor goes on under its landing and upper flight.

Cover: passed. halls 99.3%, under-stairs 99.4%, all floor 99.2%. "Floor no picture shows" lists one patch, 176 square map units in the lift shaft: there is no geometry there even untrimmed.

I looked at both trims, at the wall lines of both, and in 3D at the shaft, the four pits, the floor hole and the staircase.

## Handoff
- `lift-shaft` replaces `lift-disc`. The old note asked for a full round floor; finding F003 settled the shaft as open, with floor on the balcony only.
- `open-pits` and `floor-hole` now give each place and say that they are open to the map below.
- `trap-floor` is new: the door _i9x is a strip of plain floor.
- `under-stairs-trim` and `stepped-passages` now say which wall lines only `under-stairs` has, and that the line across the end of the north-west passage is no wall. `east-stairs` holds as before.

## Remarks and findings
No feedback, and no open finding for the surveyor.

## Unsure
- The lift. The data has a patch of floor at -16.8 in the shaft and the game map fills the circle, while F003 left it open. The style guide calls a lift a plain platform with the label "Elevator". The reviewer should decide.
- Wall lines are still missing along the stepped passages. Tried this time on `halls`: cliff_drop_yalm 2 (no change), city_shortest_line_yalm 2 (20 more lines, 17 more short pieces), city-wall-tracer alone (less line in all). I judged these by the printed counts, not by their pictures. None was saved. The earlier run tried reach_yalm, waist_yalm and gap_yalm without effect; I did not repeat those.
- The style guide pages in this folder do not include the one on walls, so I could not check the pits and the hole against its rules W-11 and W-12.
""")
