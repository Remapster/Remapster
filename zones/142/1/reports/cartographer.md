# Yughott Grotto (142/1), round r1

## This round
- F002, fixed: a closed ledge round each of the eleven rocks it lists, and `ledge-t0e864` closed round the long rock. Nothing else in the drawing changed.

## What is drawn
- One level of natural cave floor in six areas, with natural walls. The outline was measured from the height map, set about 1 px outward, simplified and rounded to whole px. The walls keep the ids of the traced lines they follow; stretches with no free traced id have new ones.
- All three exits are open at their zone lines. The floor past them runs about as far as the game map draws it, and at least 32 px.
- The large rocks in the pool cave and the middle cave, and five pillars the game map shows.

## Moved or left out on purpose
- Thin rock spurs are closed up a little, so that their two sides read as one line.
- The dead-end side tunnel east of the pool cave is added, 2 to 3 px wider than the data.
- Twelve rocks standing in the floor have closed ledges, though the game map leaves them out (F002, above).
- Traced lines dropped: `wall-tb0e38` (inside the west pool) and `wall-tbc0ef` (bank of the east pool). `wall-tf47fd` is now part of `wall-t93346`.
- The pillar near (1460, 756) and the rocks under about 20 square yalms have no line.

## Checks
- `reach`: all three exits reachable. It names twelve islands, the tops of the twelve rocks, on purpose.
- `lint`: nothing found.
- `drops`: 14 short drops beside walked floor have no line within 2 yalms, the tallest 2.7 yalms and none longer than about 3. I did not look at each one; most lie at cave walls that are drawn a little further out. The tallest, near (975, 1137), is a stalagmite on a low mound, too small for a line.

## Unsure
- West pool: cut out of the floor for water. East pool: kept as floor. The data flags both as water, the game map shows only a darker patch at the west one.
- Whether the editors want the rocks, which the game map leaves out.
- Tone: the heights were left as they are, so the caves show almost one colour although the floor climbs about 28 yalms.
