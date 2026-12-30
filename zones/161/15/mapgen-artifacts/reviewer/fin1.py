import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The eight ledges of the great hall now have their red arrows, and the twelve balcony arrows of the remark are unchanged. Nothing else on the map changed. No finding is open."
d['changes']=[{"id":"F003","status":"fixed","why":"Seen at zoom 6: one arrow at K 0.3 crosses each of the eight edges, from the quarter down into the arm. The heads in one arm stand apart, and none touches the hole. The two moved off the grid lines, (1004, 951) and (968, 1004), are fine there."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
i=t.index('## Routes')
t="""# Review r1 of 161/15 (regeneration ticket #532)

The 13 cells asked for were looked at. The decorator added eight red arrows at the ledges of the great hall; F003 is fixed and no finding is open. The twelve balcony arrows of `decorator:balcony-drop-arrows` are unchanged. Only the route through the great hall was walked again; the other lines are from r0.

"""+t[i:]
a="the picture does not say that people can drop. Raised."
assert a in t
t=t.replace(a,"an arrow at each of the eight edges now shows the drop. Raised in r0 (F003), clear in r1.")
b="which this sandbox does not have. Only `drop-nw-nw` and `drop-nw-sw` could be compared."
assert b in t
t=t.replace(b,b+" Whether 138/3 already has arrows at the hall's ledges, under other ids, is not known either; if so, they would stand there twice.")
open(p,'w').write(t)
