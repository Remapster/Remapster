import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['I-9']="the south-east tower is closed and open to the gallery; the way to 151/2 fades out between dashed sides; clean"
d['changes']=[
{"id":"F010","status":"open","why":"still there at zoom 10: the bridge's floor is a little lighter east of the slant from about (1101,989) to (1099,994). Very faint at normal size"},
{"id":"F011","status":"open","why":"wall-t34ce4 and wall-t6ae6a still end square and at full width at about x 1107 in the open garden"},
{"id":"F012","status":"fixed","why":"drop.island crosses ledge-t2655f at (1033,990) and points west: its tail is on the island about 9 px from the tower's outline, its head on the water about 8 px from the shore line. It has the smallest size of L-06, and still reads as an arrow at zoom 2"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
