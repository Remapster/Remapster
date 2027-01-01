# Review r0 of 291/104, Reisenjima

The map is one pond, the stream that leaves it to the south, three rocks and the bamboo round them. There is no game map, exit, passage, door, label or drop with a way down. This is the review for the regeneration ticket. All 39 cells were looked at again. F001 is fixed, F003 is accepted (the title is there, a compass is not), F002 stays open for compose, low. Nothing new was raised.

## Routes

- eschan_portal_9 (K-11) to the three geas_fete_pop markers (J-5, F-5, F-8): open water all the way, no line across. Clear. The places are those of the brief and features.geojson.
- The portal round the shore, by E-4, D-7, F-10, I-11, K-9 and J-4: one line without a gap. A player would think they cannot leave the pond, and the data agrees: the shore rises about 0.9 yalm and the bank behind is about as steep as people can walk or steeper.
- The pond to the stream, by J-11, K-12, K-13, K-14 and J-15: the narrows show the large rock and the gap east of it, about 1.4 yalms wide in the data. The stream runs open to the south edge. The data has no exit there, so no arrow is missing. The shore line behind rock-east, raised as F001, is whole now.

## Checks

- lint: the two loose ends, wall-1 and wall-3 at y 2048, are the open banks at the map's edge. Right.
- decor-check: nothing to look at.
- The gap for the title, against the untrimmed texture map: bare grass from about x 1495 eastward. West of that, up to about 145 px of bamboo is left out to make room. Bamboo still stands between the corner and the pond.
- reach, doors, drops, labels, leaders: nothing to look at. With no exit on the map, reach proves little here.
- Traced walls lie up to 14 px inside the drawn shore. The texture and height maps put the edge on the drawn line.
- The large ground nobody reaches (7520 square yalms of bank and slope) is paper with no floor. Right.

## Unsure

- Whether people wade in the pond. The portal and markers stand on its bed, but the data calls it deep water, so by W-12 it is water. The cartographer asks the editor; the shore would be the same either way.
- Whether people can pass the large rock into the stream.
- Whether water under the ruler is meant (S-05), which is why F002 stays open.
- Whether a compass would fit in what is left of the north-east corner. I did not find its size in the sandbox, and took its absence as want of room (N-12).
- The handoffs floor-data-misses-pond and markers-on-water give other places for the portal and the markers, such as (1144, 1040) for the portal, than the brief, which has (1396, 1384). Both lie on the water, so the drawing is the same either way, but one of them is wrong.
- How wide the open bank is: the decorator read about 120 px by eye. In the 3D pictures it looks right, but it was not measured. No 3D picture was made in this review; that is from the last one.
