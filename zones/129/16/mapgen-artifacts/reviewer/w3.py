import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The small hollow in the northeast way is now a filled pit, like the same hollow on the other maps of the zone. Nothing else changed, and no new fault was found.",
"remarks":{},
"coverage":{
"H-7":"unchanged: north way and its dead end follow the floor, east way open at door _llp",
"I-7":"unchanged: east way runs on past the door and fades out, clean",
"H-8":"unchanged: chasms are closed pits, shelf ledges stand on real drops",
"I-8":"ledge-5 is a filled pit up to its line, clear of the wall; the way past it is open"},
"new":[],
"changes":[{"id":"F002","status":"fixed","why":"ledge-5 carries data-pit, its shape is out of floor-1, and the finished map fills it brown right up to the line all round. It no longer reads as a rock, and the way past it stays open. This replaces what F001 said about leaving out the mark."}]},
open('out/review-delta.json','w'),indent=1)
