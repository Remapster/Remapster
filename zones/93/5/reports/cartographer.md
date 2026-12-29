# Ruhotz Silvermines, 93/5: cartographer, r0

First drawing. There were no remarks and no findings.

## Drawn
- Caves and tunnels: the traced lines, simplified, as natural walls. The ways to 93/0, 93/4, 93/6 and 93/14 are open and run on a short way.
- Great hall: west deck, bridge with its two abutments, hall floor, and four earth mounds the game map leaves out.
- East terraces: north, south and upper terrace, three landings, and the covered way under the upper terrace.

## Different from the game map, on purpose
- The mounds, the rock pillar in the south-west cave, the covered way and the edges between the flights of steps are added from the data.
- The edge of the west deck is straight, as its floor is planks; the game map draws it uneven.
- Between the hall and the south terrace the line follows the cliff, 6 to 8 px west of the plank edge the game map draws.
- The three gates under the west deck are shown by dashed sides below it, with the deck's edge solid above. They have no floor of their own past the gate, as it would cover the deck.
- The low humps in the south-west cave (about 1.4 yalm) have no line.

## Unsure
- Whether the three gates read clearly enough. `svgq.py doors` calls them shut, because the deck's edge runs above them.
- The steps in the east hall are only 6 to 8 px wide, so the lines beside them stand close together.
- That nobody can climb the mounds is judged from the height map (5 yalm up within about 3 yalm), not from the game.

## r1
- F001, fixed: the line between the second and the third flight of steps (`ledge-1`) runs on to y 999. Nothing else is changed. The brief's only change is this role's own handoff, now listed in it.

## r2
- F002, fixed: the sides of the way under the upper east terrace (`wall-20`, `wall-21`) are natural walls on `walls-hidden`, and its floor (`floor-13`) is natural ground. Nothing else is changed.
- Unsure: the ways behind the three gates under the west deck (`wall-12` to `wall-17`) are still thin `rm-s-trail` lines. F002 does not name them; if 93/3 and 93/7 have such gates, the style should be the same there.
