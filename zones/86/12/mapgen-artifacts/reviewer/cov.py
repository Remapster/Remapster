import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"G-9":"the passage at (864,1088) is open and fades; walls join, the ways to G-8, H-9 and G-10 are open",
"H-9":"the middle halls are open to all sides; the boulders on the floor are small and rightly left out",
"G-10":"the passage at (896,1312) is open and fades; the fork to H-10 is open",
"H-10":"the passages at (992,1280) and (1056,1216) are open and fade"})
d['summary']="The tunnels match the heights, the texture and the game map, and all six passages are open. Both red arrows are gone, as the remark no-drop-arrows asks, and both ledges stay with their shadow. No findings."
d['remarks']={"decorator:no-drop-arrows":"followed"}
json.dump(d,open(p,'w'),indent=1)
