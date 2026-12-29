# Ghoyu's Reverie, 129/12, round r0

No remarks and no findings were open.

**Drawn.** One cave floor on level 0, natural ground, with natural walls all round and one closed wall round the rock in the middle. The lines follow the traced walls, with fewer points and without the small jogs.

**On purpose**
- The traced lines across the four passages are gone. The floor runs on about 32 px past each, in the direction of the tunnel on the neighbour map. The game map draws closed, rounded ends there.
- The traced walls are classed as built. I made them natural, because the ground and walls are rock everywhere.
- The frames of doors _3lu and _lle are left out, and so is the rock at the foot of the west chamber's wall.
- No ledges: both tunnels to the west chamber are even slopes.

**Checks.** `lint` and `reach` find nothing. `doors` calls _3lu "wall through"; that is the slanted tunnel's own two sides in a square door box, and the way is open. `drops` lists 17 spots with no line: door frames, cut edges, the rock in the west chamber and low rises at the foot of walls.

**Unsure**
- The rock in the west chamber (about 944, 1076) has a drop of 3.1 yalms over a length of 4 yalms. I left it out, as the game map does.
- The two sloping tunnels change tone in one visible step each. I left the tone heights as mapgen set them.
- North of the north passage the tunnel opens into a chamber after a few px. The way past the edge is drawn as a plain tunnel, to keep that chamber on its own map.
