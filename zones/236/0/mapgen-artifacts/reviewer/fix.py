import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['M-6']="North Gate keeps the type door: tried as region at over 200 places near by, it runs onto the land edge or the line south of it, or lies over the dashed side of the passage (floor-7), which svgq.py labels does not count; readable and clear as it is"
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; r=open(p).read()
o="and North Gate found no free place between the passage, the land edge and the line south of it."
assert o in r
r=r.replace(o,"and North Gate found no free place between the passage, the land edge and the line south of it (over 200 places tried). svgq.py labels passes a few places from 12 px west of today's on, but there the word North lies over the dashed side of the passage, which the check does not count.")
open(p,'w').write(r)
