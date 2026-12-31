import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='shelves-no-arrow':
        e['text']="No one-way arrows (E-09) at the two short ledges on the east side of the slope. By the cartographer's handoff slope-shelves, each shelf meets the slope at its north end, so people who step off walk straight back up the same slope: the case E-09 leaves without an arrow. stops.geojson lists no drop on this map. A small arrow would fit in the way, so size is not the reason."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, map 174/15 (Kuftal Tunnel), r0

No shapes and no labels were added; `decor.svg` and `labels.json` stay empty on purpose. There were no remarks and no findings to answer.

- **Ticket (W-05)**: it is about wall and ledge lines, which are the cartographer's. The two ledges on the slope are still in the floorplan; the cartographer's handoff `slope-shelves` gives the reason. Nothing in the decor depends on them.
- **Game map**: it draws only the cave wall. It has no water, landmark, symbol or name but the title, which mapgen adds.
- **Stairs**: none. The slope to the lowest chamber (G-9, G-10) is sand with broken ribs of rock, seen in the texture and the height map.
- **Exits**: none on this map. The passage to 174/2 in F-5 has no label (E-04).
- **Checked**: the new preview beside the game map, over the whole tunnel, and the slope at zoom 5. The reports on labels, leaders, decor and reach have nothing open, though the first three had nothing to check.
- **Handoff**: the entry `shelves-no-arrow` has a new reason. The old one said an arrow would be too wide, but it can be made smaller (L-06).

## Unsure

- The two ledges on the slope have no one-way arrow (E-09), because the slope itself leads back up. E-09 also asks for arrows at drops in a tunnel where another way leads round. If the reviewer reads the ledges that way, this is the place.
""")
