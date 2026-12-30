import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map is complete and every way is open. The exit to West Ronfaure now has its red one-way arrow at the mouth, small but clear, so the map has what the ticket asks for. Nothing is left to fix.",
"remarks":{},
"coverage":{
"D-9":"stairs and side walls unchanged and right",
"E-9":"corridor and doorways at wall-38 and wall-39 unchanged, open",
"F-9":"crossing room unchanged, walkways between the pits open",
"D-10":"stairs up to the exit way unchanged and right",
"E-10":"red arrow stands in the mouth, points out, touches no wall and stays clear of the brown arrow",
"F-10":"brown arrow and corridor corner unchanged, clear of each other"},
"new":[],
"changes":[{"id":"F004","status":"fixed","why":"one-way.west-ronfaure stands at the mouth, from about x 635 to 650, points east the way people leave, and touches neither wall line. It is as small as L-06 allows, so slightly less than 2 px stays free beside the head; the way is too narrow for more. The brown arrow and the name are unchanged."}]},
open('out/review-delta.json','w'),indent=1)
