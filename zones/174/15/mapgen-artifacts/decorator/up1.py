import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='shelves-no-arrow':
        e['text']="No one-way arrows (E-09) at the two rock shelves along the east wall of the slope. The floorplan draws no ledge there now (W-05), so there is no edge for an arrow to cross, and the slope itself leads back up. stops.geojson lists no drop on this map."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, map 174/15 (Kuftal Tunnel), r1

No shapes and no labels were added; `decor.svg` and `labels.json` stay empty on purpose. There were no remarks and no findings to answer.

- **Changed floorplan (W-05)**: the cartographer took out the two ledge lines on the slope (G-9, G-10). Nothing in the decor touched them. With no ledge drawn there, no one-way arrow (E-09) is needed; the handoff entry `shelves-no-arrow` now says so.
- **Game map**: it draws only the cave wall. It has no water, landmark, symbol or name but the title, which mapgen adds.
- **Stairs**: none. The slope to the lowest chamber is sand with broken ribs of rock, seen in the texture, the height map and the 3D view.
- **Exits**: none on this map. The passage to 174/2 in F-5 has no label (E-04).
- **Checked**: the new preview beside the game map, over the whole tunnel, and the slope at zoom 5. The reports on labels, leaders, decor and reach have nothing open, though the first three had nothing to check.

## Unsure

Nothing. The question of r0 about arrows at the two ledges is settled by the change of the floorplan.
""")
