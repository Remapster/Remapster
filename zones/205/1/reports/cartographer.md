# Ifrit's Cauldron, map 205/1, round r1

## This round

- F002: the nine hollows of the game map are closed pits with their floor taken out. Before, eight had a ledge on part of the edge and G-6 had none.
- F001: the rim at G-6 has its line, as part of the pit there.
- Nothing else in the drawing changed. The brief changed only by the notes handed on.

## What I drew

- One floor of natural ground: the tunnels, the first chamber, the H-7 chamber and the west chamber, with natural walls.
- The walls follow the traced lines, with fewer points. I closed the gaps the tracer left at the bends (7 short lines of my own).
- Short ways past the exit to Yhoator Jungle and past both passages to 205/2.
- Nine pits, at G-6, I-6, G-7, H-7, H-10, J-8, I-9, J-9 and K-8, along the edge where the drawn rock drops.
- The closed tunnel at G-10, with paler lines.

## Left out on purpose

- The base plates and strips of rock outside the tunnels, and the shelves in the rock wall.
- Lines at the cracks and the small hollows in the first and west chambers.
- The tunnel behind the exit, beyond 36 px.
- The level 1 pieces of the brief: rock slopes, no bridges.

## Checks

- `lint` finds nothing, and `reach` only the closed tunnel at G-10, which is meant.
- `doors` names _5p0, whose box is wider than the tunnel, and _5p4, which lies outside this map.
- `drops` still lists drops at the cracks, the small hollows and the rock slopes. For the rock slopes I went by the pictures.

## Unsure

- The closed tunnel at G-10: F-03 has it drawn, the game map leaves it out.
- The pits: walkable.geojson has an unseen plate in each, about 1 to 2 yalm under the tunnel, and at H-7 a slope down to 3.4. Strictly, W-12 is for places nobody walks on. I followed F002, for one look across the zone, and did not check the plates of maps 3, 5 and 17.
- The small hollows in the first and west chambers are 1.5 to 2 yalm deep, but the game map shows none, so they have no line.
- The floor has nearly one tone, although the east lies about 16 yalm lower than the north. One step of tone is 15 yalm by default, and I did not change the heights.
