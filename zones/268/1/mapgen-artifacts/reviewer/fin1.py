import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="F003 is fixed: the free rock in the junction in H-9 is drawn, with paper inside and open floor all round. Nothing else changed, and nothing is open. Both changed remarks, the climb arrows and the full lines on the east shore, are still in the map."
d['changes']=[{"id":"F003","status":"fixed","why":"wall-20 is one closed outline at the rock's place in the height map and texture, with bare paper inside. Its south end is about 5 px from the line of wall-t70ab0, so the strip of floor between them shows."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
r='''# Review r1 of 268/1, Sih Gates (regeneration ticket)

The 9 cells of this round looked at. F003 is fixed: the free rock in H-9 is drawn (wall-20). No new finding, and none is open. The two-way arrows at the climbs and the full lines on the east shore, as the feedback asks, were in the map in r0 and are unchanged.

'''+r[i:]
a="Raised: the rock in H-9."; assert a in r
r=r.replace(a,"Walked again in r1: the rock raised in r0 is drawn, and the way past it is open on both sides.")
a="and I left them out."; assert a in r
r=r.replace(a,"and they stay out (handoff rock-columns).")
open('out/report.md','w').write(r)
