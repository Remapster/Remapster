import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Eight chambers and nine corridors, all joined by open doorways and closed all round, as in the floor data. Walls join, stairs, pools and pillars stand where the texture has them, and the same things are drawn alike. No fault found."
json.dump(d,open(p,'w'),indent=1)
need=set(json.dumps(d['coverage']) and d['coverage']); print(len(need), d['new'], d['changes'], d['remarks'])
