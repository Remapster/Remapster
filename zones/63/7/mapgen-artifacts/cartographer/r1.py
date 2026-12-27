import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id'] in('pool-north','pool-south'):
        w={'pool-north':'wall-t93e1e','pool-south':'wall-t3f3cf'}[e['id']]
        e['text']=f"Small lava pool about 3 yalm under the chamber floor. Its closed line {w} has no pit mark and the floor is cut out inside, so it is empty until the decorator fills it with ochre lava (rm-f-canopy) up to the line (F003), as on 63/2 and 63/4. The game map does not show the pool."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"Took data-pit off the two pool outlines. Their lines and the cut floor are unchanged, and the three gorge outlines keep data-pit. The pools stay empty until the decorator fills them (F003).","changed":["wall-t93e1e","wall-t3f3cf"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
for a,b in [("# Cartographer, 63/7, r0\n\nNo feedback and no findings were open.","# Cartographer, 63/7, r1\n\n## This round\n- F002, fixed: the outlines of the two chamber lava pools (wall-t93e1e, wall-t3f3cf) no longer carry the pit mark, so that the decorator can fill them with ochre lava as on the other maps of the zone. Nothing else in the drawing changed."),
 ("- The lava pools in the two chambers, as pits.","- The lava pools in the two chambers: a closed line with the floor cut out inside, for the decorator to fill."),
 ("- Lava as pits. The game map","- The gorge lava as pits. The game map")]:
    assert a in r,a; r=r.replace(a,b)
open('out/report.md','w').write(r)
