import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"G-8":"west corridor straight to the blue wave at x 928, turned, wall to wall; floor and walls fade out behind it, no rooms or loop left",
"G-9":"the way turns south between two straight walls, corners join, floor even",
"H-9":"two south rooms with walls that join, doorway at (1030,1184) narrow as remark narrow-doorways asks and open, hall mouth and west mouth open"})
json.dump(d,open(p,'w'),indent=1)
