import json
d=json.load(open('out/trim.json'));t=d['trims'][0]
t['ops']+=[
 {"op":"notfloor","box":[198,216,283,306],"h":[7.5,25],"why":"tops of cornices, wall mouldings and arches 8 to 16 yalms up the walls; no stairs lead there"},
 {"op":"notfloor","box":[262,185,280,204],"h":[25,70],"why":"domes of the towers seen through the arches, outside the ruins; nobody gets there"},
 {"op":"drop","box":[262,185,280,204],"h":[-60,75],"why":"the same tower: only a view, not on the game map"}]
json.dump(d,open('out/trim.json','w'),indent=1)
