import json
json.dump([{"id":"F001","reply":"fixed","text":"Checked in the height map: all three pillars are 9 to 12 px wide there, so the finding holds. Each is now one simple round outline in the box the finding names, 9 to 10 px wide, and the hole in floor-6 has the same points. No hole mark, as rock stands there.","changed":["wall-t2a82c","wall-t54830","wall-tf62e0","floor-6"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
e=[x for x in h if x['id']=='stalagmites'][0]
e['text']+=" On 2026-12-31 three of them (wall-t2a82c, wall-t54830, wall-tf62e0) were redrawn rounder and larger, to their size in the height map (F001). wall-4, wall-t13588 and wall-t1da0c stay smaller, 7 to 9 px wide, as the pillars themselves are smaller."
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("No remarks or findings were open.\n","""## This run, 2026-12-31
- **ticket-2026-12-31**, my part, and **F001**: done. I checked the height map first, and it holds: the three stalagmites at J-7 and K-7 are 9 to 12 px wide there. wall-t2a82c, wall-t54830 and wall-tf62e0 are now simple round outlines 9 to 10 px wide, with bare paper inside (W-08). The floor is cut out to match.
- F002, F003 and F004 are the decorator's. I changed nothing for them.
- Nothing else in the drawing changed. The sections below are from the run of 2026-12-27 and still hold.
""")
r=r.replace("## Unsure\n","""## Unsure
- Three other stalagmites in the hall are under the 10 px or so of W-08: wall-4, wall-t13588 and wall-t1da0c, 7 to 9 px wide. They are about that small in the height map too, and no finding names them, so I left them. wall-t1da0c also lies 1 to 2 px north of its rock.
""")
open('out/report.md','w').write(r)
