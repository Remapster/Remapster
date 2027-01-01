# Yughott Grotto (142/1), round r0 of the run of 2026-12-31

One remark, `ticket-2026-12-31`, and no open finding. Only the east pool changed.

## ticket-2026-12-31: carried out
The smaller east pool at J-7, box 1258,902 to 1299,925, is cut out of the floor (a new hole in `floor-5`). I checked first whether it holds:
- Floor data: a hole of 228 square yalms in the walkable floor, so nobody walks there. I have no terrain numbers of my own; the brief lists the place as a hollow with deep water.
- Look: in the texture and in the 3D view it has the same dark bed with stone columns as the west pool.
- Depth, which the remark doubts: the brief gives the bottom as 1.2 yalms under the floor beside it, and 1.1 for the west pool. Its water table gives heights of 11.4 to 11.9 yalms, against about 12.0 for the floor round it, so 0.1 to 0.6 yalm. Either way W-12 asks for water at the bottom, not for a depth.
- Game map: plain ground. By W-12 the floor data goes before it.

The hole follows the edge of the walkable floor, simplified to 18 points on whole px. Until the decorator fills it, it shows as a bare paper patch, as the west pool does.

## Left as it was
- Neither pool has a wall line. S-04 leaves the edges of ponds inside the floor to the decorator, and F002 settled that the east pool gets no ledge.
- All walls, ledges, exits and other floors.
- Traced lines still dropped: `wall-tb0e38` (inside the west pool) and `wall-tbc0ef` (bank of the east pool).

## Checks
`finish` (lint, reach, doors, drops) is clear. `reach` lists the twenty rock tops, which are meant. I looked at the preview of the great cave and of the west pool, not of the whole map again.

## Unsure
- Edge of the pools: the how-to of W-12 asks for a closed wall line by the cartographer round a hollow with water, and S-04 gives pond edges to the decorator. I kept both pools alike; if W-12 is meant here, both need the line.
- Rocks in the caves: a rule of 2026-12-30 on the dungeon page wants bare paper inside a free-standing rock from about 10 px across. Here they have floor under the decorator's rock fill (F003). The ticket does not ask for it, so I left them.
