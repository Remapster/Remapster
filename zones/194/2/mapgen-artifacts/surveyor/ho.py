import json
C="cartographer";R="reviewer";D="decorator"
H=[
("stair-corridors-no-lines",[C,R],"The three stair corridors have no wall lines in the trace over their sloping part; no tracing setting brings them. Both sides are straight, vertical, built walls that carry on the lines at either end. In px: west, y 794 and 806 from x 966 to 1016; east, y 794 and 806 from x 1096 to 1146; south, x 1050 and 1062 from y 838 to 888. The 2 to 3 px stubs that turn inwards at the ends of the traced lines are no walls.",[241,198,287,223]),
("stair-heights",[C,D],"The floor is at 0 in both wings and the north rooms, 8 in the middle chamber, 16 in the entrance hall. The west and east corridors climb from 0 to 8 towards the middle chamber, the south one from 8 to 16 towards the entrance hall, all by real steps over their whole sloping part.",[241,198,287,223]),
("machine-platforms",[C,D,R],"Six stone platforms, 2.5 over the floor, each carry a machine and have one flight of steps up. They are floor on top, solid below: draw the platform edge, open at its steps. The brief lists their tops as upper-level pieces that cross the floor (P96 to P101); nothing runs under them, so they need no dashed walls. Centres in map units, with the side the steps are on: (264, 197.6) south, (216, 183.2) south, (216, 200) east, (232, 200) west, (296, 200) east, (312, 200) west. The trace leaves the middle one ragged; it has the same shape as the others.",None),
("cornices-not-floor",[C,R],"All other upper-level pieces in the brief are cornices on walls and pillars, the tops of the machines, or the dome in the round chamber. None is a bridge or a gallery. The trim marks them not floor, except thin strips in the stair corridors, which nobody walks on either.",None),
("round-chamber-machine",[C,D,R],"The round chamber holds a domed machine about 3.8 map units wide with six discs around its foot, all solid. The trim cuts its top off, so the picture shows it hollow, with a small traced square in the middle: that square is no wall. Its floor is sunk about 1.1 below the ledge around it, with steps on the north side.",[211,163,221,173]),
("hidden-north-part",[C,D,R],"The game map does not draw the way north of the west wing (corridor, square room, corridor, round chamber) and shows a closed wall there. The data has it as walkable floor joined to the wing, behind door _5e0 at px (864, 784), so the trim shows it. The opening is about 1.8 map units wide, narrower than the corridor behind it.",[211,163,221,196.5]),
("pillars-in-wings",[C,R],"The small squares at map units (224, 200) and (304, 200) are pillars from floor to ceiling on a low plinth. The game map leaves them out. The trim cuts them off 3 over the floor, so they look like flat paving in the picture.",None),
("cells",[C],"The 14 small cells beside the short corridors lie behind the doors _5ek to _5ex. The trace leaves out most of the wall on the corridor side and some corners; the cells are plain rectangles in the picture, joined to the corridor by a short doorway.",None),
("entrance-hall",[C,D,R],"The exit z5e2 sits at px (1056, 850), on the south stairs. The floor in the data runs on past it to a cross hall at px y 922 to 934, open at both ends (x 1024 and 1088), where the data stops. The game map fades the corridor out before that hall. The trim shows it all; how much of it is drawn past the exit is for the drawing to settle.",[256,209,272,234]),
("back-wall-door",[C,R],"The trace leaves a gap in the north wall of the middle chamber at px x 1047 to 1065, where the data has door _neo behind the platform. No floor of this map lies behind it, and the game map draws the wall closed.",[261,195,267,198]),
("removed-shapes",[R],"The trim removes only ceilings, vaults, lintels and whatever stands more than 3 over the floor. No shape the game map draws is removed.",None)]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":{"box":b}} if b else {})) for i,f,t,b in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 194/2, Outer Horutoto Ruins (Lilac Tower), r0

## The trim

One trim, `halls`. The tower has one storey of floor, at three heights joined by stairs: 0 in the wings, 8 in the middle chamber, 16 in the entrance hall.

- `cut` 3 over the floor: ceilings, vaults and lintels.
- The six machine platforms (2.5 high, with steps) stay and are part of the target. The ground sealed inside their stone is `notfloor`.
- Cornices on the walls and pillars, the tops of the machines and the flanks of the dome in the round chamber are `notfloor`. Each box starts above the walkable floor of its area.

Cover passes: 99.6% of the target, 99.2% of the whole floor. No patch of floor is missing from the picture. The cover also counts 96 square map units of "unreached floor"; that figure follows the `notfloor` operations, and `extract floor` finds no floor that nobody reaches.

## Wall lines

The defaults stay. The sloping parts of the three stair corridors get no side lines. Changes to waist_yalm, reach_yalm, gap_yalm, ray_spacing_yalm, city_shortest_line_yalm and city_deepest_line_yalm did not bring them, nor did marking the cornices there as not floor. Their positions are in the handoff `stair-corridors-no-lines`.

## Remarks and findings

There were none in this round.

## Unsure

- The platform interiors count as `notfloor` because they are sealed in solid stone. Without that the whole floor fails the cover (96.6%).
- The north part, up to the round chamber, is not on the game map. It is shown because the data has it as walkable floor behind door _5e0.
- The south stairs and the cross hall go on past the exit. How much of it to draw is open.
- Door _neo in the north wall of the middle chamber: the data shows no floor of this map behind it. Its use is not known.
""")
