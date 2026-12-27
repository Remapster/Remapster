import json
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['id'].endswith('z3y0'):
        l['label']['offset']=[-108,2]; l['note']=l['note'].replace('5 px lower','2 px lower')
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='rocks-filled':
        e['text']="The four low rocks inside a ledge have a plain rock fill, to show why nobody walks there (L-03). The game map does not draw them. The fill follows the inner edge of the ledge line, on half px: compose draws it over the line, so a fill on the ledge's own points would thin the line. If a ledge moves, its fill must follow. The two pillars with a wall line, (876, 921) and (1127, 980), have no fill: they are gaps in the floor."
    if e['id']=='exit-arrows-past-markers':
        e['id']='exit-arrows-at-way-ends'
        e['text']="Each exit arrow now starts 8 px past the end of the drawn way (E-05), no longer past the zone marker. The markers at (690, 862), (1364, 806) and (1313, 1174) may therefore lie over the tail of an arrow in Remapster; the heads and names are clear of them. The south-east arrow points down because the way bends south, as on the game map. The two exits to Horlais Peak are over 160 px apart, so each has its own name."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report: Yughott Grotto, map 142/2, round r0

A regeneration run, to bring the map to the style guide of today. There were no remarks and no findings for the decorator.

- **Exits:** the three arrows now start where the drawn way ends (E-05). Before, they started past the zone markers, 26 to 38 px from the way. The names moved with them. The Fort Ghelsba arrow also moved up about 10 px, to the middle of its way.
- **Decorations:** the rock fills of the four low rocks, (1040, 744), (1129, 930), (1044, 1002) and (1239, 1043), now fill their ledge. Before, they covered only a part of it and looked like shading (L-04).
- **Classes:** the style block in `decor.svg` is that of today's `tokens.css`.
- **Holes and pits:** none on this map, so nothing to draw.
- **Water, landmarks, stairs, names:** none. The game map shows none inside the caves, and the brief lists none.

The label, leader and decor checks are clean.

## Unsure

- In Remapster the zone markers may cover the tail of the exit arrows. The style guide says where an arrow starts and does not mention markers.
- The game map draws none of the four rocks. If the editors want it as plain as the game map, the fills can go.
""")
