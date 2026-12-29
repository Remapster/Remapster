import json,sys
p='out/review-delta.json';n=json.loads(sys.stdin.read())
d=json.load(open(p)) if len(sys.argv)<2 else {"format":"remapster-review-delta/1","summary":"Both findings of the last review are put right: the red arrow at ledge-4 has the original's size with floor free on both sides, and the rock beside wall-515 stands alone with ground round it. Nothing else in the map changed, and no new fault was found.","remarks":{},"coverage":{},"new":[],"changes":[
{"id":"F001","status":"fixed","why":"drop-z074 has the size and place of the original's arrow, with floor free between its head and the dashed sides on both sides"},
{"id":"F002","status":"fixed","why":"wall-515 runs along the foot of the hill as in the heights, the rock is the closed outline wall-715 on the ring in the texture, and the darker ground fills the gap between them"}]}
d['coverage'].update(n);json.dump(d,open(p,'w'),indent=1)
