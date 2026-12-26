import json
json.dump([{"id":"F001","reply":"fixed","changed":["floor-2","floor-5"],
 "text":"Both ways now run 32 px past the passage: floor-2 to x 800, floor-5 to x 992. In the preview their sides go on as walls and fade out with the floor. compose judges both as not covered, so the sides are solid, not dashed as you describe on 99/4. I kept that: the ways beyond are the same roofed corridor as on this map, where the walls are solid. floor-5 is not longer because the way meets a wall at about x 986 and turns north there."}],
 open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"passage-sides","for":["reviewer"],"applies_to":{"box":[992,1370,1024,1382]},
 "text":"The sides of the ways past both passages (to 99/4 here, to 99/2 at (816, 1120)) are solid and fade out, as compose judges them not covered. F001 says the other side on 99/4 is dashed. If the two maps are to match, data-covered=\"yes\" on floor-5 and floor-2 dashes them."})
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index("- Past the passages to 99/2"); s=s[:i]
s=s.replace("# Report, map 99/3, round r0\n\nThere were no remarks and no findings.","""# Report, map 99/3, round r1

## Round r1

- F001, fixed: the floor past the passages to 99/2 (`floor-2`) and 99/4 (`floor-5`) is now 32 px long, was 20. The preview shows the walls going on beside it and all of it fading out. 32 px is the least the guide asks; past 99/4 the way meets a wall at about x 986 and turns north, so a longer piece would leave the real floor.

# Round r0

There were no remarks and no findings.""")
s=s.replace("- Everything else is the approved","- Everything else but the two ways of F001 is the approved")
s+="- The sides past both passages are solid, as compose judges them not covered, while F001 describes the other side on 99/4 as dashed. I kept them solid, like the rest of this map's corridors.\n"
open(p,'w').write(s)
