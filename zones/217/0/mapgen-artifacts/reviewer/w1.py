import json
json.dump({"format":"remapster-review-delta/1","summary":"The way behind the closed gate in K-5 is gone and the map ends at the gate wall. The other changed cells are as before.","remarks":{},
"coverage":{
"K-5":"Bare paper north of the gate wall; wall-ta0cec is whole and joins the cliff at both ends. The coast is as before.",
"K-6":"The fort's floor ends at the gate wall with no strip beyond it; the east cliff and the coast are unchanged.",
"L-5":"Unchanged: causeway, shore and lighthouse as in the original.",
"L-6":"Unchanged: the island in the sea, its outline closed."},
"new":[],"changes":[{"id":"F001","status":"fixed","why":"Seen at zoom 8: floor, pale lines and dashes behind the gate are gone, floor-23 ends at wall-ta0cec, and the wall meets the cliff at (1342, 694) and (1378, 694) with nothing poking out. Reach finds no island any more."}]},open("out/review-delta.json","w"),indent=1)
