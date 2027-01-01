# Dangruf Wadi, 191/1: cartographer, r0 of the regeneration

## This round
- **rock-notches**: done as the remark says. The wall runs straight across the mouth of the notch at I-8, H-8 and J-10, and the floor ends there. The height map shows the shelf, about 4.5 yalms up behind a steep face, at all three. The ways keep their width. The handoff side-spurs is gone.
- **Free boulders (ticket, W-08)**: 107 have a closed outline with bare paper inside (wall-1 to wall-107). All ten places the ticket names are among them.
- **Rocks beside the pools (not in the ticket)**: 16 more outlines (wall-108 to wall-123), one rock at each large pool and two at each small one. They are as tall as the boulders or taller, and nobody gets onto them, so W-08 and F-05 ask for the same.
- The ten pools are unchanged, and so are all other walls, the ledges and the ways.

## Why 107 and not about 60
The surveyor's cut takes the top off many boulders, so the height map has only an empty spot there. The uncut texture map (texturemap.full) and the 3D views show a rock at those places.

## How they were drawn
- The outline is the foot of the rock in the height map, made simple and without dents. The pool rocks are by eye from the uncut texture map.
- Left out on purpose: smaller rocks (foot under 60 square px, most of them 9 to 9.5 px across), the low pale mounds, and the puddles.

## Checks
- `svgq.py finish`: lint, reach and doors are OK. Reach names only what the handoffs say is meant.
- Drops beside walked floor with no line: 15, where the last run had about 1270. They are 1.2 to 1.3 yalms long and at most 1.9 yalms high. I did not look at each one.
- No rock covers a marker of the brief or touches a wall, and none lies over a pool.

## Unsure
- The limit at about 10 px is close: the smallest rocks drawn are 9.5 to 10 px across, and the largest left out are about 9.5 px.
- compose draws outlines over 16 px with the thick line (W-01), so a few boulders of 17 to 19 px look heavier than their neighbours.
- The pool rocks may already be landmarks in the decor, which I cannot see. The handoff pool-rocks asks the decorator to take such a landmark out.
- From earlier runs: the pool outlines are by eye, to about 1 or 2 px. The small puddles have no hole.
