import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('lava-lake','lake-pillars','lava-pools','twin-pools')]
B=["decorator","reviewer"]
def a(i,t,b): h.append({"id":i,"for":B,"text":t,"applies_to":{"box":b}})
a("lava-pits","Every lava lake and pool is now a closed pit line and compose fills it brown: lakes wall-8 and wall-9, pools wall-14 to wall-32. Nothing of the decorator's belongs on them: no gold, no fill, no edge.",[643,557,1376,1469])
a("lake-pillars","The light shapes in the two lakes are rock pillars that go up to the roof, not floor and not islands to reach. Two of them lean on the path, at 822,1346 and 855,1398. They have the path's wall on one side and the lake's line on the other. The small stumps are left out.",[733,1287,930,1449])
a("pools-at-walls","The twin pools and the two small pools at the mouth of the east way end on the cave wall. In the picture a strip of 1 to 4 px lies between, too thin to draw. The way between the two small pools is open.",[962,1068,1024,1232])
a("crescents","In both crescent pools the rock in the middle is drawn a little slimmer than it is, so that the lava's narrow arms stay open between their lines. It is joined to the floor by its neck.",[998,742,1306,1037])
json.dump(h,open('out/handoff.json','w'),indent=1)
pools=[f'wall-{n}' for n in range(14,33)]
ns=['wall-22','wall-23','wall-24']
json.dump([
{"id":"F004","reply":"fixed","text":"All pools named are closed lines with data-pit=\"1\" and their floor is taken out: centre hall wall-14 to wall-19, west hall wall-20 and wall-21, north hall wall-22 to wall-24, end rooms wall-25 to wall-30, twin pools wall-31 and wall-32. The way between the pair at the east way stays open. The two lakes are wall-8 and wall-9, with seven large rocks as further closed parts. Two more rocks lean on the path, so the lake's line runs round them. Rocks in the small pools and the small stumps are left out. One doubt: the surveyor's note lava-pools says the data has an unseen floor over the lava in the halls, so people can probably walk over the pools; W-12 is for places nobody can walk on. I followed the finding and the other two maps.","changed":["floor-1","wall-1","wall-2","wall-4","wall-t2236d","wall-8","wall-9"]+pools},
{"id":"F001","reply":"fixed","text":"The three pools of this hall have closed lines along their banks, wall-22, wall-23 and wall-24, and so have the same pools in the other halls and round chambers. They are pits, as F004 asks, so their floor is taken out and not kept as this finding suggests. No gold, and the rock stumps are left out.","changed":["floor-1"]+pools[:17]},
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 62/3, r1

## This round

- F004: both lava lakes and all 19 pools are pits, each one closed line with its floor taken out. Seven large rocks stand in the lakes as closed parts of their own; two more lean on the path.
- F001: done with F004. The lines run along the banks. The pools are pits, not floor with a ledge.
- brief.md changed only by my own handoff notes from r0. Those on the lava are replaced now.

## Changed a little against the picture

- The twin pools and the two pools at the mouth of the east way end on the cave wall, where the picture has a strip of 1 to 4 px.
- The rock inside the two crescent pools is slimmer than it is, so that the narrow arms stay open.

## As before

- Straight strokes of the lava sheets are left out; two doorways at their true width; the north chamber, its blind tunnel and the south chamber are drawn although the game map leaves them out.
- Tone: highest point 42, against patches in the north branch.

## Unsure

- The surveyor notes an unseen floor over the lava in the halls, so people can probably walk over the pools. W-12 is for places nobody can walk on. I followed F004.
- The brief lists no exits, so I could not check how people get onto this map.
""")
