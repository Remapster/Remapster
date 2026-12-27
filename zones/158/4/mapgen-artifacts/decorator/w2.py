import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairs-every-second-step':
        e['id']='stairs-fewer-lines-than-steps'
        e['text']="The way round the shaft is a spiral staircase, not a ramp as my earlier handoff and no-line-at-the-seam said: the top turn's height map has 64 steps of 0.25 yalm. The 36 stair lines stand for them, 10 degrees apart, about 6 px halfway across the ring, and go on evenly across the seam in the south. With 34 lines or fewer compose puts more lines between them, which crowds the shaft; with 36 it adds none. The floor and walls need no change."
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right: the height map of the top turn has 64 steps of 0.25 yalm round the ring, and the risers show in 3D. I drew 36 rm-s-stair lines on stairs, each pointing at (1024, 1024) and running from wall-1 to wall-t282ce. They are 10 degrees apart, about 6 px halfway across the ring and 3.5 px at the shaft, and go on evenly across the seam with no stronger line. They are fewer than the steps, so a line does not mark one certain step. The handoff that called it a smooth ramp is replaced.","changed":["stair-%d"%k for k in range(1,37)]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
r=r.replace("32 thin lines fanned round the ring, every second real step, evenly across the seam in the south.","36 thin lines fanned round the ring, 10 degrees apart, for 64 real steps, evenly across the seam in the south. With 34 or fewer, compose adds lines between them and the shaft gets crowded.")
open(p,'w').write(r)
