# Review r0 of 255/101, Abyssea - Empyreal Paradox

No findings. All 61 cells were looked at; lint, reach, doors, labels, leaders, decor-check and drops raise nothing that needs a fix.

## Routes

The map has no exit, passage or named place, so the walk starts on its only floor.

- From the middle (H-8) north to the rim (H-4), east (L-8), south (H-12) and west (D-8): open, even floor; the rim closes each way. Nothing raised.
- Once round along the rim, by G-4, E-6, D-8, E-10, G-12, I-12, K-10, L-8, K-6 and I-4: no gap that looks like a way out, and every bend joins. Cleared up: the notches in the walkable floor are not drawn, as the unseen wall of `stops.geojson` runs straight past them.

## Judged and left as it is

- reach calls the arena an island. It has no exit in the data, so that is right (T-06).
- About 3900 square yalms of flat floor at height 0 lie outside the rim. They are unseen and out of reach behind the unseen wall. T-06 wants nothing round a single arena, so they stay out, and so do the floating rocks and the city far below.
- The 26 drops the tool lists are all on that scenery, none beside walked floor.

## Unsure

- Laid or natural floor: the game's data draws nothing on the arena, so no picture tells. Laid floor with a straight rim is a fair guess from the regular ring. Somebody who has been there should say; if it is rock or bare ground, floor-1 and wall-1 change class.
- How people get in and out is not in the data, and there is no game map to compare with.
- The line under the title says "Map #2 - Arena". It comes from the zone's data and was not checked: this folder has nothing on the zone's other maps, nor on whether another arena has the same shape (T-07).
- The surveyor's `extract cover` says passed: False, because the whole floor is bare. The map is not at fault; an editor has to decide on the check.
