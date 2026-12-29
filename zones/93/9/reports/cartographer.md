# Report: 93/9 Ruhotz Silvermines, r0

There was no feedback and no finding.

- **Walls**: all natural (`rm-s-wall`), since the ground is rock everywhere. The four traced lines keep their ids but were redrawn along the rock edge. The bays at the hall's west and east sides are in, and the false step at (1089, 1116) is gone.
- **Floor**: one level, natural ground, with the rock inside the ring of tunnels left out.
- **Passages**: west to 93/8, east and south to 93/10. All are open, each with 32 px of floor past the edge in `context`. The game map closes them with rounded lines.
- **Left out on purpose**: timber frames, the thin fence and boards in the hall, damp patches, the rock pile in the south passage.

`svgq.py finish` found nothing open. The one drop it lists "just off" a line, at (1109, 1119), is a timber frame.

## Unsure

- The rocky slopes in the hall's two north corners rise about 2.5 yalms. The data counts them as walkable with no drop, so they have no ledge.
- compose dashes the walls of the south passage past the edge, but not those of the other two. In the view of the whole zone another tunnel seems to lie over the way there, so I left its choice.
- Rock piles stand in the passages. I followed the brief, which lists all three as passages.
