# Review r0 of map 66/1

The map is sound: one low finding, nothing that sends it back.

What I am unsure of:

- **Tree trunks.** Seven big trees stand on the arena floors. W-01 and W-08 speak for a small outline round each; the game map draws none, and the walkable floor in the data runs on under them. I raised it as low, for the cartographer. The trunk at 759,1024 is clearly over the limit of W-08, the other six only just.
- **The two passages.** The game map closes the ways to 66/3 and 66/4. The brief lists them as passages, so open is right (E-01). In 3D I saw the wooden gate at 66/4; at 66/3 this map's data simply stops. E-02 asks for dashed sides where a gate lies over the way; both have solid sides that fade, as the dungeon page shows a passage (E-03). I raised nothing.
- **Height tone.** The arena floors at -3 yalms, the ledges at 5 and the caves at up to 10 have practically one tone. mapgen spreads its tones over at least 120 yalms, so this is meant (H-01), and only lines and shadows tell the levels apart.

Handoffs I agree with: the corner hollows, the footbridges drawn as ledge, the small steps left out, no trees as stencils, no water tank, no one-way arrows, no stairs.

`svgq.py lint` lists 10 loose ends. All are ledges that end at a slope people walk, checked on the height maps. `drops` lists 8 spots with no line: four at tree trunks, four on rock steps at the backs of caves. The 50 with a line just off are at the footbridges.
