import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The labels stand where the remark puts them, every dot lies on clear floor or gold inside its shape, and nothing else on the map got worse. The ways are open and the landmarks and names of the game map are there. Rooms now have floor colour; three low blemishes for compose are left."
d['remarks']={"decorator:labels-after-sketch":"followed"}
d['new']=[]
d['changes']=[
{"id":"F021","status":"fixed","why":"The rooms measure #f1daa4 inside now, the floor colour, in the Armoury, the inn, the furniture shop, the three consulates and both lower guild halls."},
{"id":"F022","status":"open","why":"The free end of wall-t7092e at 843,398 is still cut off square, seen at zoom 9."},
{"id":"F027","status":"open","why":"Both walls still taper to points at 1662,1229 and 1633,1257, and the way past them is a faint box without sides."},
{"id":"F028","status":"open","why":"The Blacksmiths' Guild still shows a lighter patch with straight edges in its north-east part, #f1daa4 beside #e4cc97, and the light patch at 525,1040 in Ranperre Gate is still there."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
