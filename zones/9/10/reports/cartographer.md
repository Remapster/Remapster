# Map 9/10, regeneration for the coloured portals, r0

## Remarks
- corridors-fade-behind-portals: done. Floor and both side walls of the three corridors now run in full to the portals: south at y 928, east at x 1136 (two). The fading pieces floor-3, floor-4 and floor-5 now lie behind the portals, 48 px long and as wide as the corridor: x 979 to 1005, y 928 to 976; x 1136 to 1184, y 851 to 877 and y 915 to 941.
- north-rooms-only: followed. Only the fades named above lie past the warps, by the newer remark.
- narrow-doorways: followed, nothing changed. The three doorways stay 10 px wide.

## Left as it was
- Both rooms, the doorways and the link between the rooms.
- The half-round pillars in the corridor walls and the 2 px depth of the door frames stay left out.

## For the other roles
- The coloured waves across the portals are the decorator's. The places are in the handoff.
- walls.svg, the traced wall lines, is not in the sandbox this time. The corridor walls were lengthened in a straight line to the places the remark gives.

## Checks
- `svgq.py finish`: lint, reach, doors and drops are clear.

## Unsure
- The texture map and the walkable floor of this run still show the hall and the east loop past the portals, although the brief says the trim takes them away. The drawing follows the remarks and leaves them out. The surveyor's files may need a look.
