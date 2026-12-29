import json
d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{
"H-6":"Passage to 86/9 is open and fades out; its two sides run on from the walls.",
"G-7":"wall-3 fills the small side cave as a pit, but it reads as water in the data and on the game map; see the findings. The walls beside it join.",
"H-7":"Tunnel walls follow the ground and the game map, the burrows are rightly left out, the four stair lines lie on real rock steps."},
"new":[],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
