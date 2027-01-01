# Den of Rancor, map 160/6, round r0

## Remarks and findings
- **ticket-2026-12-31**: done. The water in the north-east, in the east tunnel and past the exit is cut out of the floor along its edge in the floor data, slightly smoothed. The west shore, where people wade in, has the lighter line (`data-landing`). The banks have the thin water line. No line crosses the way to Cloister of Tides. The fill is the decorator's.
- **The hollows west of it**: the four of about 23 to 54 square yalms are ponds with a light shore line. The two of about 9 square yalms stay plain floor: in the preview they were only specks.
- **F001**: fixed. Both sides of the way past the exit fade over the same stretch.
- **F002** is the decorator's. The middle of the way at its end is about x 1216.

## Moved or left out on purpose
- The two niches, at (985, 950) and (1098, 1062), are left out now: W-05 of 2026-12-30 leaves out burrows nobody can enter, also where the game map draws them. The ticket did not ask for this.
- The ends of the two sides past the exit differ by 8 px, so that they fade alike.

## Checks
I looked at the preview of the whole map, also with a trial fill in the water, which is removed again. `svgq finish`: lint, reach and doors are OK. Reach names one island, the small bank at the north wall, which only water cuts off; it is marked as meant. One check is not OK:
- drops: one of 1.2 yalms at about (1211, 823), past the end of the drawn way.

## Unsure
- W-12 asks for a closed wall line round a pond. These ponds lie nearly level with the floor, so I used the lighter shore line of S-04. A reviewer may want the darker one.
- Whether the two smallest hollows should be ponds too: the data has water in them.
- Whether people can climb from the water onto the banks. The data says 1 to 3 yalms; nobody has reported trying it.
