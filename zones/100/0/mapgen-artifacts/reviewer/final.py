import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket is settled: the three arches stay, as the data lets people walk onto each ridge from the ground, the south one only just. The rest of the map is sound: exits open, cliffs joined, names clear, the south closed as the editors asked. Only square ends on three short walls are left, which are for compose."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F009","status":"fixed","why":"Both ruined walls are drawn as built walls on their stone: wall-t6740a at (1085,1305) to (1093,1321), wall-tafe08 at (1159,1280) to (1175,1272). tree.31 is moved clear of them."},
{"id":"F003","status":"open","why":"Better, not done: wall-t51787, wall-tf0c71, wall-tcf844, wall-t98438 and wall-t79437 now taper at both ends. Still square are wall-te13a6 at its east end, wall-tb4c9e at its south end and the new wall-t6740a at its east end. It is for compose."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
