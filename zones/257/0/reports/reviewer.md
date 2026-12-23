# Review r0 of Eastern Adoulin, 257/0

Seven findings: three medium (two for the decorator, one for the cartographer) and four low (three for the cartographer, one for compose).

## Checked and left as it is

- All floor of `walkable.geojson` is inside the drawn floor, apart from slivers under 8 square yalms and the strip past the bridge's exit.
- `reach` lists three islands. They come from the aqueduct's solid edges, which lie over the street as a bridge does; people walk through below. The part east of the gate at x 1445 is closed in the game as well.
- `lint`: the gap at (710,906) is the waterway's mouth. The loose ends are open ends of the aqueducts, the two shore lines, the ramp's divider and the lines beside its two stairs.
- `drops` beside walked floor: lamps, planters, carts and furniture.
- `leaders`: cafe, library and auction house have no room in the data, so their leaders end on the building. The cafe's leader crosses more lines than the proposed rule allows, but follows the game map's own.
- The house blocks stay paper: filled, the streets would no longer read.
- N-13 holds only the game map's compass.

## Unsure

- The castle road: how much of it belongs on the map. Nobody reaches it, and its outer edge at y 620 is an estimate of the decorator's.
- The square tower: the game map draws it whole, and the terrace lies under it. The finding asks for both to show; an editor may prefer the tower alone.
- The tones: whether bridges nobody reaches should take the tone of their height is not settled in the style guide.
