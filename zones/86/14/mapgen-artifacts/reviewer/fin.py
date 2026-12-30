import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The two red arrows are gone as the editor asked, and both ledges run whole from wall to wall. Walls, passages, stairs and ponds are clean and agree with the game map. The small jag in H-7 is the only blemish left."
d['remarks']={"decorator:no-drop-arrows":"followed"}
json.dump(d,open(p,'w'),indent=1)
