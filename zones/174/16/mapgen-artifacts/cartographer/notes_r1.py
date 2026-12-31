import json
json.dump([{"id":"F001","reply":"fixed","text":"The wall now runs round the rock at both corners, along the points of the finding, and the floor's edge follows it. The height map confirms both: a face from about -19.3 to -17.1. The shelves along the wall beside them have no line. Lint, reach and doors are OK.","changed":["wall-t31ef8","wall-tca1a0","floor-1"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json';h=json.load(open(p))
h.append({"id":"corner-rocks","for":["decorator","reviewer"],"text":"The two narrow spurs of the wall, at G-8 and F-9, are meant (F001): each is a block of rock about 2.4 yalm high at the corner, and the game map runs its wall round it too. The low shelves beside them have no line.","applies_to":{"box":[811,1041,965,1134]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace("cartographer, r0","cartographer, r1",1).replace("One remark, no findings.","One remark; one finding in r1.",1)
s=s.replace("- The rest of the drawing is as it was.","- **F001** (r1): the wall runs round the block of rock at two more corners, G-8 at (944, 1048) and F-9 at (818, 1127), along the points of the finding, and the floor's edge with it.\n- The rest of the drawing is as it was.",1)
open(p,'w').write(s)
