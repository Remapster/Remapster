import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the style guide of today and matches the data and the game map: built walls join, the pool is pond green with a thin edge, stairs are thin and faint, and both passages run on and fade out. No fault found. There is no hole, pit, exit or label to draw here."
d['coverage'].update({
 "H-10":"way from the hall, wide passage and the first two flights of stairs: all open, walls join, the landing between the flights is plain",
 "I-10":"wide passage with its cut corner and the small jog at its south end, as on the game map; walls join",
 "H-11":"stairs down to the corner landing and on to the west are clear; the way past the data's edge has both sides and fades out"})
d['changes']=[{"id":"F001","status":"fixed","why":"Both ends (F-9 and H-11) now have wall lines on each side of the floor beyond the data, and lines and floor fade out together, open at the end."}]
json.dump(d,open(p,'w'),indent=1)
