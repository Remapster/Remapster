# The Boyahda Tree, map 153/4: cartographer, round r0

There were no remarks and no findings.

## Drawn
- One floor, level 0, all natural ground, with two blocks of rock left out of it. All walls are natural lines, simplified from the traced ones. The floor's edge has the same points as the walls.
- Two ledges right across the way, at the north and the south crossing: drops of about 4 yalm.
- The way past the exit to Dragon's Aery and the way on to map 153/3, as floor in `context`.
- The tunnel to Dragon's Aery and the eastern tunnel to the north chamber are not on the game map, but the data has them.

## Moved or left out on purpose
- Traced lines wall-t6a26c, wall-t75620, wall-te96fc and wall-tfcc3c: they run round small ledges and bumps in the walls. The wall runs past or in front of them.
- The north wall of the north chamber and the blind gully in the east have no traced line in part. Both are closed along the edge of the floor.
- Level 1 and `walls-hidden` stay empty: the pieces of level 1 are ledges high in the walls.
- The drops that `svgq.py finish` still lists were not given lines: the tallest four lie along the way past the exit, where compose draws the walls, and the others are short steps at the foot of the walls. I read these from the list and the height map and did not look at each in 3D.
- The heights of the floor colours are left as mapgen sets them.

## Unsure
- The way to Dragon's Aery is set to "not covered". compose had dashed it, but it is the same cave as the tunnel before it.
- The bend of the way on to 153/3 was read off a view from above and is good to a few px.
- The bump that wall-tfcc3c runs round, at (1165,1067), stands about 1 yalm over the floor. I drew it as floor, without a line.
