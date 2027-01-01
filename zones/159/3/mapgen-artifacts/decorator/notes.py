import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='garden-pond-drawn':
        e['applies_to']['box']=[1096,960,1210,1088]
        e['text']+=" The water now reaches the outer wall that garden-pond-wall moved out. On the east side the texture's water ends about 2 px inside that wall; it is filled up to the wall on purpose, so that no strip of paper is left."
    if e['id']=='exit-arrows-moved':
        e['applies_to']['box']=[370,905,830,960]
        e['text']="Both exit arrows start where the drawn ways end, not at the zone lines: the anchor of Yhoator Jungle is now (755, 941), after the first bend (west-exit-way-shorter), that of Den of Rancor (1409, 1214) as before. The game map prints Yhoator Jungle on two lines; it stands on one line here because the grid line y 960 would cut two."
json.dump(d,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 159/3, round r0

This run carries out two remarks of 2026-12-30 that the cartographer has drawn. No findings and no feedback were given to the decorator.

- garden-pond-wall: the pond's water now reaches the outer wall in its new place, slanted corners included. Its thin edge along the walkway is unchanged, as the walkway did not move.
- west-exit-way-shorter: the arrow to Yhoator Jungle starts at the new end of the way, (755, 941), and the name moved east with it. Arrow and name now stand close to where the game map has them.
- Unchanged: the stairs, the one-way arrow at the broken edge, and the arrow and name of Den of Rancor.

## Unsure

- On the east side the texture's water ends about 2 px inside the new wall. The water is filled up to the wall, as the remark places it.
- The name Yhoator Jungle stands on one line; the game map has two. Two lines round the same spot would be cut by the grid line y 960.
- From the earlier run: the one-way arrow rests on measured heights and was not tried in the game.
- From the earlier run: the garden's large roots, columns and lilies are left out. The game map does not show the garden.
""")
