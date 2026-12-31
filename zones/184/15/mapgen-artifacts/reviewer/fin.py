import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The west door at J-8 is now an exit to Upper Delkfutt's Tower: an open doorway, a short way that fades out, an arrow and the name. The corridor and the spiral stairs behind it are gone without a trace. The rest of the basement stands as before, every way is open, and nothing is left to fix."
d['remarks']={"cartographer:west-door-exit":"followed","decorator:exit-upper-delkfutts":"followed","decorator:west-stairs-steps-out":"followed"}
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"None of the three ends is left: the west end of the corridor went out with the part behind the gate _543, and wall-tb78a3 at the spiral stairs with the remark west-door-exit. The wall ends that remain are door jambs, which keep their full width (W-10), or fade out past an exit or passage."},
{"id":"F005","status":"fixed","why":"stair-h8-33 and the dashed wall-17 are both gone from the map, with all of the spiral stairs, as the remarks west-stairs-steps-out and west-door-exit ask."}]
json.dump(d,open(p,'w'),indent=1)
