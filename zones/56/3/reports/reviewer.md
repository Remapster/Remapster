# Review r1 of map 56/3 (Periqia), for the ticket of 2026-12-31

All 22 cells were looked at again. The deck at (1103,1253) is still at full strength, and no red arrow is on the map. F008 and F009 are fixed. There is one new finding, low: at the outer wall the four new ledges close a narrow strip where the floor has no step. My own text in F008 had asked for that.

## Routes

The map has no exit and no name, so the routes start and end at the passages.

- 56/2 (_1k7, F-8) to the west hall, low way: F-7, F-8, G-8. The rock step at (802,1047) now has its line (ledge-41); people pass its open inner end. The way goes on under the rope bridge.
- 56/2 (_1k7) to the south junction, high way: F-7, G-7, G-8 over the terraces and the bridge, doorway _jk0, G-9. Clear.
- 56/2 (_1k8, E-9) to the south junction: F-9, G-9. Clear.
- South junction to 56/5 (_1ke, G-10) and the three store rooms: G-9, H-9, H-10, I-10. Clear; the deck without stairs reads as one of the five decks.
- South junction to 56/4 (_1kf, I-9): H-9, I-9. Clear.
- West hall to the east hall: H-8, H-9, the middle cave, I-8 and its south terrace. The rock step at (990,1001) now has its line (ledge-42); people pass its open inner end.
- East hall, high way over the bridge to the north junction: I-8, I-7, doorway _1ky. Clear.
- East hall, low way to 56/4 (_1kb, I-8): I-7, I-8, J-8. The rock steps at (1050,982) and (1238,928) now have their lines. Raised: ledge-43 also closes the strip at the outer wall, where the floor has no step.
- East hall to 56/1 (_1k3, G-6, and _1k4, H-7): H-7, G-7. Clear; the sides past _1k4 are dashed now.
- North junction to 56/1 (_1k2, J-6) and 56/4 (_1k5, K-6): J-7, K-7. Clear; the sides past _1k2 are dashed now. The short dead end at (1248,824) is a niche in the data and on the game map.

## Unsure

- **The ground behind ledge-43.** The drawing leaves one way up, between the standing rock and the basin. The heights are even there, but `stops.geojson` has an unseen wall along the basin's rim from (1078,983) on, which may make that way very narrow. Nobody has tried it in the game.
- **The strip at the outer wall.** It is about 3 px (2 yalm) wide in the data. It is small enough that an editor may leave the lines as they are.
- **Rock steps.** That people cannot walk up them comes from the heights and the 3D view, not from a try in the game. The other maps of the zone with the same halls may lack these lines.
- **Other maps of the zone.** That 56/1, 56/7, 56/8 and 56/10 draw the same decks in full is the ticket's word; this folder does not have those maps.
- **Inner doors.** The two doorways measure 8 px between line ends; about 5 px of floor show. The way is clear to see.

## Lines of the tools that are no finding

- `lint` names three loose ends: the inner ends of ledge-41, ledge-42 and ledge-44, which stop in the open on purpose, where the step ends.
- `doors` names 10 doors: at eight gates the side walls cross the game's box for the gate, which is wider than the way; `_jkd` and `_jke` are the two bridges.
- `reach` names five islands: the rocks in the round chambers, which nobody needs to get onto.
- `drops` lists 55 places with no line, up to 5.7 yalm but 1 to 4 yalm long. An earlier review went through them; I looked at the list and the cells, and did not measure each again.
