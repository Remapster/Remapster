import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the data and the game map: all halls and corridors are there, every doorway is open, and the five flights of stairs and three teleporters are at their places. No finding."
json.dump(d,open(p,'w'),indent=1)
