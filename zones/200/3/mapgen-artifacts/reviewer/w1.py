import json
json.dump({"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{
"F-7":"unchanged: open to 200/2, sides dashed and fading",
"F-8":"unchanged: walls join, the junction north is open",
"G-7":"unchanged: the dead end is closed all round",
"G-8":"the rock column wall-11 is there, closed, thin line, bare paper inside, in its true place; the way is open on both sides of it"},
"new":[],"changes":[{"id":"F001","status":"fixed","why":"wall-11 is one closed natural outline on the gap of the height map, x 940 to 954 and y 987 to 994, with bare paper inside; the way stays open north and south of it, and the walls and wall-1 are as they were"}]},open('out/review-delta.json','w'),indent=1)
