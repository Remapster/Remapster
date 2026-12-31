# Review r0 of map 111/0, regeneration ticket #796

The map has what the ticket asks. Each of the six ways to Pso'Xja ends at a sign, which here is the tower itself with its map number, and one box top right names Pso'Xja once. The towers are upright stencils and nothing of their old plan is left. No role has anything to fix. Two findings are for compose: five of the six numbers lie on cliff lines (new, medium), and the pale box past the gate of Fei'Yin (F011, low, still open).

## Routes

- Xarcabard to the upper field, down the ramp to the middle terrace: F-6, G-6, G-7, H-7, H-8. Clear.
- Northwest tower to the top terrace, down the ramp to the west pocket: F-7, F-8, G-8, G-9, F-9. Clear; the 1 lies on the cliff north of the tower (new finding).
- Middle terrace with the middle tower and the pit, down the ramp to the southwest tower: H-8, H-9, G-9. The 10 and the 6 each lie on two ledges, which look open there; the data has cliffs (new finding).
- Southwest tower to Ranguemont Pass: G-9, F-9, F-10, F-11, E-11, E-10. Clear; the tunnel reads as one.
- Southwest tower east to the green terrace of I-7 and I-8 (its ramp in I-8) and the north tower: G-9, H-9, I-8, I-7. The way is clear; the 8 makes the cliff behind the tower look open (new finding).
- That terrace down the ramp to the east field and the east tower: I-9, J-9, J-8. Clear; the 11 lies on the corner of the terrace (new finding).
- East field to the south tower, Batallia Downs and the pit in the south-west: I-10, H-10, H-11, H-12, G-10. Clear; the 12 stands free.
- East field past the pit to Fei'Yin: J-8, I-7, J-7, J-6, J-5, J-4. Clear up to the gate; the way past it is F011.

## Checks

- `reach`: all 10 exits can be reached. `lint` lists 14 loose ends: the sides of the ramps and the two ends of the coast, all meant.
- `labels` flags three. Two are Pso'Xja names that the finished map does not show. The third is the box of the sea's name; its letters stand about 14 px off the coast.
- `stops.geojson` has the same 50 drops: each has a drawn line within 3 px and an unseen wall that stops people both ways within 6 px, along half its length or more. I raised no missing red arrow.
- `measure.py drops` lists 145 with no line close by. 72 are at the towers, where the remark tower-rings-out took the lines out, and 16 lie within 6 px of a line. The other 57 are small steps on open ground, as many as in the last run. That run looked at two of them in 3D, a fallen trunk each; I did not look at the others.

## What I am unsure of

- **Signs or arrows.** The remarks psoxja-one-arrow and glacier-tower-stencil ask for one arrow and one name at each tower. E-12 of 2026-12-30 and the ticket ask for signs in their place, and compose draws only the signs. I took this as wanted, since nothing shows twice, and raised nothing. An editor should say so, or the two remarks and E-12 go on disagreeing.
- **The tower as the sign.** E-12 describes a bracket in the zone's colour and makes an exception only for the mounds of Batallia Downs. Here the tower takes the bracket's place, also in the box. It reads well and matches "the tower stands for the door", but the style guide does not say it for this map.
- **The map numbers 1, 6, 8, 10, 11 and 12.** They agree with `exits.json`. I cannot check them against Pso'Xja's maps from here.
- **Red arrows.** Whether people can jump down any ledge is not tried in the game.
- **Dynamis - Beaucedine** at (800, 1356) has no name on the map. It is a marker set by hand, not exact, and no door, gate or boat, so I read E-04 as not asking for one.
