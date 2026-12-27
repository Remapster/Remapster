# Aydeewa Subterrane, map 68/1, r1

## Findings

- **F004**, fixed: You are right; I had taken the three lines for strays. Each sill is one step of 1.5 yalm, over the climb of 1.0. All three now have a ledge from wall to wall on their traced lines, drawn on to the corner. The exit z1wk can now be reached from the other exit only by a drop; the handoff east-exit-one-way says so.
- **F006**, fixed: The six pillars are closed rm-s-wall outlines, 9 px wide, on the rings of the height map, with the floor taken out. The thin posts stay out.
- **F003**, fixed: The same six pillars as in F006, drawn once: closed outlines with no floor inside. My handoff great-cave-clutter was wrong to call them small and is corrected.
- **F007**, fixed: The outer edge of the bank drops 1.5 to 2 yalm within about 1 yalm, more than the 1.1 I gave in r0. It has one line from the wall near (992, 1151) round to (981, 1102). There it ends in the open, because the bank runs out into a gentle slope where people walk up.
- **F008**, fixed: The pond's edge toward the floor is now rm-s-water_edge, and the cave wall behind the pond stays. Its west end moved 2 px so that it does not poke through the cave wall.

## Moved or left out on purpose, and what later roles must know

- **walls-from-floor**: The walls follow the edge of the walkable floor, simplified, not the traced lines, which cut corners by 3 to 5 px in places. The traced ids are kept. The gap in the tracing on the north wall of the great cave near (958, 1055) is closed.
- **ways-not-on-game-map**: Two ways are open here that the game map does not draw: the ramp from the north cave down to the great cave, and the ramp from the great cave up to the south-east cave. The walkable floor runs through both.
- **west-pond**: The pond has its rock wall in the north and the thin water edge toward the floor in the south, and no floor in it. The water fill goes up to both.
- **pit-platform**: The pale square is the stone platform, laid floor with straight edges and no wall lines: its sides are steps people walk up. Only the four corner blocks are about 1.5 yalm high. Steps lie on all four sides. The basin in the middle, about (1048, 1112) to (1064, 1128), is left as floor because it goes down in low steps; the surveyor calls it no floor, and the brief is unsure about water in it. It needs a landmark to make sense.
- **great-cave-clutter**: The six large pillars are drawn as small closed outlines with no floor inside, wall-2 to wall-7. The thin broken pillars of about 4 px, the fallen trunks and the shallow hollows have no lines: they are small, and the report of drops names them.
- **east-terrace**: The low terrace in the north of the east cave has no ledge. Its front drops 1.5 yalm in one go only at its west and east ends, each about 10 px long; between them it goes down in two steps of about 0.75 yalm that people walk up. The note of r0 gave 1.1 yalm for the ends, which was too low.
- **ways-past-exits**: The ways past both exits stop about where the game map stops, 31 to 34 px past the zone line. The data goes on round a bend at each. So the marker zone_2 at (1333, 916) lies past the drawn floor. Both ways are set as not covered, so that they look alike.
- **bank-ledge**: ledge-1 is the steep edge of the raised bank, 1.5 to 2 yalm. Its north-west end is open on purpose: there the bank runs out into a gentle slope, and people walk up it from the west. So it needs no red arrow.
- **one-way-sills**: Three sills between the halls work one way, 1.5 yalm in one step: from the great cave into the west chamber (ledge-t86552), from the north-east chamber into the north cave (ledge-t329bf), from the south-east cave into the north-east chamber (ledge-tb9dca). People drop to the north-west at each. The surveyor's note spurs-at-mouths calls these lines stray and the mouths open; that is wrong.
- **east-exit-one-way**: svgq.py reach finds the exit z1wk not reachable from z1wm. That is right for walking alone: the north-east chamber is entered from the south-east cave by a drop, and left by a drop into the north cave or by the exit. So the way round is great cave, ramp, south-east cave, drop, north-east chamber, exit.
- **spurs-are-sills**: The three spurs of spurs-at-mouths are real drops: at (919, 1054), (1111, 989) and (1175, 1053) the height goes from 25.3 to 26.8 yalm, or -2.7 to -1.2, in one step.
- **height-tone**: The north-east chamber is now lighter, because its ledges close it off. The north cave and the south-east cave lie at nearly the same height, about 25 to 27 yalm, but still have the tone of the great cave at -2, since ramps join them to it. So the chamber looks higher than its neighbours by much more than the 1.5 yalm it is. This belongs to F001; no line in the drawing is wrong there.

## Unsure

- Whether the two steep ends of the terrace in the east cave (1.5 yalm, about 10 px each) should have short ledges. In r0 one looked like a stray hook.
- Whether the way past the east exit should go on to the marker zone_2 at (1333, 916). The game map stops before it.
- Whether the basin in the platform is water, a pit or plain floor.
