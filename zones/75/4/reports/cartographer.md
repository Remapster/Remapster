# Report, map 75/4, round r1

**F002, fixed.** Every doorway is now one wall with an 8 px gap, as on the other maps of the zone. The corridors run on up to 6 px to the chamber's wall, chambers side by side share one wall, and corridor pieces meet at one cross wall. The floors follow. There was no feedback to answer.

**Drawn.** The whole map: 14 square halls, the two big halls and the corridors, as one connected floor on level 0. All walls are built and straight. The outline is ruled from the traced lines, with the small notches at the pilasters left out. The walls have new ids, not the traced ones. The east half mirrors the west half, as in the data.

**Different from the game map on purpose**
- Doorways are 8 px wide, not as wide as the corridor (R-06). The 8 px is the width the brief gives for the two doors and the surveyor for the others.
- The two walls the data has at each doorway, 4 to 6 px apart, are one line (F002). Otherwise halls and corridors are at their true size and place.

**Moved.** The facing walls of the chambers side by side went 3 px each to one shared line at x 864 and x 1184. The end walls of the corridors went 2 to 3 px where two pieces meet, and up to 6 px where they end on a chamber.

**Left out**
- Eight free-standing pillars, which the game map does not draw.
- The niches of the three shut doors.
- Steps of 1.0 to 1.5 yalms at the feet of the wall columns, which `svgq.py finish` lists as drops.

**For the decorator.** Five flights of stairs and three teleporters; their places are in the handoff.

**Unsure**
- `svgq.py doors` says "no line" at the doors _23t and _23u: their gaps are now 3 px beside the doors, in the middle chamber's walls. Both are open.
- The pillars are close to the 9 square yalm limit of the style guide. They could be drawn if the editors want them.
- The floor between the door frames measures about 6 px (3.4 to 3.8 yalms) in the height map, a little less than the 8 px drawn.
