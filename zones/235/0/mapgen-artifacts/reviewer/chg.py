import json
P='out/review-delta.json'
json.dump({"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[
{"id":"F043","status":"fixed","why":"truss-n.1 meets the bank line at (503, 563) and truss-s.1 meets the edge of its foot"},
{"id":"F044","status":"fixed","why":"the label stands on clear floor east of the plaza, no line near its letters, and its leader ends on the plaza's floor; my south strip was indeed too low"},
{"id":"F045","status":"fixed","why":"Mjoll's and Brunhilde's leaders start clear past their words, and the West Auction House leader starts below its text"},
{"id":"F046","status":"fixed","why":"all four slots start where the height map drops, the floor before them is filled, and both stairs are open between their sides"},
{"id":"F047","status":"fixed","why":"both cliff outlines and the bank west of the gate follow the game's map, open where the road passes, and the label is clear of them"},
{"id":"F048","status":"fixed","why":"the bank line stops at the sides of both truss feet"}]},open(P,'w'),indent=1)
