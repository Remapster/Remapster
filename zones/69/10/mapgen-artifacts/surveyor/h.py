import json
C=["cartographer","reviewer"]
h=[
("passage-ends",C+["decorator"],"The traced walls run straight across four passages: (176,256), (248,280), (256,305) and (314,280) in map units. Leave them open. The caves trim removes the ice doors there (mesh door01). For the last 1 to 2.5 map units at (248,280), (256,305) and (314,280) the picture is empty: that is the sill under the door, still floor.",[170,250,318,308]),
("passage-south",C,"The way at (208,272) is cut straight by the data: it goes on to map 69/9. No door stands on this map's side; leave it open.",[204,264,212,274]),
("ice-column",C+["decorator"],"The white ring at (186,239) is the foot of a pillar of ice that reaches the ceiling, cut off about 3 yalms over the floor. It is a solid thing standing in the cavern. The brief's level 1 piece P4, 'crosses the floor', is a bulge on this pillar: it is no bridge, so draw no bar in floor-L1 and no dashed walls for it. The tracer gives the pillar no line. The game map draws nothing there.",[181,235,190,243]),
("frozen-waterfall",C+["decorator"],"The white ring at (200,224) is the foot of a frozen waterfall, several thick strands of ice up to the ceiling, cut off about 3 yalms over the floor. The black ground round it is a shallow hollow with a dark ground texture, about 1.5 yalms lower than the cavern floor. The data has it as floor and the brief lists no water there. The brief's level 1 piece P3 is a ledge on this ice, not a way: no floor-L1 for it.",[193,217,207,230]),
("small-level-1",C,"The other eight pieces of level 1 (3 to 6 square yalms each) are three ledges on the ice doors and five on cave rock and stalagmites. None is a way: the map needs no floor-L1.",[173,218,337,307]),
("stalagmites",C,"Pale cones with a small hole in them, on the floor of the big cavern and along the tunnels, are stalagmites cut open by the trim. The largest is at (202,243), with an empty spot about 2 map units wide where the data has no floor. They are things on the floor, not walls; the game map draws none.",[179,218,212,262]),
("dead-ends",C,"The tunnels at (256,247) and (336,264) end in rock, in the data and on the game map: closed ends, no passage.",[250,243,338,267]),
("removed-shapes",["reviewer"],"The trim removes no shape that the game map draws. Removed are the cave ceilings, the upper parts of the pillar, the waterfall and the stalagmites, and the four ice doors, none of which the game map shows.",[173,218,337,307]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, map 69/10 Leujaoam Sanctum, r0

## Trims
One trim, `caves`: the big cavern in the west and all tunnels lie on one level of floor, and no way crosses over another.

- `cut` above 3: takes the cave ceilings away.
- `drop` door01: the four ice doors in the passages to 69/6, 69/7 and 69/9. They hid the floor and the walls beside it.

Cover: passes. `caves` shows 98.85% of its target, 98.03% of the whole floor. No hidden patch of 20 square map units or more.
With the doors standing it was 99.34% and 98.51%: their sills counted as visible floor. The drop leaves these empty at three passages, but shows the tunnels up to there.

The preview of the wall lines gives 7 lines that follow the tunnels and agree with the game map.

## Tried and taken back
`notfloor` for the ice doors, the pillar and the waterfall: it took real floor at the passages away with them and shortened the tunnels. The handoff says instead that level 1 holds no way.

## Feedback and findings
None this round.

## Unsure
- The whole floor is only just over the 98% needed (98.03%).
- The pillar of ice at (186,239) and the frozen waterfall at (200,224) are large, but the game map draws neither. Whether they become landmarks is for the decorator and the reviewer.
- The black ground under the waterfall is taken as floor. It could be meant as a frozen pool; the data lists no water.
""")
