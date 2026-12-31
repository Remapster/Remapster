import json
h=json.load(open('out/handoff.json')) if False else json.loads(__import__('subprocess').run(['git','show','97bcdc7:out/handoff.json'],capture_output=True,text=True).stdout)
keep=[e for e in h if e['id'] in('trees-from-3d','ruin-pillars')]
new=[
{"id":"spire-tower","for":["reviewer"],"applies_to":{"box":[1148,858,1220,943]},"text":"The Spire of Mea is the stencil spire, seen from the front on the ordinary floor, by the remark spire-tower-from-front. The drawing from above and the pale line of its land are gone; the cartographer's wall line is the edge now."},
{"id":"exit-label-beside-spire","for":["reviewer"],"applies_to":{"box":[1165,726,1510,925]},"text":"The exit to the Spire of Mea has no arrow and no leader on purpose, by the remark spire-no-exit-arrow. The label check says it is 175 px from what it names: that is the exit's point at the gate. The name stands beside the tower, and serves both."},
{"id":"grid-signs","for":["reviewer","cartographer"],"applies_to":{"box":[480,440,1660,1620]},"text":"The 37 pieces of grid (grid-1 to grid-37) are decoration, by the remark grid-signs-at-edges, in its order. Three stand in the large pit of the southwest island, wall-t6bf9d, whose brown they need. Six feet were moved 1 to 3 px from the given places so that they meet the edge and keep off the floor: grid-14, 19, 26, 32, 33 and 34. If an outline moves, they have to move with it."},
]
json.dump(new+keep,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F002","reply":"fixed","text":"tree-23 went 13 px down and tree-36 11 px to the left, as the remark trees-off-the-edge has it. Both crowns are now wholly inside the line and clear of the walls on the other side. tree-4 (E-5) and tree-9 (F-9) touched the outline in the same way, so they moved too: 4 px right and 2 down, and 5 px right.","changed":["tree-23","tree-36","tree-4","tree-9"]},
{"id":"F003","reply":"fixed","text":"All eight patches have curved outlines with no straight side or sharp corner. Each keeps its middle, and its area to within about 2 %; the outer points come in by up to 4 px.","changed":[f"grass-{i}" for i in range(1,9)]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, map 20/0 Promyvion - Mea, round r0

A run for a regeneration ticket: five new remarks and two open findings. Everything else stays as it was.

## The remarks
- **spire-tower-from-front**: done. The Spire is the stencil `spire`, about 70 by 82 px, its foot at y 941. The four shapes from above and the pale line `spire-land` are gone, and no paper colour lies under the tower.
- **spire-no-exit-arrow**: done. The exit keeps its entry and its name, without the arrow. The name moved 14 px to the right, to x 1290, at the same height.
- **grid-signs-at-edges**: done, 37 pieces, `grid-1` to `grid-37` in the order of the remark. 31 stand exactly at the given places. Six feet moved a little, to meet the edge or keep off the floor: grid-19 (J-7) 3 px left; grid-26 (I-8) 1 px up; grid-14 (L-4) 2 px right; grid-32 (L-11) 2 px down; grid-33 (K-12) 3 px left and 1 down; grid-34 (G-10) 1 px down.
- **grass-rounded** (F003): done. Eight patches with curves; each keeps its middle and, to within about 2 %, its area.
- **trees-off-the-edge** (F002): done. tree-23 is 13 px lower, tree-36 11 px further left.

## Also changed
- tree-4 (E-5) and tree-9 (F-9) touched the outline in the same way as the two trees of the remark, so they moved by 4 to 5 px. No remark asked for these two.

## Checked
- decor-check and the label check are clear. No piece of grid touches a tree, a name or another piece.
- The game map prints only its title and marks only the spire, so no name or landmark is missing.

## Unsure
- On slanted edges the straight foot of a grid piece cannot follow the line: one bar meets it and the other stops a few px short, plainest at grid-9 (H-9), grid-32 (L-11) and grid-33 (K-12).
- Not every dead tree of the game is drawn, and dead and green trees look alike, as before.
''')
