# Cartographer's report, map 274/2, round r0 (regeneration ticket of 2026-12-31)

## Remarks

- **corridors-as-wide-as-map-1**: done. All corridors are 14 px wide on the same middle line, and all 33 chambers are 48 px across (floor-13 to floor-25). In F-4 the walls are now at y 469 and 483. The short way past the exit in L-8 is 14 px wide too. Doorways stay 12 px.
- **ticket-2026-12-31**
  1. Corridors and chambers: done, as above.
  2. The name "Ra'Kaznar Inner Court" at the Elevator in I-8: the decorator's, not done here.
  3. The recess at the west hall's west door: done, see F003.

## Finding

- **F003**: fixed. The wall steps out to x 514 from y 1021 to 1083, with floor in it. The doorway moved west with it and is still 12 px wide.

## Good to know

- The outlines of the halls, the diamond halls and the lift platforms are as before, but for the recess. At the diamond halls the slanted walls run on 2 px to meet the narrower corridors.
- At each doorway the wall steps in by 1 px on each side, from 14 to 12 px.
- Checks: no loose ends, all floor in one piece, no door shut. `svgq finish` still names three lift and gate boxes and 35 small drops. The tallest, at the crosses in the diamond halls, are meant to have no line.

## Kept from the last run

- A wall with one door parts each of the four inner halls; the game map leaves it out.
- The wall masses in the middle of the hall walls are drawn, as people walk round them.
- No line stands round the red crosses in the diamond halls: people walk across.

## Unsure

- `walls.svg`, the traced lines, was not in the folder. I worked from the drawing, the texture map and the walkable floor, and could not compare with the traced lines.
- I did not see 274/1; its measures are taken from the remark.
- The walkable floor stops at x 521, so nobody walks in the new recess.
