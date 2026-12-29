# Decorator, map 86/6 (Everbloom Hollow), round r0

There were no remarks and no findings.

- **Water, landmarks, decorations:** none drawn. The game map shows only the outline of the cave.
- **Stairs:** none. The floor changes height over sand and rock, and the texture shows no treads.
- **Labels:** none. The game map prints only the zone's title, there are no exits, and passages get no label.
- **Checks:** I looked at the preview beside the game map. `decor-check`, `labels` and `reach` report nothing.

## Unsure

- The dark patch at (972, 997) to (995, 1013) was handed on as dry sand. In the 3D view it could be a shallow, clear pool, and the data flags it as water. The game map shows plain ground, so it is not drawn.
- Plants grow in the cave. They are left out because the game map draws none.

## Round r1

The cartographer opened the small bay in the northeast rock, at (986, 986) to (1010, 1002). It is a dead end that the game map does not draw, so it gets no decor and no label. I looked at the new preview; `decor.svg` and `labels.json` stay empty. The question of the dark patch still stands: its water flag runs on into the bay.

## Round r2

The cartographer closed the northeast bay again: the wall passes the drain's mouth, as on the game map (F002). This replaces what r1 says about the bay. Nothing of mine lay there, so `decor.svg` and `labels.json` stay empty. The question of the dark patch at (972, 997) to (995, 1013) still stands; I took the bay out of its handoff entry.
