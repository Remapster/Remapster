import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Each of the four round rooms now has one red arrow, at its highest ledge, and the other eight are gone, as the new remark asks. The ledges, the eight arrows of the great hall, the walls, the ways and the hole are all there and match the data and the game map. No finding is open."
d['remarks']={"decorator:round-rooms-one-arrow":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 161/15 (regeneration ticket #777)

All 21 cells were looked at and the whole map was walked again. `decorator:round-rooms-one-arrow` is followed: drop-nw-nw, drop-ne-ne, drop-sw-sw and drop-se-se stand at the points the remark names, at K 0.3, each from the ledge down to the room's floor. The other eight are gone. stops.geojson has the largest fall, 12 yalms (8 down to -4), at just these four ledges. All twelve balcony ledges and the eight arrows of the great hall are still drawn. No finding was raised and none is open.

## Routes

- North passage (992, 748) to the north-west and north-east round rooms, by H-6, G-6, I-6: open, at -4. Clear.
- South passage (992, 1236) to the south-west and south-east round rooms, by H-10, G-10, G-9, H-9: open, at -4. Clear.
- Each corner hall to its round room, by F-6 to G-6, J-6 to I-6, F-10 and F-9 to G-9, J-10 to I-9: ends at the highest ledge, and the room's one arrow shows the drop. Clear.
- Great hall to the north-west room, from the north-west quarter by G-7 and from the north arm by H-7: each ends at a ledge without an arrow. The remark asks for that; the arrow across the room shows that people drop in. Clear.
- Great hall to the north-east room, from the north-east quarter by H-7 and from the east arm by I-8, I-7: the same. Clear.
- Great hall to the south-west room, from the west arm and the south-west quarter by G-8, G-9: the same. Clear.
- Great hall to the south-east room, from the south arm by H-8, H-9 and from the south-east quarter by I-8, I-9: the same. Clear.
- Quarters of the great hall down into the cross, H-8, G-8, H-7, G-7: an arrow at each of the eight edges shows the drop. Clear.
- The cross to the hole (992, 992), H-8: filled dark, reads as a hole. Clear.

## Unsure of

- **The alternate 138/3.** It is not in this sandbox. Whether its round rooms still have twelve arrows, and whether it has arrows at the great hall's ledges under other ids, could not be checked.
- **Drops in the great hall.** They come from the simulated walker, the heights and one 3D view of an earlier run. Nobody is known to have tried them in the game.
- **Upright sheets of rock in the great hall**, across the north and south arms. As in the earlier runs: the floor data runs through them and the game map draws none, so leaving them out is accepted. If they are walls in the game, those arms are closed there.
- **The hole in the cross.** The game map does not draw it; the chamber below was not checked.
""")
