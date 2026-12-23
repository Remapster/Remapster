import json
d={"format":"remapster-review-delta/1",
"summary":"The north corridor now ends in a ledge line at y 588 with a red one-way mark pointing north, so the drop to map 2 reads right. The rest of the map is as it was and is sound. Only a low finding for compose is left: the short floor beyond the ledge has no thin fading sides.",
"notes":{},"coverage":{
"G-5":"unchanged: arena wall, long ramp and buttresses clean",
"H-5":"ledge-4 crosses the corridor at the height step and meets both walls; the red line and triangle point down the drop; the two islands reach lists either side of it are that drop, fine; the floor beyond has no thin sides",
"G-6":"unchanged: ramp, bridge, spur and nests clean",
"H-6":"unchanged: platform, bridges, steps and channels clean",
"H-9":"unchanged: the corridor's bend matches the game map, its east end is open and fades"},
"new":[],
"changes":[
{"id":"F003","status":"open","why":"the corridor now ends at a ledge, but the floor beyond it (floor-2, y 576 to 588) is still a pale patch with no thin fading sides; compose has not changed it"},
{"id":"F004","status":"fixed","why":"ledge-4 runs from 986,588 to 998,588, joined to both walls, right on the step in the lower height map; the floor beyond is kept"},
{"id":"F005","status":"fixed","why":"drop-line lies on the ledge and drop-arrow stands north of it, pointing north down the drop; both are clear to read"}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/notes.md","w").write("""# Review 1 of 1 after the zone review, map 151/4

- I missed the drop at the north corridor's end in my first two reviews: the drops report listed it, and I took it for the edge of the data. It is drawn and marked now.
- That it leads to map 2 comes from the zone review (F004). My data shows this map only, so I checked the step in height, not the join.
- The bay between the terrace's buttress and the next one is only about 2 px wide at its mouth, on both sides. The gap is narrow in the data too.
- Channels south of the middle platform: the data calls them water, the pictures show dark pits. Left as drawn.
- F003 is for compose and does not send the map back.
""")
