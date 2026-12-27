import json
h=[
("beyond-game-map",["cartographer","reviewer"],"The game map draws only the west and middle. It leaves out the corridor east of the broken edge (x 346), the eastern square hall, the corridor with four side chambers, the walled garden, the first bends of the entrance corridor and the cave to Den of Rancor. All of it is floor in the data and shows in the halls trim.",[160,184,400,305]),
("stairs-no-lines",["cartographer"],"The preview has no wall lines along the curved stairs: here, and at boxes 252,220,270,238 and 252,275,270,292 and 380,275,391,292. The walls are there (seen in 3D); take the edge of the floor. Other tracing settings did not bring them.",[211,220,228,238]),
("broken-edge",["cartographer","decorator","reviewer"],"The corridor floor breaks off at x 346.5: 2 yalm high to the east, 0 to the west, with rubble up to about 1.5 yalm along both sides below. It is a ledge across the way, not a wall. Stairs at x 357 to 363 lead back down to 0. Not settled: whether people can climb the rubble, or it is one way, east to west.",[340,220,349,228]),
("garden-pond",["cartographer","decorator","reviewer"],"The dark band round the garden's walkway is a pond, with water lilies in it, at -2 yalm; the walkway is at -1.5. The game map does not draw the garden at all, so it says nothing against the water. The roots and the small wall niches over the pond are no walkway.",[275,249,301,271]),
("dark-corners",["cartographer"],"The dark corner pieces round the three round junctions (here, and at boxes 249,249,263,263 and 313,217,327,231) are ground outside the round wall, no floor people walk on. The wall is the round line. The strip south of y 302 is the same.",[217,281,231,304]),
("wall-cornices",["reviewer"],"Marked as no floor: cornices 4 to 6 yalm up the walls, door lintels, and shelves in the halls. The cover lists five patches of them under 'Floor no picture shows'. None is a bridge or a way.",[160,184,400,293]),
("furniture-lines",["cartographer"],"Short lines inside this hall come from its furniture, not from walls. The library at box 313,185,327,199 has bookcases, tables and crates too.",[307,275,327,295]),
]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 159/3, Temple of Uggalepih, round r0

## The trim

One trim, `halls`: the map has a single storey, from 16 yalm at the entrance to -26 at the end of the cave, and no floor lies over other floor.

- `cut` above 2.5 yalm: the ceilings, and the lintels of the doorways, the lowest at 3.0.
- Three `notfloor` boxes: cornices high on the walls, lintels and shelves. The data counts their flat tops as floor.

Cover passes: 99.84% of the target, 99.61% of all floor. The patches it lists as "Floor no picture shows" are these cornices.
Wall lines: default settings. Four others were tried and gained next to nothing.

## Remarks and findings

None in this round.

## Unsure

- `broken-edge`: whether people can climb the rubble back up to the east.
- `beyond-game-map`: about half of the floor is not on the game map. The data gives it to this map, so it is kept.
- `stairs-no-lines`: the preview has no lines along four curved stairs; the cartographer has to draw them from the floor.
""")
