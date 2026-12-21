# Port San d'Oria (232, map 1): cartographer, round 1

No notes and no findings this round.

## What I drew
- One level-0 floor for the whole walkable area. It came from the street layer's floor outline. I took out the small post holes, the stone frames by the pier and the dock wall top.
- Walls come from the street layer's traced lines. I merged and straightened them into long runs. For example the ramp edges of the west arm are now three lines (wall-tdc296, wall-t8c8f3, wall-tde99c) in place of eleven segments.
- I removed the strays: the lines inside rooms 364, 365, 366, 367 and 368, the steps on the pier landings, and the pillar boxes along the docks street. The game map does not draw those boxes. I kept the pillar notches along the plaza and the auction square, because the game map draws them.
- Rooms 364-368 each have one outline, open at their doors. Room 369 (the agency) is drawn by hand from its traced outline, because no layer shows its floor at its height.
- Cargo deck: see `cargo-deck` in handoff.json. Two level-1 bars, and walls-hidden under them.
- Exits: the west gate to Northern San d'Oria is open, with a short `context` way beyond it. The residential gate is open, with only a scrap of floor past the zone line, so that the exit counts as reached.

## On purpose
- The basin's east side is one wall line, not a pier (handoff `dock-wall-line`).
- The gangway and the passage behind door _6gs follow the game map, which draws the bar as street (handoff `gangway-and-back-passage`).
- The forecourt of the pub, at x 896-934, is about 1.3-1.6 yalms over the street. It gets no line: it is a low step, and the game map draws none.

## Unsure
- The back passage east of door _6gs (x 1100-1204) shows in no texture layer. Its shape comes from walkable.geojson only.
- Whether the agency (sa369) is really entered from that passage at v 665. The brief lists no door there.
- Inside the cargo rooms the 4-to-8-yalm ramps get no line, since rooms stay empty. The drops reports list them.
