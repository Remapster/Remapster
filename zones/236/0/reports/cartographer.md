# Port Bastok, round r0

A run for a regeneration ticket, with one new remark and no open findings. The drawing goes on from the last run.

## The remark

- harbor-way-edge-over-tunnel: done. Two built wall lines close Harbor Way's edge above the tunnel, from (992,733) to (1005,733) and from (992,826) to (1005,826). They share their end points with the ledges on both sides. The two dashed sides end at them. The height maps agree: the street is at about 3 to 4 yalms there, the yard and the quay at about -5.
- Nothing else in the drawing changed.

## Kept from earlier runs

- F001: one line runs along the south side of the raised band at the ore heaps' foot.
- F005: the side square west of the drawbridge is open to it at its stair (y 1115 to 1126).
- F012: Rye Bridge's floor runs to y 1395; the way past the exit begins there.

## Moved or left out on purpose

- Walls are ruled straight. The jogs behind the shops, the nubs of the piers and the crates are left out.
- Behind the Steaming Sheep Restaurant the wall runs straight across a gap in the data, as on the game map.
- The two walls between the southern squares, 4 px from each other, are one line.
- The awnings, the crane and the airship are not drawn.
- The tunnel under Harbor Way has two dashed sides. The street's edge runs on above its mouths.
- The steps on the west side of Beligen Square have no line: each is low enough to walk.
- The tone heights are not set. The map has little height, so its colour hardly changes.

## Checks

- All three exits can be reached. The one island is the band at the ore heaps' foot, where nobody walks.
- `svgq.py lint` lists 10 free ends. They are the ends of stair sides and of ledges that meet a room's outline.
- `svgq.py doors` names four doors: _6ku, _6kv and _6kw belong to the airship, _6ke is the drawbridge itself.
- `svgq.py finish` lists 6 short drops beside walked floor, up to 2 yalms down and under 2 yalms long. They were not looked at one by one. By their places most are crates, awnings, planters, the crane's foot and room fittings.

## Unsure

- Door _6ku on the pier stays closed, although the brief asks for an opening at each door.
- The tunnel's sides keep the class of a covered way. For a tunnel under other floor, E-08 now asks for dashes as under a bridge (F-07). They stay as they are, because the remark says that nothing else changes.
- The rooms' outlines follow the inside of their walls, drawn by hand from the traced lines. At the restaurant's north-west side the data has a gap, so that side is a guess.
