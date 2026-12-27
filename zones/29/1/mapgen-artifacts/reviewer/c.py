import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes']=[
{"id":"F003","status":"open","why":"This map's data still has no terrain at the four islands. It weighs less now: they are pale outlines without floor, land nobody reaches from here, and their shapes agree with the game map. Whether the data is mended stays with the editors."},
{"id":"F004","status":"fixed","why":"All 16 floors are gone and wall-24 to wall-39 are pale, closed and in their old shape. This map's walkable data has no floor on them but one sliver at (1236,877), 15 yalms down on an island's flank, which is rightly left out. The main island, the plateau and the caves are unchanged."}]
json.dump(d,open(p,'w'),indent=1)
