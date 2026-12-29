import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The sides of the way past the three gates are now dashed and fade out, with the bars and the open ways as they were. Nothing else changed, and no finding is left open."
d['new']=[]
d['changes']=[
{"id":"F002","status":"fixed","why":"Past all three gates both sides of the way are dashed and fade out; floor-902, floor-1006 and floor-975 keep their shapes."},
{"id":"F003","status":"fixed","why":"Seen at all three gates, (960, 640), (1344, 768) and (1344, 1280): the sides past the bars are dashed. The same change answers F002."}]
json.dump(d,open(p,'w'),indent=1)
