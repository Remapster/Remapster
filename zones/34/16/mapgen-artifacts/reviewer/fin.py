import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The twenty openings in the five towers now show the colour of the land outside, with closed lines, no floor and no pit mark, as the remark asks. All ways and the 27 doors are open, walls join, and the ledges fit the height map. There is no new finding, and none is open."
d["remarks"]={"cartographer:light-shafts-not-brown":"followed: wall-116 to wall-135 are closed lines without data-pit or fill; in all five towers the colour inside is exactly that of the land outside, and no floor lies in them"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 34/16

No new finding, and none is open. The remark light-shafts-not-brown is followed: wall-116 to wall-135 are closed lines with no pit mark and no fill, and the colour inside is the same as that of the land outside in all five towers (measured in the picture). I looked at all 62 cells.

## Routes

The map has no exits or passages, so I started on the largest floor, the great north hall (H-7).

- Great north hall to the north tower and its hexagonal chamber: H-7, H-6, H-5, H-4, G-4. Open. Nothing raised.
- Great north hall west to the hall in F-8 and the west tower with its chamber: H-7, G-7, F-7, E-7, D-8, D-9. Open. Nothing raised.
- Great north hall east to the hall in J-8 and the east tower with its chamber: H-7, I-7, J-7, K-7, L-7, L-6. Open. Nothing raised.
- Hall in F-8 by the ramp chambers to the south-west hall: F-8, F-9, G-9, G-10. Open. The free line ends are ledges at ramp mouths, cleared by the height map.
- Hall in J-8 by the ramp chambers to the south-east hall: J-8, J-9, I-9, I-10. Open, as on the west side.
- South-west hall to its tower and chamber: F-10, F-11, F-12, G-12. Open. Nothing raised.
- South-east hall to its tower and chamber: J-10, J-11, J-12, K-12. Open. Nothing raised.
- South-west hall to south-east hall by the south chamber and the balcony: G-10, H-10, H-11, I-10. Open. The balcony has an unseen wall along its whole edge, so it needs no red arrow.
- Great north hall south by the central corridor: H-7, H-8, H-9. It ends at a shut door, see below.

## What I am unsure of, for the editors

- **South end of the central corridor (1024,1146), H-9.** It ends at a large shut door with a crystal on it. No exit or passage is listed there, so the wall is closed. A player with only this map cannot see why the way ends. If it is a way out, it has to be opened and named.
- **No exits at all.** The brief lists none, so nothing shows how players get in or out.
- **Light in the shafts.** That one sees light there is Bev's check. I tested the drawing against the remark, not what the game shows.
- **Loose plates in the five hexagonal chambers.** The data has them out of reach, behind unseen walls beside the ramp. They are drawn as plain floor in one hexagon with full lines, as on the game map. The cartographer asks an editor whether that is right (warp-chamber-plates). I agree with the drawing.
- **Second hexagonal chamber of each tower, and the small closed chambers beside the west, east and south chambers.** The game map draws them, the data has no floor there. They are left out by F-04.
- **Round cell in F-8.** The game map shows the open cell on the east side of the way, the data has it on the west. The drawing follows the data (M-03).
- **Number under the title.** It says Map #2, while the brief calls this Remapster map 3. The number comes from zone.json, which changed on master, so I take it as wanted.
- **Light shafts against map 34/15.** I see only this map, so I cannot say whether 34/15 draws the same shafts the same way.

The tools' other lines are no faults. The 10 loose ends are ledges at ramp mouths and the 14 stubs are narrow door frames. The drops without a line lie at the plates of the hexagonal chambers and at the tower machines.
""")
