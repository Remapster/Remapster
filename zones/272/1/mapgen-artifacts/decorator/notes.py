import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='pool-and-gully']
for e in h:
    if e['id']=='fall-no-arrow':
        e['text']=e['text'].replace("The data does not say whether people can jump down here,","stops.geojson lists no drop here, and nothing else in the data says whether people can jump down,")
h.append({"id":"pool-and-gully","for":["reviewer"],"meant":True,"applies_to":{"box":[966,1166,1046,1214]},
"text":"The pool under the fall and the gully are two waters now, water.lower-pool and water.gully, which meet on wall-110. The gully is green right up to the ledge, as on the game map, so it also covers the mossy rock at its north-west end."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Dho Gates, map 272/1, round r0

Regeneration ticket for W-07 (clefts left out). No remarks and no findings were open for me.

## Changed

- **Water under the fall (H-9)**: the pool and the gully were one shape. They are now two, `water.lower-pool` and `water.gully`, which meet on the new wall line `wall-110`. Both stay green, as on the game map.

## Checked and left as it was

- **The walls without clefts**: none of my shapes or labels needed a change for them. Every point of the nine water areas lies on a point of the drawing's lines.
- **Climbs at F-8 and E-10**: the red two-way arrows were already in the decor. They stand across their ledges.
- **Exit labels**: all four, in the same places. The label, leader and decor checks report nothing.
- **Left out**: the game map shows no landmarks, trees or other names. The last run saw no stairs in the texture.

## Unsure

- Whether people can jump down the fall at H-9. The data lists no drop there. If they can, the ledge needs a red one-way arrow.
- The gully's water covers a mossy rock at its north-west end that is dry in the texture. The game map has it green.
- The arrow to Cirdas Caverns points east, along the end of the drawn way. The zone line itself faces north.
- Foret de Hennetiel is printed once on the game map, for both exits; here it stands twice.
''')
