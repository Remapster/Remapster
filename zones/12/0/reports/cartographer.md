# Newton Movalpolos, map 12/0, round r0

First drawing. There were no remarks and no findings.

## What was done

- **Floor and walls.** The rock tunnels follow the walkable floor, smoothed, as natural ground with uneven walls. The plank walkways, decks and halls are redrawn with straight lines as laid floor.
- **Traced lines.** None of the 153 is kept under its own id. Many ran along scaffolds and the plates at the bottom of the pit. The walls follow the walkable floor instead, so all of them have new ids, and `svgq diff --traced` lists every traced line as dropped.
- **Ledges.** Inside the floor there are lines at the drops at (1248,864), (1216,1153), (912,1135) and (883,1046), and between the walkway and its lower platforms at (512,1383), (768,1242) and (1216,1113). The stairs to those platforms are left open.
- **Way to Mine Shaft #2716.** The plank way to exit z0ce is drawn from the picture, as the surveyor asked.
- **Caverns.** Their outlines come from the game map, as pale lines.
- **Halls.** The gates of the round halls are street, as on the game map, so there are no rooms.

## Left out on purpose

- Scaffolds, the plates at the bottom of the pit, and the upper deck over (1556,1156), which the game map does not draw.
- The pillars beside the walkways and the feet of the machines: landmarks, handed to the decorator.

## Reports that stay

- `reach` names exits z0c6, z0c8, z0ca and z0ce. They lie behind drops that work one way, and the walkable floor is split there too.
- `doors` finds no line at 18 of 24 doors: the gates and machines of the halls, which are open floor.
- `lint` names four cavern lines that end open in the north, as on the game map.
- `drops` lists the edges of the machines, the hall gates, stairs, and the tunnels past the exits.

## Unsure

- Whether the cavern outlines should be this pale, and whether the caverns should be filled as pits. The game map does not fill them.
- That people can really drop down at (1248,864). It follows from the heights only.
- The tunnel end at (800,1438): it is left open, though no exit is known there.
