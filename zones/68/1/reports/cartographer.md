# Aydeewa Subterrane, map 68/1, r0 of the regeneration run

There were no open findings. Two remarks were new; both are done. Three ledges are added, and nothing else in the drawing is changed.

## Remarks

- **ramp-foot-ledges**: Done. ledge-2 runs from (1051, 1050) by (1057, 1051) to (1063, 1052), ledge-3 from (1125, 1114) to (1124, 1127), each from wall to wall with floor on both sides. The height map L0 agrees: the floor falls by about 1.0 to 1.6 yalm within 1 to 3 px at each foot, at or over the climb of 1 yalm; rock bulges hide part of the step in the map. The simulated walker has a drop of 1.9 yalm at both, and the remark says it was tried in the game.
- **bank-upper-step**: Done. ledge-4 runs along the points of the remark, inside ledge-1, which is unchanged. Its last point is (994, 1135) in place of (993, 1135): at 993 the end lay under 6 px from the cave wall, so compose took it as joined and drew it blunt. Now it tapers and reads as open.

## Moved or left out on purpose, and what later roles must know

- **walls-from-floor**: The walls follow the edge of the walkable floor, simplified, not the traced lines, which cut corners by 3 to 5 px in places. The traced ids are kept. The gap in the tracing on the north wall of the great cave near (958, 1055) is closed.
- **ways-not-on-game-map**: Two ways are drawn here that the game map does not draw: from the north cave down to the great cave, and from the south-east cave down to the great cave. Both work downward only: a ledge crosses the foot of each (ledge-2, ledge-3, see ramp-foot-drops).
- **ramp-foot-drops**: Remark ramp-foot-ledges: ledge-2 (middle (1057, 1051)) and ledge-3 (middle (1125, 1120)) cross the foot of the two steep ways from wall to wall, with floor on both sides. Tried in the game: people get down and never back up. Each needs a red arrow (E-09), small, as the ways are 12 to 13 px wide: at ledge-2 pointing south, at ledge-3 pointing west, both into the great cave.
- **bank-ledge**: The raised bank has two ledges. ledge-1 is its lower step, 1.5 to 2 yalm; its north-west end is open on purpose, as the bank runs out there into a gentle slope that people walk up from the west. ledge-4 is its upper step, about 2 yalm in the north and lower toward its open south end near (994, 1135), where a gentle slope leads up to the top. So neither needs a red arrow.
- **one-way-sills**: Three sills between the halls work one way, 1.5 yalm in one step: from the great cave into the west chamber (ledge-t86552), from the north-east chamber into the north cave (ledge-t329bf), from the south-east cave into the north-east chamber (ledge-tb9dca). People drop to the north-west at each. The surveyor's note spurs-at-mouths calls these lines stray and the mouths open; that is wrong.
- **east-exit-one-way**: svgq.py reach finds the exit z1wk not reachable from z1wm. That is right for walking alone: the north-east chamber is entered from the south-east cave by a drop, and left by a drop into the north cave or by the exit. The way round from z1wm is: great cave, the long south ramp at (1100, 1240), south-east cave, drop, north-east chamber, exit. The two short ramps out of the great cave do not lead up.
- **north-cave-by-drops**: svgq.py reach reports the north cave as an island since ledge-2 is drawn. That is no mistake: people drop into it from the north-east chamber (ledge-t329bf) and drop out of it into the great cave (ledge-2). It is reached floor, so its walls keep their full strength (F-03).
- **west-pond**: The pond has its rock wall in the north and the thin water edge toward the floor in the south, and no floor in it. The water fill goes up to both.
- **pit-platform**: The pale square is the stone platform, laid floor with straight edges and no wall lines: its sides are steps people walk up. Only the four corner blocks are about 1.5 yalm high. Steps lie on all four sides. The basin in the middle, about (1048, 1112) to (1064, 1128), is left as floor because it goes down in low steps; the surveyor calls it no floor, and the brief is unsure about water in it. It needs a landmark to make sense.
- **great-cave-clutter**: The six large pillars are drawn as small closed outlines with no floor inside, wall-2 to wall-7. The thin broken pillars of about 4 px, the fallen trunks and the shallow hollows have no lines: they are small, and the report of drops names them. That holds for the fallen trunks at (982, 1082) and (1066, 1157) too: they are 2 to 5 px thick.
- **east-terrace**: The low terrace in the north of the east cave has no ledge. Its front drops 1.5 yalm in one go only at its west and east ends, each about 10 px long; between them it goes down in two steps of about 0.75 yalm that people walk up. The note of r0 gave 1.1 yalm for the ends, which was too low.
- **ways-past-exits**: The ways past both exits stop about where the game map stops, 31 to 34 px past the zone line. The data goes on round a bend at each. So the marker zone_2 at (1333, 916) lies past the drawn floor. Both ways are set as not covered, so that they look alike.

## What changed in the notes

- The note height-tone is taken out. With ledge-2 and ledge-3 drawn, the north cave and the south-east cave get their own lighter tone in the preview, like the north-east chamber.
- The note east-exit-one-way named "ramp" for the way up from the great cave. Only the long south ramp goes up, and it says so now.

## Checks

- `svgq.py finish`: the doors are clean. The two loose ends are the open ends of ledge-1 and ledge-4, both meant. What reach reports is meant (east-exit-one-way, north-cave-by-drops).
- Ten drops have no line: fallen trunks, the platform's corner blocks and the steps of its basin, and a trunk end by the south wall near (1022, 1176).

## Unsure

- Whether the two steep ends of the terrace in the east cave (1.5 yalm, about 10 px each) should have short ledges.
- Whether the way past the east exit should go on to the marker zone_2 at (1333, 916). The game map stops before it.
- Whether the basin in the platform is water, a pit or plain floor.
- The brief and the surveyor's notes name one trim, `cave`; the files here are L0 and L1. All heights in this report are from L0.
