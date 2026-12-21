# Windurst Walls (239), cartographer, round 1

No notes and no findings this round.

## What I did
- floor-L0 is the walkable floor of the brief, with small gaps filled (posts, trees, terrace banks: floor nobody walks). It also takes in the unreached raised strips along the data's edge, the raised plateau at E-12 and the Hero's NE yard. Water and the manor buildings stay as holes.
- I drew the moat shores, bridges and tower ring from that floor's edge, because the tracer missed most of the moat shores: they slope gently and fall under its 1.5 yalm cut. Shores are rm-s-wall, bridges and the tower ring are rm-s-wall_built.
- The terrace banks on the islands, the sunken lanes (the road to Windurst Waters, the lane from the Residential Area) and the south hub's ramps are traced lines, kept where the steps map shows a drop.
- I removed traced lines that lie in the moat (the tower's roots, -9 to -13 yalm), inside the manor shells, along the data's cut edges, and the small strays in the forest belts.
- I drew the residential square by hand: its west wall at x=256, open at the gate passage to the residential exit.
- Rooms 401-406 come from `measure.py room --open-doors`. I opened the Consulate's doors _6n6 and _6n7 in its building outline, and door _6n8 in the Hero's yard.
- P3 and P4 are in floor-L1. The stair passage under P3 is an interiors outline (sub-area 407).
- Context is the road west of the Windurst Waters exit, and the forest bank and road past the Windurst Woods exit. Past the residential exit there is nothing.

## On purpose
- The outer forest belt goes on past the loaded data. Its edge is rounded and has no line.
- The manor roof terraces are left closed off (reach lists them as islands).
- I drew no context past the Toraimarai Canal exit (it is underground).
- The rock-top pieces P5, P6 and P8 are not drawn.

## Unsure
- Whether the outer forest belt should be cut back nearer the shore path, as the game map draws only the shore streets.
- Many terrace lines on the islands end loose where the bank fades into a walkable slope. I left them that way.
- The 'drops' check still lists many drops with no line. Most are the edges of buildings, trees and steps under 1.5 yalm. I did not go through them one by one.

## Round 2
- F006: removed the stray dash wall-1. I joined the other 4-6 px stubs into their shore and bank lines: wall-97 (with 98, 99, 86, 87), wall-91 (with 92, 93), wall-65 (with 66, 67), wall-19 (with 18) and wall-16 (with 17). Lint lists no stubs now.
- The brief changed only by taking in my round-1 handoff. Nothing else to fit.
