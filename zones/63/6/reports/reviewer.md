# Review r0, map 63/6 (Lebros Cavern), regeneration ticket of 2026-12-31

All 26 cells looked at. No new finding, none open.

## The ticket

ticket-2026-12-31 is followed. The rocks at 852,1203, 909,1236 and 1293,1172 each have a small closed natural outline: wall-43, wall-44 and wall-45. None has a pit or hole mark. They lie on the rocks of the texture, the lava fills only the ring, and the rocks are bare paper inside.

## Routes

- From the passage to 63/2 (F-5) by F-6, E-6, E-7 and F-7 to the western chasm (G-7): open all along, both causeways between the pools too. Nothing raised.
- Over the bridge in G-7, by H-7 to the passage to 63/7 (H-6, I-6): open, with room on both sides of pool wall-34. Nothing raised.
- From H-7 round the two rock blocks (H-8, I-8) and back: open.
- From H-7 by I-7 over the eastern bridge, along the ledge (I-8), by J-8 to the east chamber (J-9, J-10) and the dead end in I-10: open. The way between wall-39 and wall-40 is narrow but clear.
- From H-8 by G-8 over the southern bridge (G-9), along the ledge (H-9) to the south-west chamber (G-9, G-10) and the dead end in F-10: open.
- The dead ends in F-10 and I-10 and the ledge ends in the chasms are closed on the game map or explained by the handoff ledge-ends.

## What I am unsure of

- **The same look on every map.** I see only this map, so I could not compare the rock outlines with wall-12 to wall-14 on 63/2.
- **The rock inside wall-33 (G-10).** That people can walk onto it from the south-west is read from the heights, the walkable floor and the unseen walls, which leave a gap of about 6 px at 861,1249. It is not seen in the game.

The last report asked whether people can walk over the seven small pools. `stops.geojson` has unseen walls round them, so the data says no.

## Left out, and fine

- Three cracks of lava about 2 px wide, at 885,1201, 911,1268 and 1294,1205: too thin to draw.
- The two small rocks in each pool beside a causeway, about 5 px wide: the game map has none either.

## Flagged by the tools and fine

- `svgq.py doors`, door _1rp: its box is wider than the tunnel, whose own sides cross it. The way is open.
- `svgq.py drops`: what it lists beside walked floor lies in the lava pools and their hollows, at the rims of the pools, or is a step of 1 to 1.7 yalms at the foot of walls.
- The long straight drops in `stops.geojson` are edges of the lava sheets in the data, no ledges.
