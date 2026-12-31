import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"G-10":"two straight walls, thin stair lines across the climb, plain landing between the two flights",
"G-11":"the way fades out past the zone line, open, and the exit arrow starts at its end and points south"})
json.dump(d,open(p,'w'),indent=1)
