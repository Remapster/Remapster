import json
c,r=["cartographer"],["cartographer","reviewer"]
H=[
("past-the-exit",r,"The exit line to West Sarutabaruta crosses the stairs at v 251.5. The stairs north of it and the cross corridor at the top (v 230.5 to 233.7) are in the data, and the trim shows them. The game map draws only the straight way north, up to about v 230, and no cross corridor. The cross corridor is open at both ends (u 208 and u 224), where the data stops: no wall there.",[208,230.4,224,251.5]),
("stairs-without-lines",c,"The preview has no wall lines on the middle of two flights: both sides of the entrance stairs, v 242 to 254.5, and both sides of the stairs going east, u 226 to 238.5. The walls are there: join the lines straight across. No cut height or tracing setting I tried brought them.",[214.4,242,238.5,265.6]),
("chamber-wall-gaps",c,"Two short gaps in the preview are solid wall: the north wall of the north-west chamber behind its device (u 246.5 to 249.5, v 244), and the start of the way east of the last chamber (u about 331 to 333.5, both sides).",[244,244,333.5,268]),
("six-devices",r,"Six magic devices stand in the four corner chambers of the grid and at the north and south end of the large hall: a solid raised platform about 2.5 yalms over the floor, with a flight of steps up to it and two glass orbs. The game map does not draw the four in the grid. The platform is floor; what the data has under it is inside solid stone. The preview catches only pieces of their sides: take their shape from the picture.",[246.6,245.1,305.1,282.8]),
("hall-pillars",r,"The four outlined shapes in the large hall are solid pillars up to the ceiling, cut off by the trim. The floor seen inside them is not walkable.",[298,255,310.5,273]),
("machine",r,"In the middle of the round chamber stands a stone dome 7 yalms high, a machine nobody can enter. The trim keeps it. Removed: its upper half, which hangs from the ceiling with four arms over the floor. The game map draws neither. The four small black holes around the dome are sockets in the floor under those arms. The preview has only a small loop at its top, not its foot.",[341.8,260.7,346.2,267.3]),
("east-part-not-on-game-map",r,"The game map ends at the east side of the grid. The large hall, the chamber behind it and the round chamber are not on it, but are walkable floor on the same level, reached through doors _5e7 and _5eb.",[284,246,349,282]),
("nothing-drawn-removed",["reviewer"],"The trim removes no shape the game map draws: only ceilings, vaults, lintels, the tops of walls and pillars, and the hanging half of the machine.",None)]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":{"box":b}} if b else {})) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 194/4, Outer Horutoto Ruins (Dahlia Tower), r0

One trim, `halls`. The map has one storey, with stairs down from 16 yalms at the entrance to 0 in the grid. Nothing walkable lies over other walkable floor except the platforms of six devices, and those show in the same trim.

## What is removed, and why

- Everything more than 3 yalms over the floor: ceilings, vaults, lintels, and the hanging upper half of the machine in the round chamber.
- Kept: the domed lower half of that machine, which stands on the floor.
- Marked as no floor: wall cornices, orbs, the space on top of the devices, the sides and top of the machine. No way leads there.

## Cover

It passes: 98.35% of the target, 98.19% of the whole floor. "Floor no picture shows" is empty. Most of the rest is the floor the data has inside the six solid device platforms. I left it in the count instead of marking it.

## Wall lines

Previewed with the defaults. Two flights of stairs have no lines on their middle part, and two chamber walls have short gaps. Other cut heights and tracing settings did not help, so the defaults stay (`stairs-without-lines`, `chamber-wall-gaps` in the handoff).

## Remarks and findings

None were given.

## Unsure

- How much to draw past the exit line: the data has a cross corridor there that the game map leaves out (`past-the-exit`).
- Whether players can stand on the device platforms. Steps lead up, but the data also has a surface 1.3 yalms above each platform, which may be a block. They show either way.
""")
