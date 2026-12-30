# The Sanctuary of Zi'Tah (121/0), cartographer, r0

A run for a regeneration ticket. I went on from the finished drawing and changed only what the two new remarks ask for.

**close-dead-ends: done.** The three dead ends in H-7, J-8 and F-10 are covered ways from their mouths on, with the points of the remark: floor in the colour of the land (floor-7, floor-8, floor-9) and one dashed line round each (wall-8, wall-9, wall-10). The solid walls and the ordinary floor end at the mouths, and no line crosses a mouth. Before the mouths nothing moved, except that the last piece of wall now runs to the mouth's corner, less than 1 px off its old line.

**crystal-pits-filled: done.** The four pits are closed lines with `data-pit="1"` (wall-4 in E-8, wall-5 in G-8, wall-6 in G-10, wall-7 in I-10), and compose fills them brown. The walls end on them on both sides, so no line is drawn twice. The side toward the way keeps its old points, so each way past is as wide as before. The part of the first pit under the fallen trunk is still floor.

**The ticket (#277).** The trees and crystal clusters are the decorator's. Nothing in the drawing had to change for them.

**Kept from earlier runs.** F001, F002, F003 and F010: none of those lines moved, apart from the pit sides described above.

**Unsure.**
- The side of each pit toward the bank. My folder does not have the decorations with the lines pit-1 to pit-4, so I closed each loop there by the texture map and the wall's two ends. It may differ from the old line by a few px.
- The first pit is drawn smaller than it is in the pictures, because the floor under the trunk stays.
- Whether players drop down the bank at ledge-3 in the game (open since the last run).

**Checks.** `svgq lint` names one loose end, that of ledge-2, which is meant; the six at the dead ends are gone. `svgq reach` is as before: the inside of the guard house is an island, and the exit to Dragon's Aery is cut off by ledge-3. Both are meant. I looked at the preview of all seven places and of the whole map. I did not go through the list of drops again.
