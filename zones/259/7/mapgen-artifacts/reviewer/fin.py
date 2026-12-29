import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map follows the data and the game map closely: every way and all three passages are open, the walls join, and the basins are water as on the game map. Nothing was found that a role must change."
json.dump(d,open(p,'w'),indent=1)
print(len(d["coverage"]))
