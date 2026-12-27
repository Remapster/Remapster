import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The whole grotto is there, with every way open, all seven doors and both exits, and it reads as drawn by hand. One drop has no line: the edge of the raised stage in the north-west plank chamber. Compose also adds one stair line too many in each of the two climbing tunnels."
json.dump(d,open(p,'w'),indent=1)
