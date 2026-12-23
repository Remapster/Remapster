import json
p="out/review-delta.json"; d=json.load(open(p))
d["coverage"].update({
"G-7":"north-west room as on the game map, open to its passage at door _m75; clean",
"H-7":"trap room, trap floor mark and shrine sit on the texture; the lower corridor is dashed under the room and its closed north wall is right; label clear; hall and north-east room clean, open at _477, _47x and _m74",
"G-8":"west hall and south-west room match the game map, open at _m73; clean",
"H-8":"cross halls and south-east room match the game map, open at _m72; the small traced pillars are rightly left out; clean"})
json.dump(d,open(p,"w"),indent=1)
