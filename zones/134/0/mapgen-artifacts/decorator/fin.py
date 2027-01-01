import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-exit-labels':
        e['text']="Rows 7 to 16: all ten exits of the original are gone here and exits.json is empty, so the map has no label of type exit and no exit arrow. The one way out, to Beaucedine Glacier at (800, 1356), is set by hand in the brief and is no zone line. Its name is door.dynamis, type door with a leader (N-02, F003)."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F003","reply":"fixed","text":"The label now reads \"Beaucedine Glacier\", the zone the way leads to. Type, place, leader and dot are unchanged. The note now cites the brief's exit to Beaucedine Glacier (111). The id door.dynamis stays, so that the label can be followed from the original.","changed":["door.dynamis"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator report, 134/0, round r0

One label changed. `decor.svg` is unchanged.

- **F003:** fixed. The name at the way out in F-11 now reads "Beaucedine Glacier" in place of "Dynamis - Beaucedine". Type, place, leader and dot are the same, and the note cites the right exit. The id is still `door.dynamis`, as on the original.
- **glacier-tower-stencil:** was done already, and still holds. All six towers are the stencil `tower-beaucedine`, upright, 33 by 38 px, with the middle of the foot on the given points. Nothing of the old stair lines and buttress shapes is left, and no name or arrow stands at a tower.
- **Closed ways:** nothing of mine lies behind them (E-11).
- **Handoff:** `no-exit-labels` now also names the one way out.

The leader and decor checks are clean. The label check reports the sea's name, see below.

## Unsure of

- The label check puts "Sea of Shu'Meyo" 0.3 px from the coast (wall-6). That is the corner of its text box; the letters stand clear of the coast in the preview. I left it where the original has it. This zone's game map does not print the name; it stays under T-03.
- By the last run's measurement the southwest tower has 2.8 px to the wall, where the remark says about 3 px or more. I kept the given point.
- The three hollows (H-9, J-7, G-10) are brown pits here, though the brief lists water in them. F004 puts that to the editors, so I drew no ponds.
''')
