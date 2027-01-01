import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pool-rocks':
        e['text']="The two small rocks, about 5 px wide, in each of the eight pools beside the causeways are left out, as in the floorplan and on the game map. The rocks in the three rings, about 7 px wide, have the cartographer's outlines wall-43, wall-44 and wall-45 (ticket-2026-12-31); the lava of lava-pit-10, lava-pit-11 and lava-pit-14 ends exactly on these lines, and the rocks are bare inside (F003)."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 63/6, regeneration ticket, round r0

The decor is the lava in the 16 pools. There are no labels.

## Changed

- ticket-2026-12-31: the cartographer has drawn an outline round the rock in each of the three ring pools (wall-43, wall-44, wall-45). The inner edge of the lava there (lava-pit-10, lava-pit-11, lava-pit-14) was up to 2 px off these lines; it now has the same points. The rocks stay bare.

Nothing else is changed. There are no open findings and no remarks for the decorator.

## The rest, as before

- Names: the game map prints none but the title, which mapgen adds. The brief lists no exits.
- Water: none.
- Landmarks: the lava pools and the rock pillar at 1024,960 are the only ones on the game map.
- Stairs: none. The slopes at the chasms have no lines across them in the texture, so they are ramps.
- One-way arrows: none. The drops found in the earlier run are the gorge and the pools.

## Unsure

- The rocks are about 7 px wide. With the 3 px line only a small light spot, about 4 px wide, stays inside. It reads as a rock in the preview at double size; at full-map size it is small.
- The outlines on 63/2 are not in this folder, so I could not compare the look.
- The two smaller rocks in each of the eight pools beside the causeways are left out, as on the game map.
""")
