# Decorator report, 18/0 Promyvion - Dem, r0 of the run of 2027-01-01 for the regeneration ticket

I went on from the last decor. One name is new and five grid signs moved; all else is as it was.

## The remarks
- **ticket-2026-12-31**: checked, and it holds. The round platform in J-10 now has the name "Hall of Transference", small and pale (type `door`), in two lines under it, without arrow or leader. It is a way out and not only a place of arrival: the brief has it in the table of exits, and its marker is the only one of the five `promyvion_exit` markers with a zone (14).
- **grid-signs-at-edges**: still carried out, all 38. Five moved by 3 px for F009, see below. The sign in H-9 stays 4 px east of the given spot, as before.
- **spire-tower-from-front**, **spire-no-exit-arrow**: done in the last run, not changed.

## The finding
- **F009**: fixed. grid-edge-16, -18 and -19 moved 3 px east, -26 3 px south, -37 3 px west. None of their bars lies on floor now, and the edge line runs on unbroken.

## Checked
- I measured the bars of every sign against the drawn floor, and looked at the preview of the whole map, the five signs and the new name up close.
- `decor-check` and `leaders` report nothing. `labels --full` passes the new name and reports the name of the Spire, see below.

## Unsure
- I cannot see 20/0 from here. The name follows N-02 and the spelling of the brief; whether it looks as on 20/0 is for the reviewer to compare.
- The name stands about 39 px under the platform, outside the island, at the limit for a name without a leader (N-10). Nearer there is no room: the floor is narrow, the grid line y 1216 runs beside the platform, and two grid signs stand close. If it is not clear what it names, a short leader would help.
- The sign in H-9 (grid-edge-7) fills its small bay; about 2 px of a bar reaches past the middle of the outline. F009 does not name it, so I left it.
- The grid line at y 1344 runs through the lower part of "Spire of Dem", against N-05. The remark gives this place, so I kept it.
- The stencil of the Spire is filled with the light floor colour, not the paper colour the remark names.
- Still open from before: whether the editors want the platform symbols and the bare trees (handoff `platforms`, `left-out-small`).
