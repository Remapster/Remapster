# Review 1, map 112

What I am unsure of:

- The castle (keep, towers, bridges), the nine barricades and the conifers are not on the game's map. I left them: the handoffs explain them, the castle and barricades stand at measured places, and they hide nothing. A person may prefer the plainer look of the game's map.
- The crevasses in the west field are not on the game's map either, but the heights show them clearly, so I took them as right.
- Severity of the Beaucedine arrow: I chose med because it is clearly out of line with the road. The road can still be found.

What the checks said:

- lint, 48 loose ends: none raised. They are free ends of high-ground cliffs, drop lines, ramp sides and exit openings, free on purpose.
- drops, 2421 places: I looked at the longer ones beside walked floor. Nearly all are cliffs whose line lies a px or two off, or rocks, trees and barricades. One real step is raised (H-7). I did not check every short one.
- reach, doors, labels, leaders and decor-check are clean.

Tools:

- `xi` and `cells.py` stop with FileNotFoundError on every picture that needs the texture, because the texture map comes in tiles and they look for `texturemap.field.webp`.
- My run of `cells.py blocks` crashed on this and cleared the ready-made pictures in `views/blocks/`, so `cells.py pictures` lists none. I cut the same 11 blocks with `xi crop --zoom 4 --maps map` and read those, and read the texture from the tiles with `scratch/tex.py`. If the count of pictures read looks short, this is why.
