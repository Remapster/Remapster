# Review r0 of map 66/5, after the zone review

F003 and F004 are fixed: the gully shows under all 28 footbridges, and the ways past the three passages have dashed sides. No new findings. F002 (low, compose) stays open: two short ledges end blunt.

## Unsure

- **Other maps of the zone.** I see this map only, so I judged F003 and F004 by the style guide and did not compare the look with 66/4, 66/6, 66/7 and 66/9.
- **Footbridges.** The game map does not draw them, and in the data the logs are only 5 to 6 px wide; they are drawn a little wider, up to the wall.
- **Two gullies without a bridge at the south pool**, at (1000, 943) and (1040, 1062). The game map shows open floor there. The heights show a drop of about 3 to 4 yalms on both sides and the texture shows no bridge, so I took the closed ledges as right. I did not check it in the 3D view.
- **Height tone.** The south tunnels lie about 10 yalms above the pool terraces and have the same tone. When I ran `mg tone` in the first review it counted this as little height (one step is 15 yalms), so I raised nothing.

## Checks

- `reach` and `doors` are clean. `lint` lists the free ends of ledge-1 and ledge-2: real steps of about 1.5 yalms beside a slope.
- `drops` still counts 84 with no line, as in the first review, where I went through the list: none needs one. Those with a line just off fell from 26 to 3, as the gullies have lines now.
