# Report: 63/3 Lebros Cavern, r1

There were no remarks.

## Findings
- F001, fixed: the four lava pools are drawn, each as one closed wall line with the floor cut out inside and no hole or pit mark. All four have one shape, turned as in the data. The way round each is open; its narrowest part is about 4 px between the lines.

## Drawn
- All tunnels and the four ring chambers as one natural floor, with natural walls from the traced lines of the trim `cave`. Gaps are closed and small jogs left out.
- Five blocks of rock inside the floor, each a closed line.
- The six passages, open, each with a short way past it.

## Moved or left out on purpose
- The three square lava sheets, and every line of the trim `lava`: they lie under the rock and are no walls.
- Short rock spurs at the walls and the sills and frames of the doors, which `drops` still lists.
- The ring chambers are in `floor-L0`, not `floor-L1`: people walk into them on one storey.
- The passages are set to not covered, so that all six look alike.

## Unsure
- The lava pools: the surveyor found an unseen floor over each, about 1 yalm under the ring, so people may be able to cross them. They are drawn closed, as F001 asks for the whole zone.
- The west pool has no lava surface in the data. It is drawn like the others.
- Whether the passages should be dashed instead: rock lies over them, as it does over the whole map.
- The ways past the passages run straight on. I did not measure the next maps' tunnels.
- `svgq.py doors` still reports a wall through door _1rf. The preview shows the way open there; I did not find what the check trips on.
