# Report, cartographer, r0, map 34/15

A run for a regeneration ticket. There were no findings and one remark.

## The remark
- **light-shafts-not-brown**: done. I took `data-pit` off wall-10, wall-20, wall-30, wall-40 and wall-50. The lines are the same, with no floor inside. In the preview all five openings have exactly the colour of the land outside.

Nothing else in the drawing changed.

## Looked at again
- `svgq.py finish`: no loose ends, the exit is reachable, all 33 doors are open. It names 23 drops without a line, up to 3.7 yalms, all in the five hexagon rooms.
- `stops.geojson` and `barriers.geojson`, compared with the drawn walls: the only lines away from a wall are in the hexagon rooms too.
- The brief's five pieces out of reach are the sloping collars in these rooms. I left the rooms as plain floor, as the surveyor asks and the game map draws them.

## As before
- One hexagon room per block, where the game map draws two: behind the sham door on the other side there is nothing.
- The side alcoves are closed towards the rooms with the light shafts, as on the game map, though the walkable floor runs on.
- The two open ends fade over their last 32 px, with solid sides (`data-covered="no"`).

## Unsure
- What one sees at the bottom of the light shafts. Seen straight down in 3D, the shafts have pale walls and white pillars, but the end is only the empty background of the view. The colour follows the remark.
- The hexagon rooms: the ring in the middle is open over a shaft as well, and the remark does not name it. An editor may want to say whether it, and the collar nobody reaches, should show.
- Western open end: no zone line is listed, so its faded 32 px may be floor people can walk on to the end.
