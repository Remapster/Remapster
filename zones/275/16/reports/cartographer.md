# Report: 275/16 Outer Ra'Kaznar [U1], r0

First drawing. No remarks and no findings to answer.

## Drawn
- Four chambers, five corridors and the square hall, all on `floor-L0`, laid floor and built walls. No rooms: every part is walked through (R-01, R-02).
- The four chambers have one shape, so one octagon (T-07), open where a corridor or passage meets it.
- Two passages, open with a short way past them: west from the north-west chamber (275/14), north from the north-east chamber (275/0). The game map draws walls there; the brief lists both as passages.

## Moved or left out on purpose
- Walls stand on the wall faces seen in 3D. Up to 5 px of floor behind them, which the texture map and the walkable floor show, is left out. Corridors are 12 px wide, narrower than on the game map.
- The chamber outlines are up to 1 px off the traced lines, to make them regular.
- The square hall is a plain square, as on the game map and as the surveyor advised. The feet of the leaning walls (three traced lines, wall-tfd00e, wall-t08fb4, wall-t62857) are not drawn.
- The surveyor's plinth ends, the ring over the hall and the rubble are not drawn.

## Checks
- `svgq.py finish`: lint, reach and doors are OK. Drops is not: 10 left, all in the square hall. Eight are the feet of the leaning walls. Two are spots about 2.5 yalms long at (1036, 1152) and (1068, 1152); I left them out as too small and did not find out what they are.

## Unsure
- The hall's wall feet reach about 13 px (8 yalms) into the hall, more than the small nooks W-07 lets go. The reviewer may want them as a point in each side.
- Passage north: in 3D its door (_7mp) stands closed. I went by the brief that it is a way through.
