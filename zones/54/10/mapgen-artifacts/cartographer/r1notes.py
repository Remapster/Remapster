import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='rocks')
if '(684,1023)' not in e['text']:
    assert '(671,1278),' in e['text']
    e['text']=e['text'].replace('(671,1278),','(671,1278) from shore to shore, (684,1023) the whole tail of the western isle,')+' The foot of the rock arch at (1005,800) is part of the long rock behind it, also paper.'
json.dump(h,open(p,'w'),indent=2)
json.dump([
{"id":"F009","reply":"fixed","text":"The tail is paper inside its outline. wall-176 runs across its north side from (671,1011) to (696,1009), floor-5 ends on it, and wall-66 and its hole are gone. wall-8, the shore round the tail, is as it was.","changed":["wall-176","floor-5","wall-66"]},
{"id":"F011","reply":"fixed","text":"The rock is paper from shore to shore: wall-177 is its north line, (660,1266) to (680,1267), and wall-178 its south line, (655,1289) to (686,1283). floor-9 ends at both, wall-65 is gone. The shores wall-7 and wall-10 and the plank way at (700,1250) are as they were.","changed":["wall-177","wall-178","floor-9","wall-65"]},
{"id":"F010","reply":"fixed","text":"wall-32 and the edge of floor-15 go round the foot of the arch: (1005,788), (1000,789), (997,793), (998,806), (1004,809), (1015,809). The way west of it stays open, about 16 px wide.","changed":["wall-32","floor-15"]},
],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read(); k='## Run of 2026-12-31, round r0'
assert r.count(k)==1
r=r.replace(k,'''## Run of 2026-12-31, round r1
- F009: the tail of the western isle is rock, paper inside, with a line across its north side. The small outline in it is gone.
- F011: the rock in the neck at (671,1278) reaches both shores. The floor ends at its north and south lines.
- F010: the wall goes round the foot of the rock arch at (1005,800).
- Each was checked first in the height map, and F009 and F011 in 3D too. For F010 the 3D views were less clear; the reachable floor and the game map both go round the foot.
- The handoff entry `rocks` names these places. Nothing else was changed.
- The points under "Unsure" of round r0 still hold.

'''+k)
open('out/report.md','w').write(r)
