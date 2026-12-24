import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is ready from my side. The missing terrace at F-8 is drawn, and the ways past to Batallia Downs and La Theine Plateau end open. All six exits can be reached and no finding is left open."
d['changes']=[
{"id":"F004","status":"fixed","why":"The outer wall now runs along the foot of the rock at x 756 to 759, as the walkable data has it, and the floor goes out to it. The step at x 784 can be walked, so it needs no line."},
{"id":"F005","status":"fixed","why":"Both ways past now have only a north and a south side, which fade out; no line crosses the open end, and the arrows start just past it."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
