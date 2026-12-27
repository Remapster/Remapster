import json
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"west-end","for":["cartographer","reviewer"],"text":"The game map draws the west branch on to about x 213 and closes it there with a round end. This map's floor stops at x 224, a straight edge where the data was cut: the passage to 195/16 (brief.md). In the north the game map runs on to about x 309, past the cut at x 304, the passage to 195/15. No trim can show either piece.","applies_to":{"box":[212,198,310,220]}})
json.dump(d,open(p,'w'),indent=1)
