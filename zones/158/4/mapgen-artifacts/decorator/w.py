import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='no-labels-no-exits']+[
{"id":"no-labels","for":["reviewer"],"text":"There are no labels on purpose. The game map prints only the title, which mapgen adds. The two zone lines on the stairs stay inside this zone and exits.json is empty; nothing on a map says where a passage leads (E-04).","applies_to":{"box":[964,964,1084,1084]}},
{"id":"stairs-every-second-step","for":["reviewer","cartographer"],"text":"The way round the shaft is a spiral staircase, not a ramp as my earlier handoff and no-line-at-the-seam said: the top turn's height map has 64 steps of 0.25 yalm. The 32 stair lines are every second step, about 7 px apart halfway across the ring, evenly spaced across the seam in the south. The floor and walls need no change.","applies_to":{"box":[974,973,1076,1074]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right: the height map of the top turn has 64 steps of 0.25 yalm round the ring, and the risers show in 3D. I drew 32 rm-s-stair lines on stairs, every second step, each pointing at (1024, 1024) and running from wall-1 to wall-t282ce. They are 11.25 degrees apart, about 7 px halfway across the ring and 4 px at the shaft, and go on evenly across the seam with no stronger line. The handoff that called it a smooth ramp is replaced.","changed":["stair-%d"%k for k in range(1,33)]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nNo remarks and no findings to answer.","round r1\n\nNo remarks. Finding F001 (no stairs drawn): fixed. In r0 I took the way round the shaft for a smooth ramp; the height map shows 64 steps of 0.25 yalm per turn.")
r=r.replace("- **Not drawn:** water (none in the brief), stairs (the ramp is smooth in texture and height), other","- **Stairs:** 32 thin lines fanned round the ring, every second real step, evenly across the seam in the south.\n- **Not drawn:** water (none in the brief), other")
r=r.replace("four turns of the ramp","four turns of the stairs").replace("neither end of the ramp","neither end of the stairs")
open('out/report.md','w').write(r)
