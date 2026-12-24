import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound. The houses the game map fills with gold are now gold shapes that match it in place and outline, and every way beside them stays open. The shore line and the sea now fade out softly at both ends. No new findings, and the three open ones are fixed."
d['remarks']={"decorator:gold-buildings":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"inn-closed-wing is gone; the whole inn, north wing included, is one gold shape as on the game map, so no hole shows in the terrace"},
{"id":"F002","status":"fixed","why":"looked at D-11 and L-10, L-11: the sea fades evenly into the paper past both ends of the shore line, with no pale spot left inside the water"},
{"id":"F003","status":"fixed","why":"wall-4 and wall-6 now fade to nothing at 524,1383 and 1536,1342; neither is cut off square"}]
json.dump(d,open(p,'w'),indent=1)
