import json
p='out/review-delta.json'
d=json.load(open(p))
d['coverage'].update({
"G-8":"The passage to 86/9 at (928,1024) is open and fades out. Clean.",
"H-8":"The way past the data's shallow pool is open, as on the game map, and so is the way at door _2ep. Clean.",
"G-9":"The passage to 86/9 at (896,1184) is open and fades out. Clean.",
"H-9":"The red arrow is gone and nothing took its place; ledge-1 stays, meets the wall at both ends and has its shadow on the low side. Clean."})
d['remarks']['decorator:no-drop-arrows']='followed'
json.dump(d,open(p,'w'),indent=1)
