import json
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id']!='ways-widened']
h.append({"id":"ways-widened","for":["decorator","reviewer"],"text":"In the narrow ways between the plateaus and at the mouth of the south cave the walls and the floor's edge stand 1 to 4 px outside the walked floor, onto the high ground, so that a clear strip of floor shows between the inked lines. This is on purpose.","applies_to":{"box":[840,650,1168,1062]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The two walls and the floor's edge are moved onto the plateaus: the point 979,905 is now 983,906 and wall-tdef6e has a new point at 970,906. In the composed preview a clear strip of at least 3 px runs all along this way. I measured the other narrow ways there too. The bend at (977,1028), the way at (902,1003) and the mouth of the south cave at (1126,1032) were nearly shut in the same way, and the way at (1002,817) was tight; all are widened to 3 px or more.","changed":["wall-t0e387","wall-tdef6e","wall-t2f344","wall-t36034","wall-t37dae","wall-t3a1de","wall-t037dd","floor-1"]},
{"id":"F003","reply":"fixed","text":"The shore is one unbroken line through (817,1004): wall-t6d981 runs on to (875,1047), where the coast joins it. The same kind of joint, two walls meeting at a bend with nothing else there, stood at seven other spots, such as (1131,888) and (1143,1005). Those walls are joined as well, so wall-t12e16, wall-t525aa, wall-ta452e, wall-ta61fa, wall-tc1fa1, wall-tfbfba and one coast line are now part of their neighbours.","changed":["wall-t6d981","wall-t37dae","wall-t36034","wall-t3a1de","wall-td16a7","wall-11"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index('# Report'); 
r="""# Report, map 126/0, round r1

## This round
- F001, fixed: the way north-west of the pit is open in ink. The other narrow ways had the same fault or came close to it, so they are widened too. Walls and floor's edge stand up to 4 px outside the walked floor there.
- F003, fixed: the shore is one line. Seven more joints of the same kind are joined.
- `brief.md` changed only by my own handoff; nothing followed from it.
- `reach` and `lint` name the same islands and free ends as last round, all meant. `drops` lists more spots, because some walls now stand a little outside the floor's edge.
- Unsure: the clear width is measured in my preview. compose draws the uneven edge anew when a wall changes, so a later change to these walls needs a new look.

"""+r.replace('# Report, map 126/0, round r0','# Round r0')
open('out/report.md','w').write(r)
