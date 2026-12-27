import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All sixteen lava pools now look alike: a wall line on the rim, the floor cut out and ochre lava inside. The three deep chasms stay brown. Every way, both passages and the three bridges are open; nothing needs a change."
d['new']=[]
d['changes']=[
{"id":"F002","status":"fixed","why":"all seven pools are drawn as closed lines on their rims (wall-34 to wall-40), without a mark; floor stays open past each, also between the two at the tunnel mouth in J-9"},
{"id":"F003","status":"fixed","why":"all seven are filled ochre up to their lines, and the rocks in the three rings are left free"},
{"id":"F004","status":"fixed","why":"the pit mark is off all nine outlines, their lines are as before, and only the six chasm outlines keep it"},
{"id":"F005","status":"fixed","why":"all nine are filled ochre up to their lines; the rock inside wall-33 stays floor, and nothing is drawn in the chasms"}]
json.dump(d,open(p,'w'),indent=1)
