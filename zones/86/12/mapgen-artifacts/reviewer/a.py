import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The tunnels have the shape of the data and the composition of the game map. All ways are open, both 9 yalm cliffs have their ledge and red arrow, and all six passages run on and fade. No findings."
d['coverage'].update({
"G-9":"the passage at (864,1088) is open and fades south, the walls of the tunnel to H-9 follow the rock; clean",
"H-9":"the crossing is open on all sides, boulders in the floor are rightly not outlined, the arrow's head ends on clear floor; clean",
"G-10":"the winding tunnel to the passage at (896,1312) has both walls, the south one too, which the traced lines lacked; the pool bed at (920,1300) stays open; clean",
"H-10":"the passages at (992,1280) and (1056,1216) are open and fade out; clean"})
json.dump(d,open(p,'w'),indent=1)
