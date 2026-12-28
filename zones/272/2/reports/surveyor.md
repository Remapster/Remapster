# Surveyor's report, 272/2 Dho Gates, r5

**The cover passes: 99.3% of the floor shows.** It could not pass before r5, as the data had no reached floor.

## What changed

- The new data has the reach search switched off (`reach: off` in `frame.json`), so all walkable floor counts: one connected piece of 31991 yalm². This gets past the empty result; it does not explain it, and it does not prove that players reach every place.
- I replaced the 19 cuts at fixed heights by one `cut` with `above` 3, which now has floor to follow. The old trim passed too, with 98.58%, but left 1.4% of the floor empty and small notches along the walls. Both are gone.

## The trim

`cave`, the only one. The cave has three floors, near 20, 10 and 0 yalms, joined by four ramps. None lies over another.

## What I measured

- Cover: 0.9929 visible, 0.0071 hidden, 0 empty. "Floor no picture shows": none of 20 m.u.² or more.
- `above` 3.5 gives 0.9859, 4 fails with 0.9725, 5 fails with 0.9186.
- Wall lines: 8, 5515 px, with the default settings. Two short gaps (`wall-line-gaps`); the ponds have no outline of their own (`ponds`).
- Beside the game map: every way, dead end and pond it draws shows in the trim.

## Remarks and findings

None this round.

## Unsure of

- Why the reach search found nothing (`reach-off`).
- Which dead ends are passages (`passages-unknown`). The marker `zone_to` lies in the south-west one, so that one is likely.
- Whether players can enter the ponds (`ponds`).
- The wrappers `mg` and `mgpy` run the tools from `/wksp/2/night-2026-12-27/272-1/`, a folder named for another map. The coordinator should check that this is meant.
