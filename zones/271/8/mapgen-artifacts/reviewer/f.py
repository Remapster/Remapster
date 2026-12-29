import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="A small cave of two chambers, three caverns and their tunnels. The walls follow the edge of the data, all six passages and the inner door are open, and the shape agrees with the game map. No faults found."
json.dump(d,open(p,'w'),indent=1)
