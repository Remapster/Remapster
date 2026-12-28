import json
p='out/trim.json';d=json.load(open(p))
b=[[213,218,229,242.5],[207,245,229,292.5],[283,218,299,242.5]]
s=[{"source":"main","box":x,"h":[2.0,2.8]} for x in b]
d['trims'][0]['exclude']=s
t=d['trims'][1];t['target']=[dict(x,level=0) for x in s]
t['ops'][2]['names']=["rope01","rope02","rope03"]
json.dump(d,open(p,'w'),indent=1)
json.dump([
{"id":"crate-stacks","for":["cartographer","reviewer"],"text":"Three stacks of crates stand in the hold, tied down with ropes: two along the west side, one in the north-east corner. Nobody walks through them. The trim cabins shows them standing; under-crates shows the plain floor under them and is there only so that this floor shows. Take the look of the hold from cabins. The doors _1au, _1av, _1aw, _1ax and _1ay in brief.md are these stacks, not doors, and the 'floor behind a door' pieces in its warnings are the floor under them: no rooms and no openings there.","applies_to":{"box":[207,218,299,293]}},
{"id":"shelves","for":["cartographer","reviewer"],"text":"The two long objects on the east side of the hold are solid fittings (meshes tana001 and tana002), not rooms. The floor under them is not reached and stays covered.","applies_to":{"box":[283,245,306,293]}},
{"id":"ceilings","for":["reviewer"],"text":"Both trims remove everything above 4.8 yalms: the ceilings, their beams and the lintels. No floor people walk on lies there; what the data lists at 5.2 to 7.4 is the upper side of beams, lintels and wall tops. There is no game map to compare with."},
],open('out/handoff.json','w'),indent=1)
