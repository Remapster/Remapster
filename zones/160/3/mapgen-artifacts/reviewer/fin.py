import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"F-9":"the ruin shows as five separate stones on plain floor, each on its spot in the heights; wall-3 and its hole are gone, no patch of another tone",
"G-9":"unchanged: ledge joins both walls, the arrow lies clear in the hall",
"H-9":"unchanged: north wall of the low way unbroken",
"G-10":"unchanged: south wall passes the corner without a gap"})
d['changes']=[
{"id":"F001","status":"fixed","why":"stone-m1 to stone-m5 and stone-m4-top are drawn, paper inside, at the asked positions and within about 2 px of the stones in the height map. That sizes and line class match 160/2 is not checked: its drawing is not in this folder."},
{"id":"F002","status":"fixed","why":"wall-3 is gone and floor-1 runs on under all five stones, with no hole and no leftover edge or shadow."},
{"id":"F003","status":"fixed","why":"lantern-1 and lantern-2 stand at (906, 949) and (906, 971) as circles of radius 3 with rm-f-paper rm-s-decoration, as asked, clear of the walls and of the way to the grate."}]
d['summary']="The ruin in the low hall now shows as five stones on plain floor and the two lanterns stand at the grate, so all three open findings are fixed. The walls, the five ways to the other maps and the two ledges are as before. No new findings."
json.dump(d,open(p,'w'),indent=1)
