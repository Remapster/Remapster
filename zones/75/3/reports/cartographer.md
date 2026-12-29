# Bhaflau Remnants, map 75/3: cartographer, round r1

## This round

- F001, fixed: the middle chamber now has its cross of walls, `wall-1` and `wall-2`. I had taken it for five columns with nothing between them. The game map does not draw it. In 3D I looked at five other chambers of the west half, and none has such a cross.
- Nothing else in the drawing changed. There were no remarks.

## What I drew

Four halls, seventeen smaller chambers and the corridors between them, on one level, with built walls on laid floor. The shapes come from the traced lines and agree with the game map. The east half mirrors the west half, as in the data.

## Different from the game map, on purpose

- Openings between corridors and chambers are as wide as the doors, 8 px. The game map draws them as wide as the corridors.
- Four corridors have a wall with an opening across them, at the doors _23s, _23r, _23l and _23q. The game map leaves these out.

## Simplified or left out

- The wall at a doorway is one line, not two lines 6 px apart. Corridors that lead into a chamber run about 6 px on, up to its wall.
- Small bumps at the chamber corners and column feet along the walls.
- Free-standing columns and the low platforms in the halls.
- The closed door shapes with nothing behind them.

## Checks

- `lint` names four loose ends: the free ends of the cross in the middle chamber, meant so.
- `reach` finds one island: the map has no exits, and all its floor hangs together.
- `doors` reports "no line" at _23n, _23o, _23m and _23p. Their openings are drawn 3 px beside the door.
- `drops` lists only the feet of columns along the walls, 1.6 yalms at most. None has a line.

## Unsure

- Whether the low platforms in the halls should show. They are about half a yalm high, and the game map draws none.
- The 4 yalm between the lower and the upper halls hardly shows in the floor's tone. I left the heights as mapgen sets them.
