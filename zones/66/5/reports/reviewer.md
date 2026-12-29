# Review r1 of map 66/5

F001 is fixed: the 28 footbridges run from the ledge to the wall. No new findings. F002 (low, compose) stays open: two short ledges end blunt.

## Unsure

- **Footbridges.** The game map does not draw them, and in the data the logs are only 5 to 6 px wide; they are drawn a little wider, up to the wall, because the low nook behind each is left out. An editor may prefer to leave the bridges out.
- **Two gullies without a bridge at the south pool**, at (1000, 943) and (1040, 1062). The game map shows open floor there. The heights show a drop of about 3 to 4 yalms on both sides and the texture shows no bridge, so I took the closed ledges as right. I did not check it in the 3D view.
- **Height tone.** The south tunnels lie about 10 yalms above the pool terraces and have the same tone. `mg tone` counts this as little height (one step is 15 yalms), so I raised nothing.

## Checks

- `reach` and `doors` are clean. `lint` lists the free ends of ledge-1 and ledge-2: real steps of about 1.5 yalms beside a slope.
- `drops` gives the same counts as in r0, where I went through the list: none needs a line.
