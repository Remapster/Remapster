import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The three teleporter platforms are now drawn in their true place, and both flights of stairs have the width of the texture. Walls and floors are unchanged and match the game map. Nothing is left open."
d["changes"]=[
{"id":"F001","status":"fixed","why":"A 20 px square round a ring of r=6 stands at (1088, 896), (1024, 1024) and (960, 1152), each on the platform of the texture and clear of every wall. The two great halls stay empty, as asked."},
{"id":"F002","status":"fixed","why":"All ten treads run from x 1018 to 1030, on the flight between its raised borders in the texture, at the north and the south stairs."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';L=open(p).read().split('\n')
for i,l in enumerate(L):
    if l.startswith('# Review'): L[i]='# Review r0 after the zone review, 73/5 Zhayolm Remnants'
    if l.startswith('No findings.'): L[i]='F001 (teleporter platforms) and F002 (width of the stairs) are fixed. No new findings. All 15 cells looked at again; only the platforms and the treads changed.'
    if l.startswith('- The three tele'): L[i]='- The three teleporters are drawn as a square and a ring with no fill, the form F001 names for maps 73/2, 73/3 and 73/6. Those maps are not in this sandbox, so the likeness was not checked by eye. L-01 asks for the paper colour inside a landmark that is not gold; F001 asks for no fill, and that was followed.'
open(p,'w').write('\n'.join(L))
