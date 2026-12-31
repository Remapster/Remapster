import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The two shaft chambers are now right: people can walk on beside the rails onto the shoulders, and the pit begins at the real brink. Walls join and every way is open. Only a low blemish for compose is left, the ledge ends at the ramps of the corner halls."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"In both chambers the corridor is open at y 1460 beside the rails, the shoulders are floor, and the pit's line follows the brink of the height map. The far slopes are floor with pale outer walls. That is right: the lamp arms leave about 1 yalm of room and no other way is known. The reach data's single patches there have no link to the corridor."},
{"id":"F002","status":"open","why":"Unchanged: ledge-5 still narrows to a point at the ramp, while ledge-t07779 across from it ends at full width. No role can change it; it is for compose."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Review r0, map 37/126 (Temenos)\n\nOne medium finding for the cartographer (the pits cover sloping floor beside the rails) and one low one for compose (ledge ends).","# Review r1, map 37/126 (Temenos)\n\nF001 (the pits covered sloping floor) is fixed. F002 (ledge ends, low, for compose) stays open. Nothing new.")
r=r.replace("clear. Raised: the corridor looks shut beside the rails, though its floor slopes on there.","clear. Walked again in r1: the way between the rails leads to the disc, and beside the rails the floor goes on to a shoulder that ends at a lamp arm.")
r=r.replace("the same, the same finding.","the same, walked again in r1.")
r=r.replace("- drops: all 16 are inside the two shaft chambers and belong to the finding there.","- drops: none left without a line since r1.\n- reach: the eight small islands are the far slopes of the two shaft chambers, with pale walls; meant.")
r=r.replace("The reach data says yes, the 3D view looks shut.","The reach data has single patches there as reached, but the arms leave only about 1 yalm of room. They are drawn as out of reach; a try in the game would settle it.")
open('out/report.md','w').write(r)
