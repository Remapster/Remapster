# Review r0, map 9/15

The ticket is right: the exit to Promyvion - Vahzl has no name on the map. Two medium findings: the decorator adds the name and arrow, the cartographer the short way past the exit. The rest of the map is clean. F002 is fixed. F003 is withdrawn, as its spot is this exit.

## Why an exit and not a teleport

The stair corridor goes down to -64 and ends at (704, 960) in an open arch as wide as the corridor. The whole-zone view shows nothing beyond, and no passage to another map is listed there. The brief's spot (770, 1048) is set by hand and lies 11 px outside the corridor's south wall, which is solid.

## Routes

- Hall to the exit in the southwest, G-7, F-7, F-8, E-8: clear down to (704, 960), where the map does not say why the way ends. Raised.
- Hall to the west and east lifts, G-7, H-7, I-7: clear, both named.
- Hall to map 9/14 by the side stairs and the south walk, G-8, H-8, I-8, H-9: clear, both openings fade out.
- Hall to the two rooms north of it, G-6, H-6, I-6: clear.
- Hall by the east corridor to the row of rooms in the north, I-7, I-6, H-6, G-6: clear, doorways narrow as in the data.
- Northwest room to map 9/12 by the west corridor, F-6, F-7, F-8, G-8: clear; it crosses over the stair corridor, whose walls are dashed there.
- Northeast rooms to map 9/12 by the east corridor, J-6, J-7, J-8, I-8: clear.

## Unsure of

- That the zone line lies at the open end is read from the shape of the corridor. The data has no zone line there, and nobody tried it in the game for this review.
- The corridor's east wall runs 6 px beside the upper west corridor. Whether the faded way past the exit looks clean there shows only once it is composed.
- The walk along the hall's south wall lies past this map's data. I kept it, as settled in F001.
- The pit at -64 counts as walkable in the data, but no way down was found, so it stays a pit (W-12).

## Checks

- lint: its gap and loose end are the open end at (704, 960).
- reach: the two ways to map 9/13 it names are meant; the cartographer's handoffs say there is solid wall.
- drops: those with no line are at most 2 yalms high and short: two spots in the pit, and the posts beside the stage stairs.
- labels: the west lift's leader is in decor.svg, so the check does not see it.
