# Gustav Tunnel, map 212/2, round r0 (regeneration ticket)

## Remarks
- **hollows-with-water**: done. `data-pit` is off wall-1 to wall-14, so compose no longer fills them brown. Their lines have the same place and size, with no floor inside. The handoff asks the decorator for the pond colour (rm-f-pond) in each and takes back what the older handoffs said about dry pits.

There were no findings.

## Also changed
- 14 boulders that stand free in the caves now have a closed outline with bare paper inside (wall-15 to wall-28), after the rule of 2026-12-30 for free-standing rocks in caves (W-08). They are 12 to 15 px long and about 3 to 4 yalm high. The last run had left them out as low mounds.

## Left as it was, on purpose
- All other walls, the floor's outer edge and the passage to map 212/1.
- Low mounds and round rocks of about 5 px have no line.
- The narrow shelves along the walls of the steep tunnels (G-7, H-7 and others like them) have no line of their own: they are up to about 10 px wide and the game map draws none.

## Checks
- `svgq finish`: lint, reach and doors are OK. `drops` still lists 37 places with no line near, the tallest 2 yalm. Those I looked at are rock banks and shelves at the foot of the walls, and round rocks of about 5 px. I did not look at each.

## Unsure
- Whether a player can climb a boulder. The sides are steep in the height map, but the floor data runs over them. If an editor finds that people walk over them, wall-15 to wall-28 and their holes in the floor go.
- Some shelves stand 2 to 4 yalm over the tunnel floor, more than the 2 yalm of W-05; I took them as steep banks.
