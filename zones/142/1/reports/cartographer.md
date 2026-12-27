# Yughott Grotto (142/1), round r0 of the run of 2026-12-27

There was no feedback and no open finding. The ticket asks to bring the drawing to today's style guide.

## Changed
- Eight more rocks have a closed ledge, `ledge-12` to `ledge-19`: near (1322, 885), (1266, 944), (1234, 912), (1173, 970) and (1142, 938) in the great cave, (1494, 726) and (1489, 784) in the north-east cave, (976, 1134) in the middle cave. They are 15 to 20 square yalms and people cannot walk up them. W-05 wants a line there, and W-08 leaves out only what is under 9 square yalms. F002 had said they may stay out because they are small; small outlines are now drawn thinner and stay open.
- Three pillars, `wall-4`, `wall-6` and `wall-7`, have their size in the data again, 5 px in place of 3, in the wall and in the floor. At 3 px they closed up to dots.

## Checked against the style guide, left as it was
- Walls and floors: all ground is rock, so all lines are natural and the floor is natural ground. The wall and the floor's edge share their points.
- Exits: all three are open, with only floor in `context`, about as far as the game map draws it. compose dashes their sides because rock lies over them (E-02); I did not overrule it.
- Holes and pits: none found. The closed shapes in the floor are rocks and pillars, and the dark patches are pools, so nothing has a hole or pit mark.
- Labels are the decorator's. Ghelsba Outpost still runs across the pool cave at its starting place (handoff `outpost-label`).

## Moved or left out on purpose
- Thin rock spurs are closed up a little, so that their two sides read as one line.
- The dead-end side tunnel east of the pool cave is drawn, 2 to 3 px wider than the data. The game map leaves it out.
- Traced lines dropped: `wall-tb0e38` (inside the west pool) and `wall-tbc0ef` (bank of the east pool). `wall-tf47fd` is part of `wall-t93346`.
- The pillar near (1460, 756) has no line: under 9 square yalms, and not on the game map.

## Checks
- `lint` and `doors`: nothing found. `reach`: all three exits reachable; the twenty islands are the tops of the rocks, on purpose.
- `drops`: 12 short drops beside walked floor have no line within 2 yalms, none longer than about 3 yalms. By their positions they lie at the cave walls, the exit tunnels and the bank of the east pool. The tallest, 2.5 yalms near (1176, 949), is at the foot of the rock spur, whose line runs close by.

## Unsure
- East pool, box 1256,900 to 1302,926: left as plain floor, as the game map shows it (M-03). But the texture shows the same dark water as in the west pool, the surveyor calls it a pool, and nobody walks there. If it is to be water, its floor must be cut out first.
- Whether the editors want all twenty rocks, which the game map leaves out.
- The dashed sides of the exits: the game map draws them solid.
- Tone: heights not set, so the caves show almost one colour although the floor climbs about 28 yalms.
