import json
A=["cartographer","reviewer"]
H=[
("arena-quarter-missing",A,"The round arena lacks its north-east quarter in the data: there is no mesh there, also not in the whole zone's geometry. The straight edges at x 274 and y 340 are the ends of the mesh, not walls, and the preview traces a false line at x 276. The zone has three other copies of this arena; in them the quarter is there and the arena is round, with a tunnel leaving in that quarter too. Whether to close the circle here is for the reviewer or an editor to decide.",[250,317,310,364]),
("west-tunnel-gap",A,"The west tunnel breaks off at x 217 and goes on at x 232. The other copies of the arena have a tunnel piece just there (boss2_robcoi_et); here the data has none. The preview's line across x 232 is the end of the mesh, not a wall.",[214,358,235,380]),
("south-unreached",A,"By the data, nobody reaches the floor south of y 284: both tunnels, the arena and its south-east tunnel. It is shown in the trim as a part nobody can reach. Gates or doors stand across both tunnels at about y 284. The brief's simulated walker stops there. Whether the fight takes players to this copy or to one of the other three is not in this data.",[176,284,310,408]),
("wall-gaps",["cartographer"],"The wall lines have gaps along the tunnels where the wall is plain in the picture, also on the reached floor. Trying waist_yalm 0.6 and 1.5 and reach_yalm 3 changed nothing, and shortest_line_yalm 4 lost lines, so the defaults stand. Follow the edge of the texture map there.",[174,106,340,408]),
("north-hall-ledge",A,"A ledge crosses the north hall from the east wall to about x 243: about 3 to 4 yalms at its east end, lower towards the west, where the ground slopes and people walk round it.",[242,149,256,156]),
("hall-side-ledges",["cartographer"],"Raised steps along the east side of the middle hall and the west side of the west hall. The preview has only part of their edges.",[250,183,261,210]),
("way-out-east",["cartographer"],"The floor past the exit to Bhaflau Thickets (z1v0) shows in the picture as far as x 340: the way on, for context.",[290,172,341,208]),
("removed-over-arena",["reviewer"],"Removed over the arena: trees, the wooden platforms on the wall, the terrace about 6 yalms above its floor, and the upper rim. Nobody reaches them, and they lie over or beside the arena and its tunnels. No game map exists to compare with.",[238,304,310,376]),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report of the surveyor, 67/0 Jade Sepulcher, r0

One trim, `sepulcher`: the map has one level and no floor over other floor that people reach.

- The roof is cut 3 yalms over the floor. The west tunnel south of y 284 climbs from -9 to 0.4 yalms over floor nobody reaches, and that cut does not follow it. It is cut in sections at fixed heights instead.
- The cover passes: all of the target is visible, and 99.99% of all reached floor.
- "Floor no picture shows" lists 18 places, all out of reach: the terrace, platforms and upper rim round the arena. They stay away.
- No tracing setting is changed: those tried did not help.
- There were no remarks and no findings.

## Unsure

1. The arena's north-east quarter and a piece of the west tunnel (x 217 to 232) are not in the data. The three other copies of the arena in the zone have both. No trim can show them.
2. By the data, nobody reaches the arena and the tunnels south of y 284. The data here does not say which copy the fight uses. An editor should decide whether this part is drawn pale, in full, or closed to a circle.
3. There is no game map, so nothing confirms what the map should stress.
""")
