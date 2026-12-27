# Al Zahbi, decorator, regeneration run, round r0

## Remarks
- labels-after-sketch: done. All 19 labels have the type, anchor, offset, leader and arrow the remark gives, and keep their ids. Bastion, Flameserpent Square, Ulthalam Parade, Hall of Binding, Galeserpent Square, Springserpent Square and Residential Area are unchanged.

## Also changed
- Moat: taken over from `water-names.json` as a water name (id `water.moat`, before `place.moat`), 4 px higher than given, clear of the grid line at y 832.
- `decor.svg` is unchanged. No findings are open. F006 stays fixed: all 12 shops have names.

## Checks
- `labels`: all 27 clear. It notes the three exit arrows that start past the road's end; the remark asks for that.
- `leaders` still lists 7 of 12. Six cross more lines than N-11 allows, which the remark means. The seventh is Chocobo Stables, see below.
- `decor-check` lists the six gate towers, which lie on the wall on purpose (F014).

## Unsure
- Chocobo Stables: the remark speaks of an open doorway in the outer wall, but the drawing and the data have a closed wall there. The dot, kept at 861,1216 as given, touches that wall from outside. The middle of the dashed alcove, 877,1216, would be clear. An editor should decide (handoff `stables-doorway`).
- Culinarian: the brief's marker and the game map's icon disagree; the remark follows the game map's place.
- The Bastion tower follows the game map's small square, not its wider roof.
- The portcullis lines the game map draws across the Victory Gate are left out, because the way is open there.
