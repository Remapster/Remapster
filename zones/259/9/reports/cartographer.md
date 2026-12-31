# Rala Waterways [U], 259/9, round r0

This run is for a regeneration ticket: the map's feedback changed. The drawing is the last one, with one change.

## Remarks and findings
- **channels-run-on-beside-the-ways**: done at all 15 places. The outer walls end 16 px from the middle of the way, 7 px before its edge, and a short line joins them there, on both sides. The basins now join along the ways. The ways and the floor are unchanged.
- **F001**: fixed by the same change. In the texture all 15 crossings measure alike: 7 px deep, 16 px long, on both sides.
- The handoff `channel-strips` tells the decorator that the water goes on through the strips.

## Drawn (from the last run, still so)
- One floor for all ways, halls and landings, with the eight openings of the halls in I-6 and F-8 cut out.
- The side walls of the ways and the edges of the halls, ruled straight along the traced lines.
- The outer walls of the waterway, as on the game map.
- A short piece of floor past each of the three passages (259/3, 259/4, 259/11), marked as covered because a great gate stands over the way.
- At the drawbridges _p7d and _p7e, and at the ends by the great gates, floor and walls go straight on, as the surveyor asked.

## Left out on purpose
- The 16 stone pillars in the waterway, the pipe mouths on the outer walls and the notch in the middle of each strip, 4 px deep.
- Roof beams, storage racks and crates.
- Lines round the low storage platforms in the hall in H-8 and the room in J-10.

## Unsure
- The storage platforms are 1.1 to 1.2 yalms high and have no line. W-05 now says that a platform up to about 1.5 yalms has one only where the game map draws it, and it does not. `measure.py drops` still lists them, with the edges of crates and racks on them.
- The pillars are 5 by 5 yalms and tall. They could be drawn if the editors want them.
- The data has almost no water, but the game map fills the waterway green. The decorator decides on the fill.
- `svgq.py doors` finds no line at the door _77b. That is the great gate of the passage to 259/11, which is open on purpose; the walls there did not change.
- The strips are 7 px wide between the middles of two 3 px lines, so about 4 px of water will show.
