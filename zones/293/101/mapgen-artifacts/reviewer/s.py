import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="One round arena with a closed rim, 16 column bases and two short ways north and south that end at a broken edge. Shapes and positions match the data, all lines join, and the map reads at once. No findings."
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),d['new'],d['changes'],d['remarks'])
