# Review r0 of map 72/12, Alzadaal Undersea Ruins, for the regeneration ticket

The cartographer followed `ticket-2026-12-31`. The outer walls of both low terraces are pale: `wall-t9fa99.2`, `wall-td132f.2` and `wall-101` in the north-west, `wall-t9222a.2`, `wall-te9fc1.2` and `wall-201` in the south-east. The ledges, the walls of the halls, the columns and the floor are as they were, and no red arrow is back.

The decorator's two older remarks still hold: no arrow at the ledges (`no-drop-low-hall`), and the four platforms are the stencil at the given places (`platform-stencil`).

I raised one low finding, for compose: at the four places where a pale wall starts at the ledge, about 2 px of full line stick out into it. It shows as a small dark dot. No role can mend it in the drawing.

## Routes

- Caedarva Mire (Map #2) to the north-west hall, by G-5, G-6 and G-7: open through all three door frames and down the stairs. The hall ends at the ledge and the balcony; the pale walls behind it now show that the terrace is out of reach.
- Caedarva Mire (Map #1) to the south-east hall, by K-9, J-9 and I-9: the same hall turned, open in the same way; the terrace is pale here too.
- From one hall to the other: no way on this map, as the handoff `two-halls` says. The game map shows none either.

## What the checks flag, and why it is no finding

- `reach` lists both exits and both terraces, all as meant. The door frames are narrow but open, and the terraces are out of reach.
- `doors` lists _203 and _204 without a line. They are openings in the corridors, as they should be. _20r and _20s lie far outside the drawn halls.
- `drops` lists steps of 1 yalm at the two corner platforms. The stencil shows the platforms.

## What I am unsure of

- **The same look on all twelve maps.** This sandbox has only this map, so I could not compare it with the others or with the Remnants.
- **The columns on the pale terraces.** They keep full lines, as the remark makes only the outer walls pale. F-03 by itself would make every wall of such a part pale. I raised nothing, as the remark ranks first.
