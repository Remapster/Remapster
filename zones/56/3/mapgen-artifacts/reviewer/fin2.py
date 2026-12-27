import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All seven open findings are put right. The hall floors are now a step darker than the terraces, all eight basins hold water, the two inner doors are drawn as doorways, and the north terrace of the east hall has its arrow. Every passage is open, no wall closes a way, and nothing new is wrong."
d["remarks"]={}; d["new"]=[]
w={"F001":"Seen on the whole map and close up: both hall floors are a visible step darker than the terraces, and the step lies on the cliffs. The small lighter patches at the outer walls are too faint to disturb.",
"F002":"The laid floor of all four decks runs over the flight to its foot, and no tone edge is left at the top step.",
"F003":"The deck's line is pale, and the room's own wall beside it keeps its full strength.",
"F004":"No outline has data-pit any more, the brown fill is gone, and the lines are whole.",
"F005":"All eight basins have the pond colour right up to their line, with no strip of floor between and none on the terraces or bridges.",
"F006":"The arrow starts on the north terrace, crosses its west ledge and ends on the hall floor. It lies on neither the rock nor the wall, only its light border reaches them.",
"F007":"Both doorways have a short built wall from each side that joins the tunnel wall, and the way between them is open."}
d["changes"]=[{"id":k,"status":"fixed","why":v} for k,v in w.items()]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
