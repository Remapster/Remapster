import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket and the new remarks ask for: all eleven woods are of tree-adoulin, the five river ends stay open and fade, and the boat band runs along the middle river. The landings now have a lighter shore, so the five crossings read as open. One blemish is left: a palm frond lies on a wall in E-10."
d['remarks']={"decorator:river-ends-open":"followed","decorator:river-boat-band":"followed"}
d['new']=[{"role":"decorator","cell":"E-10/b3","box":[584,1274,630,1323],"ids":["palm.south-west"],"severity":"low","category":"design",
"title":"the right frond of palm.south-west lies on wall-12",
"text":"The tip of the palm's lower right frond, at about (622,1295), lies across wall-12 and reaches a few px onto the path behind it. The two are nearly the same dark brown, so the frond looks like a spur of the wall. Right: the palm stands clear of wall-12 and of the dashed tunnel on its left. The land there is narrow: a shift of about 2 px west and 5 px north just clears the wall. If that brings it against the tunnel's dashes or the wall north of it, leave it and say so."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
