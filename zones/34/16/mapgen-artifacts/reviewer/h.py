import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The open corners of the shaft in all five towers are now drawn as pits, and the platform, its four ramps and the way round stay open. Nothing else changed, all 27 doors are open, and no finding is left."
d['changes']=[{"id":"F002","status":"fixed","why":"each tower has four closed pit outlines, wall-116 to wall-135, that follow the open corners in the texture and height map; mg view of the whole zone finds no floor at the 20 corner spots I tried and floor on every ramp and platform side. I cannot see 34/15 from here, so its outline is not compared"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index("What I am unsure of")
r="""# Review r0 after the zone review, map 34/16

F002 is fixed: the four open corners of the shaft in each tower are pits. There is no new finding, and none is open.

**A correction.** In my earlier reviews I accepted the towers' plain floor, because the walkable layer runs over the shaft. That was wrong for the corners: mg view finds no floor there.

"""+r[i:]
r=re.sub(r"- \*\*Shaft round the tower machines\.\*\*.*\n","""- **Pit outline against map 34/15.** F002 asks that the outer edge match the pit on 34/15. I see only this map, so someone has to compare the two. Here the edge fits the texture, 18 px from each tower's centre.
- **Middle of the tower platforms.** The texture and height map look open round the machine, but mg view has floor at the centre, so it is drawn as floor, as F002 says.
""",r)
r=r.replace("lie at the machines, the hexagons' plates","lie at the hexagons' plates")
open('out/report.md','w').write(r)
