# Port Jeuno, decorator, round r0

## By hand, 2026-12-27

The four airships lie at their docks, as Akaden asked: a stencil with the mark `data-live="ship"`, in its true size, at the place and in the direction that the game gives. The addon leaves it out of its map and shows the ship live. The names San d'Oria, Kazham, Bastok and Windurst moved along their ships, so that each lies wholly on the deck. The rest is as before.

## Remarks
- **labels-larger-again**: done. Both Air Travel Agency (region, on three lines) and San d'Oria, Kazham, Bastok and Windurst (place) have the type, place and line breaks the remark gives. The ids are the same. No other label was touched.
- **terminal-counters**: done in the run of 2026-12-23 and unchanged: four counters in each of the eight terminal rooms.

## Changed
Only those six entries in `labels.json`. `decor.svg` is as it came.

## Checked
- `svgq.py labels`: all 13 labels are clear. I looked at the six in the preview beside the game map.
- `svgq.py decor-check`: nothing to report.
- F004: Air Travel Agency keeps 4.5 px from the walls of the halls.
- F005, F011: Lower Jeuno and Duty-Free Shop are unchanged.
- F016: Kazham stands left of the grid line at x 1216. Its letters are clear of it in the preview, but its measured box ends right beside it.

## Unsure
- The ends of San d'Oria and Windurst reach into the part where the dock water fades. They read well there, and the places are given.
- `svgq.py leaders` still reports the leaders of the two shops: each crosses its room's outline and the bridge's double south line, one line more than the style guide allows. Unchanged, as every other label is to stay where it is.
- From the last run: whether the sea round the port should be coloured. The game map does not, so it is not drawn.
- From the last run: Lower Jeuno stands about 80 px from its arrow, to keep clear of the arcs.
