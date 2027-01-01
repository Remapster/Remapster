# Decorator, map 72/6, round r0

This run makes the outer wall of the low terrace (the west hall) pale. That is in the cartographer's drawing and shows in the preview. No decor lies on the terrace, so `decor.svg` and `labels.json` are unchanged. I only brought the handoff entry on the missing arrow up to date.

## Remarks

- **no-drop-west-hall**: still followed. There is no red arrow at the ledge, and its line is full and has no gap.
- **platform-stencil**: still followed. Both platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (982, 982) and (955, 1024). Over the texture they lie on the real platforms.

There are no open findings. The checks of labels, leaders and decor report nothing.

## Unsure

- The two columns on the terrace, at (954, 996) and (954, 1052), keep full dark lines and stand out beside the pale wall. The ticket asks for the outer walls only, so this is as decided. I cannot see from here whether the other maps of the zone do the same.
- The exit arrow lies along a grid line, because the way out does. The game map prints it about 34 px farther south.
- `svgq.py reach` calls the exit z20c not reachable, because the doorway at (1120, 1088) is 10 px wide. The handoff marks it as meant: the doorway is that narrow in the data.
