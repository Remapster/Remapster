# Castle Zvahl Baileys, 161/1: cartographer, r2

r2: F002 fixed. The middle way at the west gate is open again, as in r0. This takes back F001 of r1, which had closed it. The grille there is of the same kind as the doors _4h0 and _4h5, so it is no proof of a wall. The rest is unchanged.

## What I drew
- All halls and corridors as laid floor with built walls, straight, on the data's position. The north and south halves mirror each other about y 992, as the data does.
- The drops round the raised middle (24 over 20 yalms) in the cross-shaped hall and in the north and south halls, with the sides of the stairs in the two halls.
- The two rooms behind doors _4h5 and _4h0, which the game map leaves out.
- The three ways west to 161/2 and the tunnel to Xarcabard, open.
- The outer walls west and east and the two towers of the east gate, after the game map and the texture.

## Moved or left out on purpose
- Traced hall walls that lean or step by 1 to 8 px are straight (wall-lines-uneven in the brief).
- Pillars, the small towers on the outer walls and the 16-yalm stubs behind the east gate are left out. So are the level 1 pieces: they are slivers along ledges, wall feet and gate tops.
- The sides of the middle west way are 1 px further out than traced, within the walkable floor, to keep a stray dark stroke out of compose's fade.

## Unsure of
- Whether the grille in the middle way of the west gate opens. It looks like the doors that do, but this map's data lists no door there. The door list of 161/2 may settle it.
- Whether the editors want the two rooms, as the game map does not show them.
- The towers at the east gate come from the game map. The data has only their walls' feet there.

## What the checks still say
- lint: the four free ends of the outer walls. Meant.
- reach: up to four islands beside the rooms' ways. No floor is drawn there: the tool takes the hull of the outline.
- doors: both narrow, 6 of 10 px. That is the true width of the way behind.
- drops: four of 1 yalm length and 1.7 yalms height in room and corridor corners. Wall feet, not drops in the floor.
- A pale sliver under 1 px high in the fade of the middle west way comes from compose.
