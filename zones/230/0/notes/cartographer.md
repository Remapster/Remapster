# Southern San d'Oria (230), map 1: cartographer, round 1

First drawing of this map.

## How it was made
- Street floor (floor-1): I took the union of every L0 floor that `measure outline` found. Then I removed the room floors, the north court, the floor past the residential exit and the context past each exit. I closed small gaps and simplified the result. Small holes (posts) are dropped. Large holes stay: the house blocks, and the South Auction House block.
- Context: the roads past West and East Ronfaure (floor-3, floor-2) and the passage to Northern San d'Oria (floor-4). Their traced edges are in the context groups. Nothing is drawn past the Mog House exit.
- Walls: I copied the traced L0 lines, except those on house walls (the room outlines stand in for them) and those in the north court or past the residential exit. I removed the walkway's duplicate L0 lines, a stray diagonal beam at G-8 (wall-ta2f68) and two lawn-bed kerbs in Victory Square (wall-tea12f, wall-t18bb3, see F019). Where the street floor had no line along its edge, I drew one by hand (83 short walls, id auto), then snapped the ends.
- Rooms: each of the 16 houses is one squared-off outline, built in the house's own grid from the floor in rooms.geojson. Each is open at its street door, one door of each inside/outside pair, and the street floor stops at the outline.
- Upper galleries: P1 to P7 and P13 are floor-L1 pieces, with their L1 traced edges where no L0 line was already there.

## Notes
- **tanners-one-room**: done. There is one outline for 326 and 327 (floor-21), open at _6e6/_6e7 with one shared gap. The walkway is one bar (floor-22) with one edge line (wall-1). I left out the end pieces P50 and P54: the texture shows planks there, but only as small jogs of the same deck, and the bar ends halfway across each.

## What I am unsure of
- Whether the walkway tab to door _6e6, and the gap in its edge where the stair comes up, read right. The stair under it (wall-tdbc8f, wall-ta2e1c) is complex, and I only judged it from the pictures, not in 3D.
- The 83 hand-drawn edge walls were added wherever the floor edge had no traced line. A few may sit on kerbs or planter rims lower than 1 yalm.
- The galleries are not cut by split-hidden; I judged that they run beside the streets, not across them. The brief marks them as "crosses the street", so the reviewer may disagree.
- `reach` reports 38 small islands: planters, tower bases at Westgate and Eastgate, small corners next to houses, and a stair pocket at E-7/a1. I left them as walled floor.
- The tavern's back passage is drawn as street, not as an interiors outline (see the handoff).

## Round 2
- The brief changed only by taking in my handoff entries; nothing in the drawing depended on it.
- F028: the residential exit is now open. I removed the line across it and trimmed the two gate posts and the floor past the zone line.
- F029: I removed the three stray street lines on the Tanners' walkway and filled street floor-1 solid under the bar.
- F030: I dropped the closed triangles that read as arrowheads, and every other wall of 10 px or less. The 12 to 14 px posts stay.
- Still unsure: whether the 12 to 14 px diamond posts (G-8, F-8) read as blocks or as symbols. I also have not rechecked the hand-drawn edge walls for kerbs lower than 1 yalm.
