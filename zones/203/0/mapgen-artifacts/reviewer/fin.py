import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The map is clean: one cave way from the exit to Fei'Yin, round the north-west bend, into the round arena with its ten or so half-round pillars and the carved stone. Every wall follows the foot of the rock in the height map, the gaps in the traced lines are closed where the rock stands, and the exit is open and named. No findings."
json.dump(d,open(p,'w'),indent=1)
