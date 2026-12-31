# Review r0 of map 291/103 (Reisenjima)

One clearing, closed all round, on a hilltop. No critical, high or medium finding; one low one, for the decorator.

## Routes

The map has no exit, passage or named place, so the walk starts on its only floor.

- From the middle (H-8) round the whole edge, by G-7, H-7, I-7, I-8, I-9, H-9, G-9 and G-8: wall-1 is one closed line and no spot looks like a way out. The bamboo behind it says why. Nothing raised.
- Round the outside of the ring, by F-7, G-6, H-6, I-6, J-7, J-8, J-9, I-10, H-10, G-10, F-9 and F-8: no gap between the bamboo and the bushes that leads to the clearing. The ring is thinnest at H-10, two rows of bamboo and then bushes, and still reads as closed. Raised: the inner sides of two bush groups (J-6).

## Judged and left

- `svgq.py reach` calls the clearing an island. The handoff closed-clearing gives the reason, and it holds: the data has no exit, passage, door or drop here, and `stops.geojson` is empty.
- floor.0.7e20a35c, the hillside round the clearing, is not drawn, though the brief's table asks for it as floor. That is right: the height map falls smoothly through its outer edge, and the bamboo stands on it. Drawn as floor, it would show an edge that the game does not have.
- The rim of the hill is not drawn. I follow the surveyor's note hill-outside: it is the end of the model.
- All drops that `measure.py` lists are away from the walked floor. The tall ones are bamboo stems.
- lint, doors, labels, leaders and decor-check find nothing. There are no labels, as the data has no names.

## Unsure

- What stops people at the edge. The data shows neither a wall nor a step there, and nobody has tried it in the game. The line follows the edge of the walkable floor.
- The clearing is only about 380 px wide on the 2048 px map. No rule sets a size, so it is no finding. If the editors want it larger, the surveyor's frame has to change.

This review was cut off once. I looked at all eight pictures again afterwards.
