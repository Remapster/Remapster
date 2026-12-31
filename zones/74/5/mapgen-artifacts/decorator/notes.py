import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='platforms-drawn':
        e['text']=("The game map does not draw the three platforms. Each is the stencil teleporter-aht-urhgan, upright, 20 px square "
        "in place of its own 24 px, as platform-stencil asks; so the smaller size is meant. Middles: (1024, 1024), (1088, 896), (960, 1152). "
        "The stencil has a pillar at each corner. In the texture only the centre platform has pillars; the other two are drawn alike on purpose (Z-01, L-06). "
        "The grid line at x 960 and x 1088 runs over two of them; compose lays it there. All three can be walked on.")
    if e['id']=='no-names':
        e['text']=e['text'].replace("the three blue discs are the tops of platforms","the three blue discs are the tops of the teleporter platforms")
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, 74/5 Arrapago Remnants, decorator

## This run, r0 (regeneration ticket)

- platform-stencil: done. The three teleporter platforms are now the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (1024, 1024), (960, 1152) and (1088, 896). The ten old shapes named in the remark are out.
- Nothing else was changed. No findings were open.

## On the map

- Stairs: two flights in the straight corridors, y 887 to 907 and y 1143 to 1163, six lines each, 4 px apart and 14 px long.
- Landmarks: the three teleporter platforms.
- Decorations: the ten thick columns, and the column in the middle of the north-west and of the south-east hall.
- No water: the data has none, and the blue discs are platform tops.
- No labels: the game map prints only the title, the data names no area, and no exit leads to another zone.

## Unsure of

- The stencil has four corner pillars. In the texture only the centre platform has them; the other two are plain squares with a disc. All three follow the remark.
- The grid lines at x 960 and x 1088 run over two of the discs. compose draws them, so I left that.
- The game map draws no columns. They are there because they help the player (L-03). 28 thin columns, four in each of seven halls, are left out as too small.
- The other maps of this zone are not in this folder, so I could not compare the platforms and columns with theirs (Z-01).
""")
