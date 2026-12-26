import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is ready: it matches the game map, every way is open, and the way past the East Ronfaure exit now turns south as it should. Two blemishes stay open for compose: the light border of the red arrow washes out the walls, and high ground is no lighter than the main floor."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F001","status":"fixed","why":"floor-5 follows the bend and ends level at y 1546, where the game map ends the way; the exit's arrow starts below the new end and points south along it."},
{"id":"F002","status":"open","why":"Unchanged: the light border still fades wall-te2e15, wall-t54790 and ledge-tfe22d to a pale brown. It is for compose."},
{"id":"F003","status":"open","why":"Unchanged: the ground near the Beaucedine Glacier exit still has the plain colour #eac883, and map.svg has no tone above the main floor. It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
