# Port Bastok, round r0

No feedback and no open findings. The drawing was made new from the traced lines, the pictures and the brief.

## Kept from earlier runs

- F001: one line runs along the south side of the raised band at the ore heaps' foot.
- F005: the side square west of the drawbridge is open to it at its stair (y 1115 to 1126).
- F012: Rye Bridge's floor runs to y 1395; the way past the exit begins there.

## Moved or left out on purpose

- Walls are ruled straight. The jogs behind the shops, the nubs of the piers and the crates are left out.
- Behind the Steaming Sheep Restaurant the wall runs straight across a gap in the data, as on the game map.
- The two walls between the southern squares, 4 px from each other, are one line.
- The awnings, the crane and the airship are not drawn.
- The tunnel under Harbor Way is a covered way with dashed sides and open mouths.
- The steps on the west side of Beligen Square have no line: each is low enough to walk.
- The tone heights are not set. The map has little height, so its colour hardly changes.

## Checks

- All three exits can be reached. The one island is the band at the ore heaps' foot, where nobody walks.
- `svgq.py lint` lists 10 free ends. They are the ends of stair sides and of ledges that meet a room's outline.
- `svgq.py doors` names four doors: _6ku, _6kv and _6kw belong to the airship, _6ke is the drawbridge itself.
- The drops still listed beside walked floor were not looked at one by one. By their places most are crates, awnings, planters, the crane's foot and room fittings.

## Unsure

- Door _6ku on the pier stays closed, although the brief asks for an opening at each door.
- The covered way's mouths leave a gap in Harbor Way's ledge above them.
- The rooms' outlines follow the inside of their walls, drawn by hand from the traced lines. At the restaurant's north-west side the data has a gap, so that side is a guess.
