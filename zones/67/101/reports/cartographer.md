# Jade Sepulcher (67/101), cartographer, round r0

There were no remarks and no findings. There is no game map either, so the shapes come from the arena trim and the 3D view.

## What I drew
- The arena with its rim, and the north tunnel, as natural floor with natural walls.
- The gate in the north tunnel as two short built walls, with an opening as wide as the door `_1v2`.
- A wall line across the north end, at the tall double door. The data has neither a door nor an exit there.
- A wall line at each of the three palisade gates (east, south-east, south-west). The tunnels behind them have pale lines, as nobody can reach them (F-03).
- The tunnel sides in the gaps of the traced lines, along the edge of the arena picture.

## Left out on purpose
- The grassy ledge above the arena, its outer edge and the five balconies: nobody gets there, and their lines would cross the tunnels and the arena floor.
- The dark ring in the arena: it is walkable, with smooth slopes and no water in the data.

## Unsure
- The surveyor calls the tunnels covered ways. I drew solid sides, as in a cave, and no dashes. An editor may see it otherwise.
- The south-west tunnel stops where the data stops, at y 1193. I closed it with a pale line.
- Players may come in through the double door at the north end. If so, it still has no exit in the data, and stays closed here.

## Checks
`svgq.py finish` reports only the two short walls at the north gate, which are meant. All doors are open, and no drop beside walked floor lacks its line.
