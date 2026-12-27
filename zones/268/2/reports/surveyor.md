# Report, map 268/2 (Sih Gates), r1

**The cover passes: 0.9954 of the reached floor shows (goal 0.98). The trim is the one of r0, unchanged.**

## What changed since r0

In r0 the data counted no floor of this map as reached, so the cover measured 0 of 0 and failed. The same trim (same checksum, cover runs 5 and 6) now passes, because the floor data the tools read was made again between the two runs: 5197 square map units now count as reached. The surveyor did not do this. The round's message says no inputs changed, and `brief.md`, `frame.json` and `walkable.geojson` in this sandbox still describe the old state with no floor. They should be made again for the later roles.

## The trim

One trim, `caves`. Every cut removes cave roof only, at a fixed height by box.

- Upper caves, floor about 10. Large hall, about 0. Southern basin, about -6.5. High dead end, about 20. Low dead end, about -10.
- The ramps between them are cut in steps, as their roofs are only about 6 yalms over the floor. This is why there are so many operations.
- `above` could not be used in r0 without reached floor. It might now do the same with fewer operations. I kept the fixed heights, as they pass and a changed trim moves the ground under later roles.
- No `scenery`, no `notfloor`, no `tracing`.

"Floor no picture shows" lists no place of 20 square map units or more. The preview traces 19 wall lines round the caves (6 in r0).

## Unsure of

- The southern basin: the game map draws water, the data has only a bed, which it counts as not reached.
- What the two dead ends with markers lead to.
- The 31 small raised pieces of level 1: probably rock tops and ledges. Not looked at one by one.
- Slight notches in the ramp sides from the stepped cuts.

There were no remarks and no findings.
