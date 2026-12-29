import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The mound on the island at F-10 shows bare paper now, so nothing is left for a role to fix. The map fits the heights and the game map. Only the small dark dots where pale lines meet stay open, for compose.",
"remarks":{},
"coverage":{"L-7":"lines unchanged and right; the dark dots where pale lines meet are still there (F005)",
"L-8":"lines unchanged and right; the dark dot where wall-42 meets wall-23 is still there (F005)",
"F-10":"the mound inside wall-25 is bare paper, the floor round it reaches its walls all round; clean"},
"new":[],
"changes":[
{"id":"F005","status":"open","why":"compose has not changed: the dots still show at (1497, 974), (1521, 951) and (1523, 943). A blemish for the editors to decide on; no role can fix it."},
{"id":"F006","status":"fixed","why":"the mound inside wall-25 has the paper colour of the land outside (#edd08e), and the floor round it and the wall are as before."}]},
open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
