import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Only the four column ovals in the hall north of the middle changed: they are gone, and the hall is plain floor. The rest of the map is as it was approved in the last review, with nothing open."
d['new']=[]
d['changes']=[{"id":"F005","status":"fixed","why":"hall-column-1 to hall-column-4 are out of decor.svg and the finished map; the hall is plain floor between its walls, with both doors open. The game map draws no columns there."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
