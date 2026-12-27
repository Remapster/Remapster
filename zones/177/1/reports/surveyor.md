# Survey of 177/1, Ve'Lugannon Palace, rounds r0 and r1

**The cover does not pass.** 98% is needed; `halls` shows 92.9% of its target, `stairs` 91.8%, and all floor together 87.2%.

## Trims

- `halls`: the ground floor, with the first flight of each stairway. It shows the corridors and hall edges that the upper flights lie over.
- `stairs`: the palace from the top, with the ten stairways up to the doors to Ru'Aun Gardens at 24 yalms. The game map draws them on top in the same way.

Each has one operation: a cut 2.1 yalms over the floor, for the vaults and arches.

## Why the cover fails

- The floor of the ten oval rooms (about 84 square map units each) has no visible mesh, here or in the data of the whole zone. It makes up nearly all of the 6 to 7% counted as empty. No operation can show it. It is real floor, so it is not marked `notfloor`; an editor or the coordinator has to decide how the gate treats it. See oval-room-1 to oval-room-10.
- Slivers on wall ledges, about 2.3 to 8 yalms up, are in no target: 6.0% of all floor. This was my choice. With them in the targets the ledges raised the cut and hid the corridor edges, and all floor together stood at 90.0%, which fails too. See wall-ledges.
- What is still hidden is 0.5% in `halls` and 1.8% in `stairs`: door frames at the stairway tops, edges of the flights, and ends of the troughs.

The five ways between the oval rooms also have no visible mesh. The cover lists them as floor no picture shows; the trough below appears instead. See unseen-deck-1 to unseen-deck-5.

## Wall lines

The preview of both trims was looked at with the default settings. Lines are missing round the oval rooms, and there are short stray strokes across the flights in `stairs`.

## Remarks and findings

None this round.

## Unsure

- Whether the troughs under the five ways can be reached. The data has floor there.
- How players reach the four round rooms inside the ring. The game map does not draw them. See round-rooms-not-on-game-map.
- The ledges were judged from heights, a few probes and one close 3D view (a sloping wall shoulder above a corridor), not one by one.

## Round r1

The cover failed again on the same trims, and `trim.json` is unchanged. There were no findings and no new feedback.

- The ten oval rooms alone are about 844 of 15360 square map units, 5.5% of all floor. So no cut, drop or keep can bring all floor above about 94.5%.
- `mg extract bare` suggests a `scenery` operation for small strips of floor without a mesh beside the ways between the oval rooms. The same operation over the oval rooms would take them out of the count, and might let the cover pass. It was not used: these rooms are real floor on the walked route, the game map draws them, and the role guide keeps `scenery` and `notfloor` for what is no floor.

**To decide, by an editor or the coordinator:** accept this map with the cover failing, let the cover leave out floor that has no visible mesh under a ceiling, or allow `scenery` on the ten oval rooms as an exception. Only the wall ledges and small remains would then be left to settle: with the oval rooms left out, `halls` would show about 99.5% of its target and `stairs` about 98%, but all floor together would still need the ledges marked `notfloor`.

## Round r2

Same failure, with no new input, finding or feedback. `trim.json` and `handoff.json` are unchanged. The decision asked for under r1 is still open; another round of the surveyor cannot settle it.
