# Report, 58/101, round r0

Only the stern changed: floor-1, floor-3 and wall-tc369d.

- **west-flight**: done, and checked in 3D. The landing at height 4.0 is floor now. The wall at x 1076 runs on down to the south wall at y 1630, so nothing is open to the east. The way past the landing is the wide stairs going north: floor-3 lies at x 974 to 1076, y 1560 to 1520, and fades out there. The foot in the west stays open to the north.
- **shut-door**: still met. A wall closes the corridor at x 855, with nothing drawn past it.
- The change on master (`title.json`) is not in this folder and was not touched.
- There were no open findings, so there is no `replies.json`.

## On purpose

- The rail at x 847 has no line of its own, as it stands about 10 px from the hull.
- The line at y 1556, x 922 to 974, is the north side of the west flight. It stays where it was, though the flight itself starts at about y 1563.
- `svgq finish` still asks to look at door `_1m6`. It starts at 9.4 yalms, far above this deck, so nothing is drawn for it.

## Unsure

- The decorator's shapes are not in this folder. Stair lines from the last run may still lead east out of the landing; the handoff says so.
- The last report guessed that 220/101 needs the same change at the stern. The remark says the two ships differ there, so I took that back. I have not seen 220.
