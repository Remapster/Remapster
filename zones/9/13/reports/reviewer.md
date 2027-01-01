# Review 0 of this run, map 9/13

No new finding. The map has both things the ticket asks for, and F001 is fixed.

- **round-halls-smooth**: followed. Both hall walls are arcs of radius 58 px round (960, 896) and (1088, 896), with the floor along them, and their four ends are where the remark puts them. In `map.svg` compose cuts the wall arcs into pieces of about 4 px, which stray from the circle by about 0.03 px; no corner shows at zoom 4 or 8.
- **elevator-leaders-meet-word**: followed. The leaders end under the last letters of the west word and the first letters of the east one. The words are above the grid line at y 832 and clear of those at x 960 and x 1088; the dots are in the middle of the platforms.

## Routes

- West lift to the south room (G-7, G-8): open all the way, nothing raised.
- West lift to the three west rooms and their two holes (G-7, F-7): each door is open at its true width, nothing raised.
- East lift to the south room (I-7, I-8): open all the way, nothing raised.
- East lift to the three east rooms and their two holes (I-7, J-7): each door is open at its true width, nothing raised.
- West hall to east hall (H-7): no way between them on this floor, in the data and on the game map. People change by the lifts.

## What I am unsure of

- **Space under the words**: about 11 px of paper stay between a leader's end and the letters, about 5 px to the word's box. The decorator says compose leaves this space at every label; I did not check that on another map. It reads as leading to the word.
- **Platform rings**: the lines round the two lift platforms still have short straight pieces, which show more beside the smooth halls. I did not raise it, as round-halls-smooth says that everything else stays. An editor may want them as arcs too.
- **Lint and leaders**: lint's 2 gaps and 6 loose ends are all door frames (R-06). `svgq.py leaders` flags both leaders for crossing two lines; as in the last review I read N-11 as allowing the platform's own edge and one line more.
- **Lift platforms** (from the last review, not looked at again): their width of 8 yalms is the brief's. It leaves about 1 px of open shaft, too thin for the pit fill of W-12.
- **What changed**: the sandbox has no earlier drawing, so I compared with the data, the game map and the px in the remarks, not with the last map.
