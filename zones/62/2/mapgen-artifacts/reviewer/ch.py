import json
p='out/review-delta.json';d=json.load(open(p))
w={"F001":"a natural ledge stands on each side of the platform, from the pool to the hall's wall, and the ramp from the north is open",
"F002":"both pools are drawn as pits and join the wall; the way between them is open",
"F003":"floor-5 runs straight south from the exit and fades at about y 870, open",
"F004":"the arrow starts at the road's end, points south and ends clear of the lower cave; the name stands beside it, clear of all lines",
"F005":"the west side is there, dashed, from the corridor's wall to wall-19",
"F006":"the two short pieces stand at x 1472 and leave the door's width open",
"F007":"pool and wall share one line, no floor between them",
"F008":"floor shows all round the ring; a dot in place of the inner circle still reads as the cauldron"}
d["changes"]=[{"id":k,"status":"fixed","why":v} for k,v in w.items()]+[{"id":"F009","status":"open","why":"the darker patch at the pit in K-9 and the wedge in F-7/a1 are still there; nothing of compose changed"}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
