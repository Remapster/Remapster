import json
d={"format":"remapster-review-delta/1",
"summary":"All three findings are fixed, and nothing new shows on the changed maps or where they meet. The stairs between 26/1 and 26/2 are open on both sides at the same place, and the short ways behind doors are rooms on both maps.",
"new":[],"changes":[
{"id":"F001","status":"fixed","why":"The ring's inner wall is open from (1125, 1209) to (1137, 1200), which is (1061, 1081) to (1073, 1072) on 26/1, where that map draws its way out. Past it the floor, its sides and the stairs go north-east and fade out, along the same line as the stairs on 26/1. The cartographer was right about the direction: north-west in the finding was wrong."},
{"id":"F002","status":"fixed","why":"All seven are now small rooms with one solid outline, open only at the door, and no floor goes on past the end. Set side by side with 26/2, they have the same size, line and floor."},
{"id":"F003","status":"fixed","why":"Both tables are gone and the north hall is plain floor, like the halls of 26/2. The washing place in the south hall was not part of this and may stay."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
