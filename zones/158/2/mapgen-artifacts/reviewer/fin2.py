import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"I-9":"hall lobe whole; the drop in the south-east chamber joins wall and well, shadow on the low side; clean",
"J-9":"stairs up to 172, treads inside the wall; clean",
"I-10":"stairs start at y 1216 as in the data; clean",
"J-10":"stairs, wall and well round and closed; clean"})
d['summary']="The floor is laid and the walls are built with clean curves again, as on the maps above and below, and nothing was lost in the change: every way is open and all lines join. The step lines are right, as the flights have real steps. Two small blemishes are left, both for compose."
d['changes']=[
{"id":"F001","status":"withdrawn","why":"I was wrong to ask for natural ground on this map alone. W-02 names a tower as laid stone, and by F005 the maps above and below draw the same stone as laid floor with built walls (Z-01)."},
{"id":"F002","status":"open","why":"It is back: with built walls the free end of ledge-1 at (1197, 832) has its full width and a square end again. While the line was natural, compose tapered it, so the taper seems to be missing for built lines only."},
{"id":"F004","status":"open","why":"Still there: a pale strip 2 to 4 px wide with a stepped edge keeps its full tone along the lower half of ledge-2, while the way beside it fades out."},
{"id":"F005","status":"fixed","why":"All four floors are laid floor, all walls and ledges built lines with the clean curves of the game map; both wells keep their hole fill, and all corners and mouths are as before."},
{"id":"F006","status":"accepted","why":"The decorator is right, the lines stay. In 3D, looking uphill from (795, 1205), (1185, 835) and (1176, 1222), there are level treads with upright faces, and the north-east flight has a stepped side at the inner rim. The heights agree: every half degree along three quarter turns, at 30 and 48 px from the middle, they stay level for some degrees and then jump, 16 times in 4 yalm, so 0.25 yalm a step. The jumps skip whole units of the height map, which a smooth ramp would not. F-08 asks for lines on such stairs."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
