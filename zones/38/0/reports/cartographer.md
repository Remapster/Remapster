# Apollyon 38/0, cartographer, round r0

No feedback and no findings were open. This map has no game map and no traced lines, so everything is drawn from the height map, the texture map and the 3D view.

## Drawn
- The island: natural floor with one closed rim (93 points), from the height map's edge, smoothed at 3 yalm. No way leads off it.
- North-west ruin (F-6, G-6): laid floor and its four diagonal walls.
- South-east ruin (I-9, J-9): laid floor.

## Left out on purpose
- The unseen wall, 14 to 37 px inside the rim all round: the rim stands for it.
- Lines at the platforms and their steps: 0.5 and 1 yalm high, people walk up, and there is no game map that draws them (W-05).
- The pillars: under 9 square yalms, so no walls (W-08). They are in the handoff as landmarks, with two lone pillars at (1281,717) and (1281,853) that the surveyor does not mention.
- The tops of both ruins: not floor.

## Checks
`svgq.py finish` lists these. I looked at each:
- lint: the four outer ends of the ruin's walls stand free.
- reach: the data has no exit at the rim, so it lists the whole island; the handoff marks that as meant (closed-island).
- drops: the 15 left are pillar bases of the south-east ruin and shrubs.

## Unsure
- Whether the rim should lie on the visible edge, as now, or on the unseen wall.
- Whether the laid floor should be plain squares; sand covers its edges in the game.
- The place of the exit to Al'Taieu (33), which was set by hand.
