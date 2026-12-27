# Decorator, map 200/2 (Garlaige Citadel), r0

No remarks and no findings were open.

## Drawn
- Stairs: the 16 flights the cartographer listed, each extent read from the texture and the height map, treads 4 to 5 px apart.
- Two one-way arrows at the broken flights, (1133,864) down to the east and (864,1235) down to the north.
- The exit label, Sauromugue Champaign: moved up off the grid line at y 448; its arrow now starts where the drawn road ends.
- No water, landmarks or place names: the game map shows none. The six holes are filled by compose and have no arrow (W-11).

## Unsure of
- **The arrows are smaller than the rule allows.** L-06 wants a stencil in its own size, but at 112 x 40 px it runs through the walls of these 12 px corridors, against E-09. Both are drawn at 42 %. The reviewer decides; how to go back is in handoff.json.
- `svgq.py reach` reports a gap under 4 px beside the holes near (822,1125). It is the cartographer's floor, in a short dead end, and I left it.
