# The Sanctuary of Zi'Tah (121/0), cartographer, r1

A new drawing from the walkable floor and the traced wall lines. There was no feedback.

**Round r1.** F010 is fixed: ledge-3 is the bank between the junction and the way from Dragon's Aery, which r0 drew as level floor. That exit is now cut off from the rest of the map, as in the data. The pit beside it gives way by about 2 px. Nothing else changed.

**Drawn.** One floor for the whole forest, its natural walls, two ledges in the northern arm, one at the way from Dragon's Aery, the outline of the guard house, and a short way past each of the five exits. `svgq reach` reaches four exits; the one to Dragon's Aery is cut off by the bank.

**How.** The walls follow the edge of the walkable floor; roots and small nooks are left out. Walls keep the id of the traced line they run along where there is one; a few merge several traced lines under one id.

**Kept from earlier runs.**
- F001: floor shows between ledge-1 and the outer wall.
- F002: narrow ways are widened to about 10 px, 8 px at the tightest.
- F003: the crystal pits are bays of the wall, with a clear way past each.

**Moved or left out on purpose.**
- The walls of narrow ways lie up to 3 px outside the data's floor.
- The raised banks nobody reaches are land, not floor, as on the game map. The brief suggests drawing them as floor.
- The three small pools in narrow ways are drawn as floor.
- The low fences of the outpost are left out.
- The way past three exits (Dragon's Aery, The Boyahda Tree twice) runs straight; the data turns a corner there.

**Unsure.**
- Whether players drop down the bank at ledge-3 in the game, from the Dragon's Aery side.
- Whether the raised banks should be floor after all.
- Three ways end open where the data ends, at (1052, 904), (1341, 1032) and (733, 1272). They could be dead ends to close.
- Whether the two ledges in the northern arm are wanted; the game map has one line on each side.

**Checks.** `svgq lint` names seven loose ends: the six at the three open ways and the end of ledge-2. `svgq reach` names the inside of the guard house as an island and the exit to Dragon's Aery as cut off. All are meant. `svgq finish` still lists many drops without a line; the ones I looked at are roots, pit sides and the soft banks beside the walls. I did not check each one.
