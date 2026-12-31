import json
C="cartographer";R="reviewer"
def e(i,f,t,b):return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
h=[
e("platform-steps",[C,R],"Square room at G-7: a raised stone platform, top at -45.4, 2.5 yalm over the room, with steps on its east side. People walk up; the brief sets the exit to Beaucedine Glacier here. Draw it as floor with a ledge on the north, west and south sides, open at the steps. The floor data under it (-48) is the closed base: all four sides are masonry, so it is marked as not floor.",[219,220,228,228]),
e("round-hall-rings",[C,R],"Round hall at H-8: removed are the vault, the cornices (-45 to -36), the four pillars and arches round the lift, and the rings of the shaft at -40 and -31.9. The brief lists the rings and cornices as pieces P2, P15 and P16 and calls P2 a bar that crosses the floor. It is not: P2 is the cornice along the wall. Draw no upper level here. The ring at -31.9 is the rim of the floor of map 9/2.",[241,241,271,271]),
e("lift",[C,R],"The patterned disc in the middle of the round hall is the lift to 9/2. Four pillars stand on low plinths round it; the trim cuts them, so the picture does not show them.",[250,250,262,262]),
e("rubble",[C,R],"East corridor at I-8: fallen blocks and a column lie across the whole width, up to about 3 yalm high. The data says the corridor south of them is out of reach. In the 3D pictures there is air over the top of the heap, but I saw no way to walk up. The south part shows in the trim, dark because the game lights it so. Treat it as a part nobody can reach (F-03).",[284,248,292,272]),
e("corridor-end",[C,R],"The corridor south of the rubble ends at v 272 (px y 1088) in plain black. The zone has no floor beyond it, and the brief has no exit or passage there.",[284,268,292,273]),
e("missing-wall-lines",[C],"The wall lines miss both sides of the stairs in the east corridor, though the walls are there: px y 883 and y 909 from x 1094 to 1139, x 1139 from y 909 to 954 and x 1165 from y 906 to 954. The floor goes down from -48 to -56 there. Six other tracing values did not bring them.",[273,220,292,239]),
e("shrine",[C,R],"South room at H-10: a domed shrine with a crystal in a niche on its north side. The data has only its north half; its cut face lies on v 326.4, and south of it the room floor has a half-round hole with nothing below, in the whole zone too. The fan inside the dome looks like steps from above, but leads nowhere. It is probably the missing half of the shrine, which I could not confirm. The trim cuts the top of the dome at -44.4.",[252,322,260,330]),
e("south-room-stumps",[C,R],"The four small dark holes in the south room are the hollow tops of stone stumps standing on the floor, no pits.",[249,322,263,331]),
e("door-line",[C],"The short wall line across the corridor at px y 1088, x 1013 to 1033, is the closed door _09h: leave the way open there.",[252,271,260,273]),
]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of map 9/102 (Pso'Xja), round r0

## The trim

One trim, `main`. The map is one storey, so nothing needs a second one. It shows the square room, the corridors, the round hall with the lift, the south room, and the platform in the square room.

1. Cut everything more than 3 yalm over the floor: vaults and ceilings.
2. Cut everything over -44.4: arches, shaft rings and cornices the first cut left in the round hall. The highest floor people walk on is at -45.4.
3. Not floor: cornices, pillar tops and shaft rings of the round hall, 147.7 square map units.
4. Not floor: the closed base inside the platform, 37.8 square map units.

## Cover

Passed: 99.5% of the target and 99.1% of all reached floor.

**It passes only with operation 4.** Without it the run gave 97.8% and 97.4%, under the 98% asked. The style guide does not name a floor sealed inside a platform. I marked it because I looked at all four sides and they are closed masonry. The platform top and the steps still count as floor.

"Floor no picture shows" lists two places, the ones in operations 3 and 4.

## Wall lines

Defaults kept. Both sides of the stairs in the east corridor have no line. I tried six other values: five changed next to nothing, and `city_shortest_line_yalm` 2 took 14 lines to 30, mostly short pieces. The places are in the handoff.

## Unsure

- The shrine in the south room is half a model over a hole. I take the hole for the place of its missing half, not a way down, but the data does not prove it.
- The rubble in the east corridor: the data says nobody passes, and I found no way over by eye. I did not test it otherwise.
- There is no game map to compare with.

There were no remarks and no findings to answer.
""")
