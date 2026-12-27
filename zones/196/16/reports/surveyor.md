# Gusgen Mines, map 196/16: surveyor's report, r0

One trim, `mines`. The map is one level of tunnels and chambers; no way lies over another.

## What is removed, and why

- The rock ceilings: everything more than 2.5 yalms over the floor.
- Four open sheds and three lookout towers in the chambers. Floor lies under them and the game map does not draw them.

## What does not count as floor

- Ledges high on the tunnel walls, behind the timbers (six boxes, each with a height range). The data counted them as floor, some even as level 0, which raised the cut there and left strips of wall over the tunnel edges. The heights have a gap: in the lower tunnels, for instance, the floor and its slopes end near 22.5 yalms and the ledges begin near 23. The boxes leave out the two ramps, where the heights would overlap.
- The roofs of the removed sheds and towers.

## Result

- Cover passes: 99.8% of the target, 99.6% of all floor. No patch of 20 square map units or more is missing. The largest piece still hidden, about 4 square map units, is the ground under the rubble heap in the eastern pond chamber.
- `tracing.waist_yalm` is 1.5, not 1: 13 lines in place of 21, loose ends 24 in place of 40, and slightly more length. At 1 the lines broke along several tunnels.

## Remarks and findings

None this round.

## Unsure

- The rubble heap stays. The game map does not draw it; whether it should show is for the editors.
- The pit in the western chamber is open in the data and plain floor on the game map. I did not check where it lands.
- About 110 square map units were taken out of the count as wall ledges. I viewed two of the tunnels from inside and judged the others by their heights.
