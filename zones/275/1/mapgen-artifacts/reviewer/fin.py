import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and can be read at once: every chamber, corridor and passage is there, joined, and open where people walk. The great root is now one closed outline with bare paper inside and floor all round, and the decorator's old shape is gone, as the remarks ask. No new findings; two low ones stay open, for compose and for the editors."
d['remarks']={
"cartographer:root-outline":"followed: wall-15 has exactly the given points, class rm-s-wall, bare paper inside, no hole or pit mark, floor whole on all sides",
"decorator:old-root-shape-out":"followed: neither decor.svg nor map.svg has the shape roots or the stencil great-root, and nothing stands in its place",
"reviewer:root-outline":"followed: the outline is taken as wanted and is not raised; F002 stays settled"}
d['changes']=[
{"id":"F003","status":"fixed","why":"At _pm2 the ends stand at y 885 and 899 with 11 px clear between the ink, and the hall's south-east door has its ends at (915, 1000) and (905, 1010), as wide as the chamber mouths. The ends at _pm2 are 1 px thicker, which does not show at normal size."},
{"id":"F004","status":"open","why":"Looked at again at zoom 8: the tone still changes in uneven curved patches in the bend, round (728-748, 875-900), not in one straight line across the way. It is faint at normal size."},
{"id":"F005","status":"open","why":"The walls still follow the edge of the floor data, as F001 asks. The question is for the editors and has no answer yet; nothing to change on this map alone."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
