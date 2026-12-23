import json
c={
"F-7":"west corridor unchanged, walls straight and unbroken; narrow door at x 832 open",
"G-7":"unchanged: way to the west lift open, Lift label tight but clear",
"H-7":"unchanged: platforms, lifts and pit edges have their lines; the flagged small drops are pier bases and posts",
"I-7":"unchanged: way to the east lift open, Lift label clear",
"J-7":"unchanged: east corridor's walls run straight",
"F-8":"unchanged: two corridors with a wall each, crossing dashed; lint's gap at (717, 960) and the loose end beside it are the open cut end",
"G-8":"the west stair now reaches its landing in the south corner, which is right; the turn east stops bare at x 961 (F001)",
"H-8":"the walk along the south wall is missing between x 961 and 1087: pit is drawn there instead (F001)",
"I-8":"the east stair reaches its landing, which is right; the turn west stops bare at x 1087 (F001)",
"J-8":"unchanged: corner joins, west end open and faded"}
why=("Better, but still open. The landings and the turns are right, and I accept that a fade does not work here. "
"But the walk now stops bare against the pit at x 961 and x 1087, so it still looks like a way down into it. "
"The whole-zone view shows no end there: from both turns stairs climb to one landing in the middle, at -32, which runs unbroken along the south wall over the pit, with a parapet on its north side. "
"Two passages lead south from it to map 9/14; the brief lists them at (992, 1082) and (1057, 1081), 11.5 yalm (37 px) wide. "
"What right looks like: draw the whole walk as you drew the landings, as floor-L1 and not as context, from x 902 to 1146 between y 1050 and y 1082. floor-14 and floor-15 then become part of it, and floor-10 ends at y 1050 all the way across. "
"Join the ends of ledge-te8450 and ledge-t4c8bd along y 1050, so that the parapet runs from x 933 to x 1115. No floor then ends over the pit and nothing there needs a fade. "
"Open wall-t5a8ce at the two passages, about x 974 to 1010 and x 1039 to 1075, and draw a short way south of each as context with its far end open, as at the west and east corridors. "
"If those two short ways make the south wall fade, leave them out and keep only the two openings, and say so in the handoff. In G-8, H-8 and I-8.")
json.dump({"format":"remapster-review-delta/1","summary":"The hall's side stairs now reach their landings and the rest of the map is unchanged and clean. The walk they lead to still breaks off over the pit on both sides, where in truth it runs on along the whole south wall and out to map 9/14.","notes":{},"coverage":c,"new":[],"changes":[{"id":"F001","status":"open","why":why}]},open('out/review-delta.json','w'),indent=1)
