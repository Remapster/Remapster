import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The outer walls of the low terrace are pale, as the ticket asks; the ledge, the hall's walls, the columns and the floor keep their strength, and no arrow came back. Ways, doorways, stairs and the exit's name are clear. Nothing for a role to fix; one low blemish at the two joints goes to compose."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['coverage']['G-9']="only paper; the south tip of the terrace ends just above it, in G-8"
d['coverage']['G-8']+="; at its two joints with the hall a dark stub under 2 px shows on the pale line (raised for compose)"
d['new']=[{"role":"compose","cell":"G-8/d4","box":[959,969,965,1079],"ids":["wall-1","wall-tfc815","wall-t70d6d"],"severity":"low","category":"design","title":"A dark stub at each end of the pale terrace wall","text":"Where wall-1 (pale) meets the hall's corner at (964, 971) and (964, 1077), the last piece of it, from about x 960.8 to the hall's wall at 962.5, has full strength. In map.svg the corner pieces that compose adds to wall-tfc815 and wall-t70d6d run 3.2 px west along the pale line. Close up it reads as a small dark tooth; at normal size it hardly shows. drawing.svg is right: the lines meet on one point. Right: no full-strength corner piece along a line with data-unreached, so that the pale line runs up to the hall's wall."}]
d['changes']=[
{"id":"F004","status":"fixed","why":"Akaden decided it on 2026-12-31 (ticket-2026-12-31): wall-1 is pale now, and the ledge, the hall's walls and the columns are not"},
{"id":"F005","status":"open","why":"the brief still has teleporter_c at (980, 988), while the platform is drawn at (982, 1066); a question for the editors, nothing for a role"}]
json.dump(d,open(p,'w'),indent=1)
