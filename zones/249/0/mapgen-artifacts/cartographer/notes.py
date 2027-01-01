import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='road-open-to-rock']
h.append({"id":"road-open-to-rock","for":["decorator","reviewer"],"text":"Done for remark road-open-to-the-tunnel: the road north of the Main Gate is open ground with solid sides up to the rock's edge, (1000,820) in the west and (1048,826) in the east. Only beyond does the way past the exit begin, with dashed sides. There is no line across the mouth on purpose, though the game map draws the rock's edge across the road there.","applies_to":{"box":[990,815,1058,900]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace("""There were no remarks and no findings.

## Round r1
""","""One remark, no findings.

- road-open-to-the-tunnel, done: the town's floor (floor-2) and its walls (wall-t73dda, wall-tec6d0) go on north from y 893 to the rock's edge, (1000,820) in the west and (1048,826) in the east. The way past the exit (floor-1) begins only there, and its sides are dashed from there on. No line stands across the mouth. Shape, width and bend of the road are unchanged. The street texture and the game map both have the rock's edge at this place.
- Nothing else in the drawing was changed. The second remark of the ticket, orlando-dot-middle, is the decorator's.

## The run before, 2026-12-23
""",1)
assert 'road-open' in s
open(p,'w').write(s)
