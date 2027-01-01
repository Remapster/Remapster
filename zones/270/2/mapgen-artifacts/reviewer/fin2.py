import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Yorcia Weald stands beside the south teleport, small, pale and clear of the walls, and the north chamber has no name, as teleport-name asks. The cave is drawn true to its rock edge, with every way open. No new findings."
d['changes']=[{"id":"F001","status":"fixed","why":"teleport-name settles it: the table of exits is right. The name in H-6 is gone, and Yorcia Weald stands beside (922, 1210)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
