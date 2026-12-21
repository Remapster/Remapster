# Ru'Lude Gardens (243), map 1: cartographer, round 1

No notes or findings this round. This is the first drawing.

## What I did
- Floor: one main L0 piece (floor-1) for the reached ground: Quadrangle, palace court, spine, hall and Auction House. It is cleaned from the measured outline. The voids round the sunk Quadrangle court are holes in it, redrawn from a height grid because the measured holes were wrong. Separate L0 pieces: the oval ring walk and its lower rim, the two palace side strips, and the pit at (1075-1095, 1066-1085), which nobody reaches.
- L1: the audience-hall deck (floor-20). The L0 passage walls under it are in walls-hidden.
- Rooms: all ten from `measure.py room --open-doors`. I redrew 440 and 441 as clean rectangles, each open at its door. The three back passages are separate interiors outlines, open at their doors. Traced walls that only doubled room outlines were removed (around 438, 439 and 441, and wall-t09255).
- Exits: the gate walls stop at y=1376 for z6r0, and the way beyond is a small `context` piece. The lift area is open on the south for zmrm, with nothing beyond it.
- Removed as strays: the outer platform line (t033e5), the curved outer ramp (t731ec), short ticks at the ring pits, palace and plaza planter edges, the counter front of the Auction House, the lift cage squares, and a line across the gate mouth (t828d0). Cut walls at doors _6r3 and _6r0.

## What I'm unsure of
- The L0 lines on the plaza over the sunk rooms (round 432, 436, and the stair heads at 1090-1110) are kept as the edges of the stair openings and pavilions. Some may be roofs rather than walls.
- `reach` reports islands and the Upper Jeuno exit as cut off. This is caused by the stacked room outlines over the plaza, not by real walls (see handoff `sunk-rooms-stacked`).
- The audience hall's inner lines (t077fc, t8aa3f, t4e200, teb6dc) follow the game map. How the deck and the lower hall join (the throne steps) is simplified.
- Many short gaps of 4-6 px remain round the sunk court's stairs. I left them open, because some may be real stair openings.
- The palace side strips are drawn as floor even though no path reaches them.

## Round 2
- F005: removed wall-ta5fc3 (the end of the stair below the corridor). The corridor to the palace is open.
- F006: removed the sunk-room box walls on the flat plaza (rooms 431-436). Plaza south edges are now ruled: wall-tb720d along y 1280, and the new wall-1 along y 1283 east of the gate.
- F003: joined the east and the west ring arcs into continuous inner and walk/rim lines. I did not widen the walk, because the heights give about 8-12 px on the east, not 20. Answered as partly.
- F004: walled the Auction House north niche.
- F007: redrew the stair-head cluster as a corridor (closed at y 1228) with a small L1 bar across it, plus the plaza edges at y 1236.
- Unsure: I could not move the corridor walls under the bar to walls-hidden (split-hidden found nothing; it is 6 px). The ring rim still tapers to open ends near (1140, 749) and (1140, 915), where the rim floor ends.
