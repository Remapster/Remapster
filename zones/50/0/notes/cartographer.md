# Aht Urhgan Whitegate, map 50/0: cartographer, round 1

## Notes
- cartographer:arch-tops: followed. Every arch top is left off and the walls run straight at the gates. The game's map shows only a small bow in the outer wall there, not an arch of its own.
- cartographer:colosseum-own-map: followed. The hall at (1600,1272) to (1728,1416) is not drawn. The hall at (1478,1293), which joins the streets, is.

## Moved or left out on purpose
- Walls are ruled straight on the axes of the blocks, within about 3 px of the traced lines. Niches, gate posts, crates and the small lookouts on the outer walls (10 px deep) are left out.
- Shop buildings and port offices are plain squares, as on the game's map.
- The fence lines beside the port offices are left out: low rails with a gate.
- The city wall lines the game's map runs on past the west and east gates are left out: no floor lies along them.
- The approach past the west gate turns north in the data; only its straight part is drawn.
- `scratch/build.py` writes the drawing. Its plain numbered ids are lines and pieces no traced line covers.
- Height tones are left at the map's own: the smallest scale allowed is 120 yalm, too wide to show the 6 yalm between street and walk.

## Unsure
- Whether the low passages under the ports' west walks should show: they are dead ends.
- The outlines of rooms 560 and 561 cross the wall walk they lie under.
- The wall tops past the gate fronts of Way of the Devout are drawn after the game's map; nobody reaches them.
