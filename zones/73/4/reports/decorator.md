# Decorator, map 73/4, regeneration, round r0

## Remarks

- platform-stencil (Bev), done: the four teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with their middles at (1088, 896), (1024, 960), (960, 1152) and (1024, 1088). The eight old shapes are taken out.

There were no open findings. The stairs and the empty label list are as they were.

## On the map now

- Stairs: two flights of six lines, north (y 886 to 906) and south (y 1142 to 1162).
- Landmarks: the four platforms.
- No water, no labels and no exit labels: the game map prints no names, and the brief lists only passages to other maps of the zone.

## Checked

- The preview beside the game map and the texture: each stencil lies on its platform, clear of the walls.
- `decor-check`, `labels` and `leaders` report nothing.

## Unsure of

- compose draws the grid lines over the platforms, so a line runs through each disc. The decor cannot change that.
- The other maps of the zone are not in this sandbox, so the platforms were not compared with theirs.
