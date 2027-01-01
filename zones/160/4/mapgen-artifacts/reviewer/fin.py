import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The pond in the south-west of the chamber is there: cut out of the floor along the edge in the floor data and filled right up to its line. All four ways out and the tunnel are open and easy to follow. One small blemish for compose is left at the east gate."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"open","why":"floor-5 still shows a small darker corner outside the rounded wall at (1289,1198) and (1289,1233)"},
{"id":"F002","status":"fixed","why":"at zoom 10 to 14 no darker line crosses the floor any more at y 1024, y 1280 or x 1280; only the soft edge along the walls shifts by a hair there"},
{"id":"F003","status":"fixed","why":"the darker shade now begins along an edge that runs across the way, from wall to wall, at about (1065,994) to (1083,979); the lengthwise patch is gone"}]
json.dump(d,open(p,"w"),indent=1)
