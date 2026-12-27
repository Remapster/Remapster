import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes']=[
{"id":"F037","status":"open","why":"ledge-t74739 still ends square at 551,871, and so do the ledge ends on Victory Square"},
{"id":"F039","status":"fixed","why":"the rooms now have the colour of laid floor inside, and no edge crosses their entries any more"},
{"id":"F040","status":"open","why":"fainter than before, but one pale dash still turns the corner at 744,1275, and the same shows past the exit to East Ronfaure at about 1559,1275"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
