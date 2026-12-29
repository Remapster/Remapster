# Review r0 of map 66/5

The map matches the data and the game map. All nine doors and the three passages are open. Two findings: the footbridges round the pools (cartographer, medium) and two short ledges with blunt ends (compose, low).

## Unsure

- **Footbridges.** The game map does not draw them. F-07 asks for solid edges, but the way there is only 7 to 10 px wide, and the cartographer says a second line ran into one dark blot. I ask for the piece to reach the wall instead. An editor may prefer to leave the bridges out.
- **Two gullies without a bridge at the south pool**, at (1000, 943) and (1040, 1062). The game map shows open floor there. The heights show a drop of about 3 to 4 yalms on both sides and no bridge in the texture, so I took the closed ledges as right. I did not check it in the 3D view.
- **Height tone.** The south tunnels lie about 10 yalms above the pool terraces and have the same tone. `mg tone` counts this as little height (one step is 15 yalms), so I raised nothing.

## Checks

- `lint` lists the free ends of ledge-1 and ledge-2: real steps of about 1.5 yalms beside a slope.
- `drops` lists 84 drops with no line. I went through the list: the pool banks, which have the pond edge, the shelf behind the wall that nobody reaches, and the bank in the small cave. None needs a line.
- The drops with a line just off are the nooks behind the footbridges, left out on purpose.
