# Review r0 of 291/104, Reisenjima

The map is one pond, the stream that leaves it to the south, three rocks and the bamboo round them. There is no game map, exit, passage, door, label or drop with a way down. All 39 cells were looked at; three findings, all low.

## Routes

- eschan_portal_9 (H-8) to the three geas_fete_pop markers (H-7): open water all the way, no line across. Clear.
- The portal round the shore, by E-4, D-7, F-10, I-11, K-9 and J-4: one line without a gap. A player would think they cannot leave the pond, and the data agrees: the shore rises about 0.9 yalm and the bank behind is about as steep as people can walk or steeper.
- The pond to the stream, by J-11, K-12, K-13, K-14 and J-15: the narrows show the large rock and the gap east of it, about 1.4 yalms wide in the data. The stream runs open to the south edge. The data has no exit there, so no arrow is missing. Raised: the shore line behind rock-east.

## Checks

- lint: the two loose ends, wall-1 and wall-3 at y 2048, are the open banks at the map's edge. Right.
- decor-check: rock-east on wall-1. The decorator means it, but it hides the shore line; raised.
- reach, doors, drops, labels, leaders: nothing to look at. With no exit on the map, reach proves little here.
- Traced walls lie up to 14 px inside the drawn shore. The texture and height maps put the edge on the drawn line.
- The large ground nobody reaches (7520 square yalms of bank and slope) is paper with no floor. Right.

## Unsure

- Whether people wade in the pond. The portal and markers stand on its bed, but the data calls it deep water, so by W-12 it is water. The cartographer asks the editor; the shore would be the same either way.
- Whether people can pass the large rock into the stream.
- Whether water under the ruler is meant (S-05), and why title and compass are missing.
- How wide the open bank is: the decorator read about 120 px by eye. In the 3D pictures it looks right, but it was not measured.
