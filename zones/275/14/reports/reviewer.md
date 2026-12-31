# Review r0 of map 275/14

First review of the run for regeneration ticket #1030. All 20 drawn cells were looked at. No findings. The new remarks, wall-blocks-in-halls and lift-shaft-pit, are followed, and gone.md lists nothing lost.

## Routes

- Passage to 275/13 (F-9) to the west diamond hall (G-9), on to the middle hall (H-10, I-10): open all the way, nothing raised.
- West diamond hall (G-9) north to the lift shaft (G-8): the line and the brown square show that the way ends at a drop. Wanted by lift-shaft-pit.
- Passage to 275/12 (I-6) to the north diamond hall (I-7), on to the middle hall (I-8, H-8, H-9): open all the way, nothing raised.
- North diamond hall (I-7) west to the lift shaft (H-7): ends at the drop in the same way.
- Middle hall, north half to south half (I-9): the wall across it has one doorway, _7m1, which reads as open.
- Middle hall to the passage to 275/16 (I-9, J-9) and to the passage to 275/15 (I-10): both open and fading out.
- The closed tips of the diamond halls (J-7, G-10) are closed on the game map too.

## Unsure

- **The lift shaft** has no data in this folder, so its size and place are checked against the remark only. That the shaft looks the same on the zone's other maps is not checked either: they are not in this folder.
- **The wall across the middle hall**, at y 1176 to 1184. The game map leaves it out. The surveyor's data and the last run's 3D view have it at full height with one doorway, so drawing it is right.

## Tool lines that are no fault

- `doors` lists _pm9, _7mq and _7mu with no line. The ways are open there. By the last run's measurement each corridor narrows by only 0.9 yalm a side, which W-07 lets go.
- `drops` lists 14 edges with no line, the tallest 1.8 yalm: posts in the middle hall, the feet of the piers and low ornaments in the diamond halls. They are too small for a line (W-05, W-08). Three more have a drawn line just off them.
- `stops.geojson` has drops that start on wall tops, roof rims and door ornaments, 6 yalms or more over the floor. Nobody is known to get up there, so no red arrow is missing.
- `reach` still calls the two corridor ends at the shaft ways to 275/0. lift-shaft-pit settles that they are none.
- `lint`, `reach`, `labels`, `leaders` and `decor-check` are OK. The map has no labels, as the game map has none but the title.
- The floor has nearly one tone. `mg tone` takes 15 yalm for a step, and most of the floor lies within 11 yalm.
