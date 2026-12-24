import json
json.dump([
{"id":"trunks-on-walls","for":["reviewer"],"text":"The bell shapes are the giant tree trunks that the game map draws without a crown; the conifers are those it draws with one. Each stands on the trunk hole of the data, most of them on the path's edge, so they lie over the wall line on purpose. decor-check lists them all.","applies_to":{"box":[560,660,1420,1630]}},
{"id":"pits-as-crystals","for":["reviewer"],"text":"The four crystal pits carry a crystal stencil, where the game map has only a small circle. The water the data flags in them, and in the three small tunnel pools, is not drawn: the game map shows none, and the drawn floor covers the pools.","applies_to":{"box":[640,1000,1215,1280]}},
{"id":"boyahda-one-label","for":["reviewer"],"text":"The two exits to The Boyahda Tree are 148 px apart and share one label, with its arrow at the eastern exit. The north-western one, at (1295, 1485), has no arrow of its own. The game map names neither, nor Dragon's Aery.","applies_to":{"box":[1255,1460,1740,1730]}},
{"id":"outpost-label-moved","for":["reviewer"],"text":"The game map prints Outpost at (1255, 1060). The north-east glade, which it leaves out, runs there, so the label stands about 117 px further west.","applies_to":{"box":[1075,1045,1335,1090]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator report, map 121/0, round r0

No remarks and no findings were open.

## Drawn
- 20 conifers where the game map draws trees with crowns, and 40 trunks where it draws bare trunks. All stand on the trunk holes of the texture map or, where a hole runs into the edge, on the game map's spot. Three of them fill the closed rings in the floor.
- A crystal at each of the four crystal pits, and the outpost as a gold block.
- Labels: Outpost, with a leader, and the exits to Ro'Maeve, Meriphataud Mountains, The Boyahda Tree and Dragon's Aery. Their arrows start at the end of the drawn roads.
- No water: the game map shows none.

## Unsure
- The crystals are taller than their pits and cover a little of the path beside them, most at (1201, 1231).
- Dragon's Aery has little room: it is wrapped and stands 2.6 px from a wall, where the guide asks for 3.
- The north-western exit to The Boyahda Tree, at (1295, 1485), has no arrow, because one label serves both exits.
- The gold of the outpost stands for the red square of the game map, which may be only a marker.
- The north-east and east glades have no trees, because the game map leaves those glades out.
""")
