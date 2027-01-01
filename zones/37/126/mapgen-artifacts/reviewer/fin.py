import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean, symmetrical map. The west and east gates of the central hall are now shut as shut-gates asks, and every hall is still reached another way, the central hall by its two south doors. Nothing new; the low blemish F002 for compose is still there."
d['remarks']={"cartographer:shut-gates":"followed: wall-56 closes (770,974) to (770,994) and wall-57 closes (1278,974) to (1278,994), in line with the wall and as thick. The two south doors and G-11 stay open, the floor keeps its full strength on both sides."}
d['changes']=[{"id":"F002","status":"open","why":"Unchanged: ledge-5 to ledge-8 still narrow to a point at the ramps, while ledge-t07779 and ledge-tb8623 across from them end at full width. Low, for compose."}]
json.dump(d,open(p,'w'),indent=1)
