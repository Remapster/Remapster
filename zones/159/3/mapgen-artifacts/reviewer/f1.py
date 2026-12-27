import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes'].insert(0,{"id":"F001","status":"open","why":"the middle of ledge-t5d4bd is still pale under the arrow's light border"})
json.dump(d,open(p,'w'),indent=1)
