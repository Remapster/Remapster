import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cartographer's changes are all right: the way round the rock in L-7 is open to the eye, the hollow in J-10 has its ledge all round, and the other ledges follow their drops. One way of the same kind, behind the northern rock in G-5, still looks closed; it was so in r0 and I missed it. Otherwise only the straight darker edges of the beaches are left, for compose."
d['remarks']={}
d['changes']=[
 {"id":"F001","status":"fixed","why":"The lines are now 6.7 px apart at the narrowest place and a strip of floor about 3 px wide shows between the inks, also at zoom 3."},
 {"id":"F002","status":"fixed","why":"ledge-t5e85b runs round the south end of the hollow and up to (1295,1242), on the break in the walkable floor."},
 {"id":"F003","status":"fixed","why":"All six ledges follow their drops to the end, wall-112 included; ledge-t9cd6a and ledge-t0a547, which the cartographer found besides, are right too. The breaks still without a line are short ones, stubs, rocks and the ridges."},
 {"id":"F004","status":"fixed","why":"The coast runs on and fades at (1346,1625), clear of the exit name; the rest would run through the name."},
 {"id":"F005","status":"open","why":"Nothing changed here: the straight darker edges at y 640, 768, 832 and 928 still show. It is for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']),len(d['new']))
