import json,pathlib
p=pathlib.Path("out/review-delta.json"); d=json.loads(p.read_text())
d["summary"]="One closed square hall, drawn true to the data: the rim is joined all round, the three door recesses end at their doors, and the floor is plain and even. The only thing to change is the sealed recess behind the south wall, which an arena does not need."
d["new"]=[{"role":"cartographer","cell":"H-12/b1","box":[970,1482,1078,1533],"ids":["south-recess","floor-2","wall-t7a26d","wall-1"],
"severity":"low","category":"design","title":"The sealed recess behind the south wall is drawn",
"text":"Below the south wall stands a small pale box (973 to 1075, 1485 to 1530). In the 3D view from the hall there is only a solid wall with a half column there, so a player never sees or enters it; on the map it looks like a fourth door place that has been shut. T-06 says a single arena shows the arena, its rim and the scenery of the game map, and the battlefield page counts before F-03. Right is the hall alone: take out the group south-recess with floor-2, wall-t7a26d and wall-1. The rim wall-tce349 stays as it is and is closed without them; the middle half column then looks like the other two of the south wall."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
