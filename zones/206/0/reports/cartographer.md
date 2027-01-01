# Qu'Bia Arena (206/0), cartographer, round r1

## Finding F001: fixed
In r0 I drew the wrong side of the exit. People arrive east of the zone line and leave westward, so the map is the corridor and the round chamber, not the hall behind the gate. I had seen the exit arrow point west and took the arrow for the mistake.

## Drawn
- The corridor from the zone line at x 829 px to the chamber, and the chamber with its three rock pillars.
- One wall line along the edge of the flat floor, at the foot of the sloping base.
- A short way past the exit, ending before the shut gate.

## Left out on purpose
- The hall west of the gate, and the gate itself (E-02).
- The corridor's wall ribs, about 0.5 yalm deep (W-07).
- A line round the platform in the middle, about 0.4 yalm high (W-05).

## Unsure
- Walls and floor are drawn as natural, since the stone looks like rock in the 3D view. The shapes are regular, so an editor may prefer built ones.
- The sloping base outside the wall line is 12 to 18 px wide. The data does not say whether people can stand on it.
- The walkable data covers only the hall, so nothing measured confirms this floor. It rests on the height map and the 3D view.

## Checks
`svgq.py finish`: lint, reach and doors are clear. It lists 13 drops with no line, all in the hall or at the gate, where nothing is drawn now.
