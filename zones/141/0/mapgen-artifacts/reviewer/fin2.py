import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ways, huts, tunnels and exits match the game map and the data, and all four exits can be reached. What the ticket asks for is not on the map: no role reran, and Elevator still has the type building, upright and strong, with its leader across four lines. That is F002, still open and low; nothing new was found."
d["changes"]=[{"id":"F002","status":"open","why":"Looked at again: labels.json still has the type building, and the word at 898,727 to 1022,763 is upright and as strong as before. The decorator has not run since this was raised. Right is the type door (E-10), which the ticket asks for too. The ticket also asks to look for a place nearer the lift: labelspot for the smaller word, within 160 px of the lift, ranks only boxes that cross a wall or a grid line, so if the decorator finds none either, the word may stay above the north plank bridge with its leader as it is."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index("All 24 cells"); b=s.index("## Routes")
s=s[:a]+"""All 24 cells were looked at again, and the routes walked on the new map.

**The ticket is not done.** It asks for Elevator in the type `door`, and for a look for a nearer place. No role reran, so `labels.json` still has `building` and the map shows the word upright and strong. F002 (decorator, low) stays open. A low finding does not send the map back by itself, so the decorator has to be run for it.

Nothing new was found. F001 (height tones) stays accepted; the remark south-exit-arrow-off-terrace is still followed.

"""+s[b:]
s=s.replace("At the three spots I looked at in 3D a palisade","At the three spots looked at in 3D in the run of 2026-12-30 (not again now) a palisade")
open(p,'w').write(s)
