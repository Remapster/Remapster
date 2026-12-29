import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="All four findings are fixed. Both plains now show their standing rocks, the cliff line of Parradamo Tor closes the two faces it left open, and the mounds in K-10 have their arches. The ways, bridges, exits, names and arrows are as right as before, and nothing new is wrong."
d["changes"]=[
{"id":"F001","status":"fixed","why":"I held the outlines against the white holes of the height map: every listed rock has its small closed outline in its place, and the ones of about 4 by 4 px are drawn too and stay open inside. The one listed spot without an outline, (1286,1029), was my mistake: it is the north cliff of Parradamo Tor, which ledge-t839bd already lines. The holes under about 15 square yalms may stay out."},
{"id":"F002","status":"fixed","why":"ledge-te2216 now runs west to (1308,1170) along the strip nobody can walk, which holds unbroken there, and ledge-t04201 follows the rock face to (1340,1040). The gaps beside both stay open, as the walkable floor has them."},
{"id":"F003","status":"fixed","why":"ledge-72 to ledge-78 each stand north of a mound that the heights show, and K-10 no longer reads as flat ground. ledge-63 serves the north end of the ridge at x 1424."},
{"id":"F004","status":"fixed","why":"ledge-66 is gone and the slope is plain."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
