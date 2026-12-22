# Aht Urhgan Whitegate, map 50/0: cartographer, round 2

## Notes
- cartographer:arch-tops: the game's map draws a small bow in the outer wall at the gates, so it is drawn, at all 27 places. At the west gates of both ports and some gates of the south blocks the game map shows it only faintly. The arches in the data that the game's map does not show stay off.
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
- Whether the gates at the end of the ports' low passages are exits: a zone marker stands by each, but the data has no zone line there. They are open now (F006); close them again if F002 is refused with proof.
- The outlines of rooms 560 and 561 cross the wall walk they lie under.
- The wall tops past the gate fronts of Way of the Devout are drawn after the game's map; nobody reaches them.

## Round 2
- F006: the west ends of both low passages are open; their side walls stay.
- F007: bows drawn, 4 px deep and 28 px wide with a flat middle of 20 px. The two at the ways under the halls of Gladiator's Alley are 3 px deep, to stay clear of the doors _1e7 and _1e9 just inside. Lines keep their ids from round 1.
