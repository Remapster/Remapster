import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the game map closely and nothing closes a way. The coast is redrawn with natural bays, the two bridges sit on their planks and the ponds are joined by their line. What is left is for compose: the northern road is hard to see, and a few small pale patches show."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The coast now bends along the game map's bays and points with short strokes, the water follows it everywhere, and the beach shore is one line of one kind from wall-7 to wall-9."},
{"id":"F002","status":"fixed","why":"The sides of the north bridge lie at y 616 and 622 and those of the middle bridge at y 1064 and 1070, on their planks; the road meets their middle and the kink in the bank is gone."},
{"id":"F003","status":"fixed","why":"wall-42 runs in one light line from the north pond to the south pond along the game map's line."},
{"id":"F004","status":"open","why":"Nothing changed here: road.north-west2 is still hardly lighter than the high ground round it, while the southern roads read well. For compose and the editors."},
{"id":"F005","status":"open","why":"The pale patches in I-7, J-7 and J-8 still show with hard edges, and so does the straight edge of floor-27 in F-10. For compose and the editors."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
