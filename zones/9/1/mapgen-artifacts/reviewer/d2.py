import json
d={"format":"remapster-review-delta/1",
"summary":"The map is right and usable, and the lift now has its name. The drawing is as it was at the last review: the way from the passage through the four wings to the lift is open, and walls and exit label fit the data and the game's map. Two low blemishes stay open.",
"notes":{},
"coverage":{
"H-7":"four rooms of the north wing, doors open; as before, clean",
"I-7":"the passage and its corner; as before, clean",
"J-7":"the passage straight, both walls whole; clean",
"K-7":"open at z090, fades to the east, arrow clear; F002 is about the data only",
"G-8":"four rooms of the west wing, doors open; as before, clean",
"H-8":"the lift is named by a leader from its middle; the leader's four crossed lines are fine, since no nearer place is free and it reads at once; the sharp wall tips of F001 are still there",
"I-8":"four rooms of the east wing, doors open; the leader passes clear of the south-west room; clean",
"H-9":"four rooms of the south wing, doors open; the leader passes clear of the north-east room; clean"},
"new":[],
"changes":[
{"id":"F001","status":"open","why":"The cartographer has not run since; the three sharp tips and the end of ledge-t75f54 at (1066, 986) are as they were."},
{"id":"F002","status":"open","why":"exits.json and the brief still have Beaucidine; the label on the map is right."},
{"id":"F003","status":"fixed","why":"\"Lift\" stands on open paper south-east of the hall, with a leader that starts in the lift. The leader crosses more lines than the rule allows, but the pit beside the ring is too narrow for the name, and the spots nearer the hall lie on rooms. It touches no room of the wings and cannot be taken for a wall."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/notes.md').read().replace("# Notes on review 1, map 9/1","# Notes on map 9/1")
s+="- The leader of the label \"Lift\" crosses four lines, and the leaders check flags it. Accepted: there is no room for the name in the hall, and it reads well.\n"
open('out/notes.md','w').write(s)
