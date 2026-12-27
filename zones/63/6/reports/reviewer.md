# Review r0 after the zone review, map 63/6 (Lebros Cavern)

All 26 cells looked at. F002 to F005 are fixed; no new finding, none open.

## What I am unsure of

- **The seven small lava pools.** They are drawn now, as the zone review asked. The data has floor over them that counts as walkable, and the game map draws none, so players may be able to walk across. Somebody who knows the place could say.
- **The same look on every map.** I see only this map, so I could not compare the pools with those of 63/2 and 63/4.
- **The rock inside the ring in G-10.** That it can be walked on is read from the heights and the walkable floor, not seen in the game.

## Left out, and fine

- Three cracks of lava about 2 px wide, at 885,1201, 911,1268 and 1294,1205: too thin to draw.
- The two small rocks in each pool beside a causeway: the game map has none either.

## Flagged by the tools and fine

- `svgq.py doors`, door _1rp: its box is wider than the tunnel, whose own sides cross it. The way is open.
- `svgq.py drops`: what it still lists beside walked floor are slopes, boulders at the foot of walls, the frames of the doors and the rocks in the three rings.
