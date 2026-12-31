import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The rock in the low cave at K-8 now has its outline, so all twelve rocks that stand free have one with bare paper inside (W-08). Every way, exit and passage is open, and nothing new turned up.",
"remarks":{},
"coverage":{
"J-7":"Unchanged: the loop round the pillar is open. Clean.",
"K-7":"Unchanged: the low cave stays closed against the tunnel to its north-east. Clean.",
"J-8":"Unchanged: the chamber's east wall is true. Clean.",
"K-8":"wall-12 closes the rock at (1394, 995), paper inside, floor all round; the way west of it stays open. Clean."},
"new":[],
"changes":[{"id":"F003","status":"fixed","why":"wall-12 goes round the block as one closed natural line by the points given, with bare paper inside and the floor taken out. About 15 px of floor stay free to the west wall, the skirt of rock stays floor, and the line has no hole mark."}]},
open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
