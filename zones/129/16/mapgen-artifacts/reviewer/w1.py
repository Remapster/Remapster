import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map is ready from the reviewer's side. The hollow in the northeast way now has one closed thin outline on its rim and reads as a hollow; nothing else changed, and no new fault was found.",
"remarks":{},
"coverage":{
"H-7":"unchanged: north way and its dead end follow the floor, east way open at door _llp",
"I-7":"unchanged: east way runs on past the door and fades out, clean",
"H-8":"unchanged: chasms are closed pits, shelf ledges stand on real drops",
"I-8":"ledge-5 is closed and stands free of the wall, floor on both sides; wall-t54e68 moved 1 px and still fits the rock"},
"new":[],
"changes":[{"id":"F001","status":"fixed","why":"ledge-5 is one closed thin outline on the rim of the hollow, with the floor kept in it. It stands clear of wall-t54e68, the way past it is open, and lint finds no loose end."}]},
open('out/review-delta.json','w'),indent=1)
