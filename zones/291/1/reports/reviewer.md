# Review r0 of map 291/1 (Reisenjima)

All 39 cells looked at. Four findings: three medium, one low.

- The south bridge at (784, 1548) has collapsed in the game but is drawn whole. The surveyor's handoff `bridges` says it carries the path; the texture, heights and 3D view say otherwise. It takes two findings, as the bridge is the cartographer's and the footpath the decorator's.
- The stone gate at the shrine looks like a closed bar across the way, and the retaining wall beside the steps leaves half their width open.

## Unsure

- Where a river ends away from the floor, its water stops at a straight edge, while its bank lines taper. The game map lets the rivers fade out. The style guide has no rule for it, so I raised nothing.
- Whether people can really cross at the broken bridge. The walkable floor joins both banks there, but I could only read the data, not try it.
- The domes: a paper ring with a flat brown shape inside. The game map has a soft dark blot with no ring. The brown is near that of a pit (W-12). I raised nothing, as L-01 allows an outline with inner shapes; an editor may want to decide.
- The small dark blot at (1054, 807) has no dome in the data. It follows the game map alone, as the decorator says.
- The wood is drawn with palms, as there is no bamboo stencil. A stencil for bamboo would suit this map.
- The ruin's walls are crowded at normal size. They follow real drops, so I raised nothing.

## Tools

- lint lists 65 loose ends: retaining walls, terrace walls and river ends that do end in the open.
- doors lists _831 and _832: both lie in the water, with no wall to open.
- drops: 3114 undrawn ones are listed. I looked at where the tallest and the longest lie: river banks inside the drawn channel, dome rings, the ruin, the gate, torii and boulders. I did not go through them all.
- decor-check lists the footpath on ledges and bridge sides, and the domes over the river banks: both meant.
