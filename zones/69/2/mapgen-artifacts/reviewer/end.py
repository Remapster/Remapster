import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave is complete and true to the texture and the game map: all ten doors and six passages are open, four dead ends are closed. The four free-standing rocks in the two wide bends now have their small closed outlines, with bare paper inside and floor free on both sides. No faults found."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['changes']=[{"id":"F001","status":"fixed","why":"wall-2 (J-5), wall-3 (J-6), wall-4 and wall-5 (G-9) are closed natural outlines round the steep part of each rock in the height map. The floor is taken out inside, none has a hole mark, and floor stays free on both sides, about 4 to 5 px at the narrowest."}]
json.dump(d,open(p,'w'),indent=1)
