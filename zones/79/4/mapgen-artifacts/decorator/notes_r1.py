import json
p='out/report.md'; r=open(p).read()
i=r.index("No open findings."); 
r='''# Decorator, map 79/4, round r1

The floorplan changed in the hollow: the inner hill (wall-8) and the south-east wall (wall-7) follow the hedges now, ledge-3 and ledge-6 each run from the outer wall to the inner hill, and ledge-18 is new. No finding or new remark for the decorator. decor.svg and labels.json are unchanged.

- Both arrows still stand right: one-way-2 crosses ledge-6 at (962, 968), one-way-1 crosses ledge-3 at (1058, 984), each with floor free on both sides. They are now the only sign of the round trip through the north half.
- The bushes still keep clear of walls and floor. The land freed on the inner hill and in the south-east stays bare: no bush was added.

What follows is from r0.

'''+r[i:]
open(p,'w').write(r)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ledge-6-arrow':
        e['text']+=" Since r1 ledge-6 ends at the inner hill, so nobody walks round its end any more."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
