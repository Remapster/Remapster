import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both findings of the zone review are fixed: the passage north has its arrow, and the halls of the Rhinostery have cut corners as on the game map. Nothing new was found in the changed cells and those next to them."
d["changes"]=[
{"id":"F004","status":"fixed","why":"one arrow points north from (1074, 672) to (1074, 590), just past the faded end of the way, with no name or number; it touches no line"},
{"id":"F005","status":"fixed","why":"both halls end in cut corners as the game map draws them; place, size, corridor and stairs' edge are as before, and the outline is closed"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
