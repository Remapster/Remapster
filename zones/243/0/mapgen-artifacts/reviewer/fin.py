import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both ways into Dynamis now have their names, small and pale, each with a leader that ends beside its marker; the letters keep clear of every line. Every way, stair and exit is open and the rest reads as on the game map. Nothing is left for a role; three small blemishes stay open for compose."
d['remarks']={"decorator:dynamis-name":"followed"}
d['new']=[]
d['changes']=[
{"id":"F014","status":"open","why":"Unchanged: the arrow's tip at about y 1424 still all but touches the upper edge of wall-16 (y 1426). It is for compose, so no role can fix it."},
{"id":"F015","status":"open","why":"Unchanged: wall-t234f1 at (855, 1066), wall-t6ae7c at (886, 1085) and wall-tb0e7e at (1165, 1098) still end square at full width. It is for compose; if stairs beside a wall count as an opening (W-10), it can be accepted."},
{"id":"F016","status":"open","why":"Unchanged: the end of the oval's walk east of the hall's south bar is shaded, the same end in the west has only a trace. It is for compose."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
