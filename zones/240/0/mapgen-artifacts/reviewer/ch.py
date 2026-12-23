import json
p='out/review-delta.json'
d={"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[
{"id":"F005","status":"fixed","why":"a clear strip of floor now runs between the garden wall and the cliff at the north-west corner"},
{"id":"F006","status":"fixed","why":"both quay sides are straight from y 730 and meet the bridge edge in clean corners"},
{"id":"F007","status":"fixed","why":"the dashed hall wall with its gap and the passage to the south door show on the gold; the terrace edge is whole and the leader is clear of the gap"},
{"id":"F008","status":"fixed","why":"the leader leaves the ship at a clear slant and no longer touches the gangway"},
{"id":"F009","status":"fixed","why":"the cape ends in a rounded tip whose dark line shows below the grid line"}]}
json.dump(d,open(p,'w'),indent=1)
