import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"H-7":"both platforms sit centred in their rings and clear of the ring walls; round walls still angular (F001). Door _i9m flagged narrow is fine, as wide as the walkway","H-8":"unchanged: rooms and hall join, openings as before, clean"})
json.dump(d,open(p,'w'),indent=1)
