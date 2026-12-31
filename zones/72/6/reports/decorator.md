# Decorator, map 72/6, round r0

## Remarks

- **no-drop-west-hall**: done. The arrow drop-west-hall was already gone from the files I got; I drew no other one. The ledge line has no gap, and the west hall is as it was. The data agrees: it has an unseen wall along the whole ledge.
- **platform-stencil**: done. Both platforms are the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (982, 982) and (955, 1024). The four old shapes are out. Over the texture they lie on the real platforms.

The stairs, the exit label and its arrow are unchanged. There are no open findings.

## Unsure

- The stencil's disc is blue-grey. F001 had asked for discs without a pond colour; the remark is newer and names the stencil, so it goes first.
- The exit arrow lies along a grid line, because the way out does. The game map prints it farther south.
- `svgq.py reach` calls the exit z20c not reachable, because the doorway at (1120, 1088) is 10 px wide. The texture and the walkable floor show it that narrow, so I marked it as meant in the handoff.
