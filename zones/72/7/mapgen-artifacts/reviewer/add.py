import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({
"I-7":"unchanged: the way past the exit fades out west, its doorway is open at its true width, so reach's exit z208 is fine",
"H-8":"the arrow's tail starts on the hall, just clear of the east wall; the south platform is a square and a ring without water. Door _205 is open (listed only as 'no line'); the unlined drops are the platform's posts and columns at the wall",
"I-8":"unchanged: corridor, doorways and stairs are open and clear",
"G-9":"bare paper, unchanged; the hall ends just above"})
json.dump(d,open(p,'w'),indent=1)
