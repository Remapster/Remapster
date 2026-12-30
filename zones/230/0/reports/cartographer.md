# Southern San d'Oria, 230/0, cartographer, r1 of the regeneration run

## Round r1

- **F042**: fixed. The gate's walls beside the way to Northern San d'Oria are drawn (wall-46, wall-47), so its two wings are closed. Their outline and floor stay, as on the game map. Nothing else was changed in this round.

## Round r0

Two places were redrawn after new remarks. The rest of the last drawing is unchanged.

## The remarks

- **tanners-walkway-steps**: done. The walkway's edge has the steps of the game map, at the points the remark gives. The guild's wall is drawn 3 to 5 px nearer the street than on the game map, so the ends meet it at (510,964) and (597,1051) instead of (505,968) and (594,1055).
- **tavern-front-closed**: done. The front is one unbroken line from (1424,758) through the room's south corner (1431,751) to the balcony's inner corner (1475,707). The remark starts the line at (1431,751), but the opening it names at the south end lies between there and (1424,758), so a short wall closes that too (wall-45). The balcony's two corners moved by 1 px, so that the lines share their end points.
- **tanners-one-room**: kept. Rooms 326 and 327 are one outline, open at the doors. Its sentence on the walkway is replaced by tanners-walkway-steps.
- **keep-arcade-ways**: kept, nothing changed there. Three ways under each arcade, between dashed lines.
- **keep-victory-openings**: kept, nothing changed there.

## Earlier findings

There were no open findings in r0. None of the lines of the fixed ones was changed, except the Tanners' walkway (F029): it has no stray bits.

## Moved or left out on purpose

As in the last run:

- Buttresses, benches, planters, stalls, the monument and porch posts have no lines. The buttresses beside the two Ronfaure gates are drawn, as on the game map.
- The street wall at the Tanners' Guild is one straight line, up to about 2 yalm off the wall in places.
- The stables are gold on the game map, so room 328 has no outline.
- The auction hall's front is one straight line, without its niches.
- The low wall before the raised strip on the way to the Residential Area is left out.

## The checks

- `reach`: all four exits are reachable. The tavern is now an island, as the remark asks, and so are the gate's two wings (F042). The other islands are small corners beside room outlines, as before.
- `doors`: _6el and _6en are new as shut, and are meant. The rest are the "no line" doors of the last run.
- `lint`: the 12 loose ends are ledges and stair walls that end in the open.
- `drops`: 13 without a line, at most 1.6 yalm. I read the list, but did not look at each place again.

## Unsure

- The gate's wings have full lines and the floor colour, as on the game map, though nobody gets in.
- The tavern now shows no way in. That is what the remark asks for, but a player cannot see where to enter.
- Lawns in the natural ground colour inside built walls.
