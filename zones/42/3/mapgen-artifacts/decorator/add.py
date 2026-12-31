import json
p='out/handoff.json'
d=json.load(open(p))
d.append({"id":"ramp-planks-no-stairs","for":["reviewer"],"applies_to":{"box":[959,1000,982,1036]},
"text":"The lines across the west ramp in the texture are the boards of a sloping plank bridge, not steps: in 3D it is flat, and the floor rises evenly from about 14.9 yalm at y 1006 to 17.8 at y 1034. A ramp gets no stair lines (F-08), and the ramp is not in the brief's table."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
