import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"G-8":"west tunnel's two short arms end closed in rock, as on the game map (handoff west-tunnel-dead-ends)",
"F-9":"west passage to 93/13 open, both sides fade out",
"G-9":"long widening of the west tunnel has both walls whole, no stray lines, door _kll open"})
json.dump(d,open(p,'w'),indent=1)
