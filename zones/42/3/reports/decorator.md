# Decorator, map 42/3 (Dynamis - Tavnazia), r0

This run is for a regeneration ticket. There were no remarks and no findings for me.

I changed nothing in `decor.svg` or `labels.json`. The three rocks match the game map, which prints no place names here. I rewrote the handoff and this report, as the old ones described the south tunnel before it was closed.

The places in the brief's table:

- **Row 1, south tunnel (H-9):** the exit is gone, so no label or arrow. The floorplan now ends at a wall at y 1099. None of my work lies south of it, and no one-way sign is needed there any more.
- **Row 2, north tunnel (I-7):** the exit is gone, so no label or arrow. The floorplan ends at the shut gate at y 877. None of my work lies north of it.

I also looked at the lines across the west ramp in the texture. They are the boards of a sloping plank bridge, not steps, so I drew no stairs.

Checks: I made the preview and compared all the drawn floor with the game map, and the hall and ramp with the texture. `decor-check`, `labels` and `leaders` report nothing. `reach` lists only four passages that the approved original has too.

Unsure of:

- The brief still lists an exit to Tavnazian Safehold at (1035, 1113), set by hand. It lies behind the new south wall, so I gave it no label. Its marker `dynamis_threshold` is at the same place; the cartographer has asked an editor what should become of it.
- The four passages without drawn floor are at about 22 yalm, on the rim. I take them for no mistake.
