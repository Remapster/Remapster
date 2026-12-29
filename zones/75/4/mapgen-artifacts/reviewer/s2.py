import json
p='out/review-delta.json';d=json.load(open(p))
d['changes']=[
{"id":"F001","status":"fixed","why":"All three discs have radius 6 and the classes rm-f-paper rm-s-building; the squares are unchanged and the three drawings are alike."},
{"id":"F002","status":"fixed","why":"Every doorway is one wall with an 8 px gap at its old place. The corridors' long walls end on the halls' walls, the halls side by side share one wall at x 864 and x 1184, and the corridor joints have one cross wall. All gaps are open, no neck is left, and the shapes stay but for the 3 px to the shared walls."}]
json.dump(d,open(p,'w'),indent=1)
