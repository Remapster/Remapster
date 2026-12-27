# Surveyor report, 132/0, r5

The cover passes on the new walkable data: `plateau` shows 98.2 % of its floor, `below` 100 %, all floor 98.2 %. The margin of `plateau` over the 98 % asked is small.

## What was wrong before

In r0 to r4 the walkable data held only a ledge at E-3. It was made again for r5 and now holds the plateau. The wall lines of `plateau` went from 5694 to 28954 px and follow the rock edges.

## The trims

- `plateau`: the operations are those of the original: only trees are dropped. Its `why` no longer names the Crag of Holla.
- `below`: only the hollow in the rock at I-7. The other eight targets of the original are out: the tunnels and cave mouths have no mesh left, and the Crag of Holla is not there. Its cut stands at a fixed height, -8, in a box round the hollow. It was -6 before, which left some of the low roof (91 % visible).

## Floor no picture shows

14 patches of 20 square map units or more. The ten with a place in the list are rock lying over other rock; the four smaller ones I did not look at. See `hidden-rock`.

## Unsure of

- The data now counts the rock and its tops as reached floor. The levels and the main floor height may come out too high for it. See `rock-counts-as-floor`.
- Many small pieces of level 1 lie along the gorges. I did not look at each.
- Rows 2, 3 and 6 of the table (M-7, I-12, E-3): not compared with the original.
- The brief calls three small ponds no water; the game map draws them. See `ponds-are-water`.

There were no remarks and no findings.
