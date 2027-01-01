# Review r1, map 9/15

The map has what the ticket asks for: the exit to Promyvion - Vahzl has its name and arrow, and the way past it fades out. F004 and F005 are fixed, and there are no new findings. Before, in r0, F002 was fixed and F003 withdrawn.

## Why an exit and not a teleport

The stair corridor goes down to -64 and ends at (704, 960) in an open arch as wide as the corridor. The whole-zone view shows nothing beyond, and no passage to another map is listed there. The brief's spot (770, 1048) is set by hand and lies 11 px outside the corridor's south wall, which is solid.

## Routes

- Hall to the exit in the southwest, G-7, F-7, F-8, E-8: clear; the way goes on past (704, 960), fades out, and the arrow and name say where it leads (F004, F005).
- Hall to the west and east lifts, G-7, H-7, I-7: clear, both named.
- Hall to map 9/14 by the side stairs and the south walk, G-8, H-8, I-8, H-9: clear, both openings fade out.
- Hall to the two rooms north of it, G-6, H-6, I-6: clear.
- Hall by the east corridor to the row of rooms in the north, I-7, I-6, H-6, G-6: clear, doorways narrow as in the data.
- Northwest room to map 9/12 by the west corridor, F-6, F-7, F-8, G-8: clear; it crosses over the stair corridor, whose walls are dashed there.
- Northeast rooms to map 9/12 by the east corridor, J-6, J-7, J-8, I-8: clear.

## Unsure of

- That the zone line lies at the open end is read from the shape of the corridor. The data has no zone line there, and nobody tried it in the game for this review.
- The walk along the hall's south wall lies past this map's data. I kept it, as settled in F001.
- The pit at -64 counts as walkable in the data, but no way down was found, so it stays a pit (W-12).

## Checks

- lint: its one gap, at (717, 960), is where the corridor's wall goes on past the exit, 6 px beside the upper west corridor. They are two corridors, so nothing is to be joined.
- reach: the two ways to map 9/13 it names are meant; the cartographer's handoffs say there is solid wall.
- drops: those with no line are at most 2 yalms high and short: two spots in the pit, and the posts beside the stage stairs.
- labels: the west lift's leader is in decor.svg, so the check does not see it.
