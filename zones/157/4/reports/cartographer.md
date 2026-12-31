# Report, 157/4, round r0

## Remarks

- `north-west-barrier`: done. `wall-1`, a built wall from (882, 914) to (910, 930).
- `south-room-barrier`: done. `wall-2`, a built wall from (1042, 1138) to (1056, 1166).
- `east-room-barrier`: done. `wall-3`, a built wall from (1266, 1093) to (1294, 1093).

Each runs from side wall to side wall, with no opening and no door symbol. The floor and the side walls are unchanged. The texture shows the foot of the wall at all three places, along these lines. The style guide names the first one as its example of a fixed grille. All halls can still be reached, by the corridors in the southeast.

No findings were open. Nothing else in the drawing was changed.

## As before

- Halls are true circles and corridors straight, on the foot of the walls in the data. Ribs and shallow door jambs are left out (W-07).
- The three warp platforms are drawn alike, open at their steps.
- compose gives the whole floor one tone, the stair too, so treads and dashes have to show the climb.

## Corrected

- The last report and handoff spoke of a line across the stair's top at y 832. The drawing this run started from has none, and the style guide keeps spiral stairs open at their end. I left it open and rewrote `stair-top-edge` in the handoff.
- The handoff `lattice-gates`, which called the three walls openings, is replaced by `lattice-walls`.

## What the checks still report

- Eight loose ends: the sides of the platforms' steps and the two ends of the stair's ring wall. All are meant.
- Drops with no line: the open top of the stair, and one spot on each platform. The northwest one, looked at closely, is a gap in the height map inside the platform; the other two have the same size and place on theirs.

## Unsure

- The stair's top: without a line, the map can look as if people walk from the corridor straight north onto it, until the decorator's dashes and treads are there.
- The game map draws the ring and a line in the south of the stair hall differently from the data; the drawing follows the data.
- Built or natural: the walls are ribbed rock in the 3D view; they are drawn as built, as on the game map.
