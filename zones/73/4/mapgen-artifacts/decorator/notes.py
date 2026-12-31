import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='more-than-game-map':
        e['text']=("The game map draws only walls and floor. The stairs and the four platforms come from the texture, the height map and the 3D view. "
          "The blue discs are part of the platform stencil, not water. Columns are left out, as on the other maps of the zone (F002).")
h=[e for e in h if e['id']!='platforms-stencil']
h.append({"id":"platforms-stencil","for":["reviewer"],"applies_to":{"box":[946,882,1102,1166]},
 "text":"The four platforms are now the stencil teleporter-aht-urhgan at 20 by 20 px, as the remark platform-stencil asks. This replaces the square with a ring that F001 settled on. The size below the stencil's own 24 px is meant: the remark gives it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 73/4, regeneration, round r0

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
''')
