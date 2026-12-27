import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairs-fewer-lines-than-steps':
        e['text']="The way round the shaft is a spiral staircase: the top turn's height map has 64 steps of 0.25 yalm, and the risers show in 3D (north: mg view 158/4 --at 1000,985 --yaw 90 --pitch -5 --height 103.2 --fov 70; west: --at 990,1024 --yaw 0 --height 101.2 --fov 60 --filter detail). The 36 stair lines stand for them, 10 degrees apart, about 6 px halfway across the ring, evenly across the seam in the south. With fewer lines compose may put more between them, which crowds the shaft; with 36 it adds none. F003 asks to take them out, F001 asked for them: the reviewer decides. If they stay, 158/6 should be checked for the same steps, so that the two maps agree (Z-01)."
        e['for']=["reviewer"]
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F003","reply":"refused","text":"The ground does have steps, so F-08 asks for the lines, as F001 did. (1) In 3D the risers show without any filter: ./mg view 158/4 --at 1000,985 --yaw 90 --pitch -5 --height 103.2 --fov 70, where the foot of the shaft's wall on the left goes up in a stair shape. They show in the west as well: --at 990,1024 --yaw 0 --height 101.2 --fov 60 --filter detail. From above or from farther off the rough texture hides them. (2) Round the top turn the height map has 64 jumps with flat floor between, 0.25 yalm each on average. This is not the rounding of the height map (0.18 yalm): a smooth slope of 16 yalm would give about 90 equal jumps. (3) The cartographer measured it anew and agrees (low-steps-on-the-ramp). That the game map draws no steps does not count against them: F-08 takes stairs from the texture and the height map. You are right that the two maps must agree; I cannot see the drawing of 158/6, but if its turn has the same steps, it should get lines there. I kept the 36 lines and only fitted their ends to the new round walls. If you still want plain floor, stair-1 to stair-36 can go without touching anything else.","changed":["stair-%d"%k for k in range(1,37)]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
a=r.index('# Decorator'); b=r.index('- **Drawn:**')
r="""# Decorator, 158/4, round r2

No remarks.

- **F003 (take out the step lines): refused.** The ground has real steps: they show in 3D in the north and the west, and the height map has 64 of them per turn, 0.25 yalm each. F001 asked for the lines for that reason, and the cartographer's new measurement agrees. The reviewer decides.
- **Changed floorplan:** the walls are now clean circles, so the 36 lines end on them, 20 and 53 px from the centre.
- **F001 (r1): fixed** then, and still so.

"""+r[b:]
r=r.replace("With 34 or fewer, compose","With fewer, compose may add")if False else r
r=r.replace("With 34 or fewer, compose adds lines between them and the shaft gets crowded.","With fewer, compose may add lines between them, which crowds the shaft.")
r=r.rstrip()+"\n- 158/6 is said to show its turn of the same way without lines. I cannot see that drawing; the two should be made to agree.\n"
open(p,'w').write(r)
