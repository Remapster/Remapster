import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-names':
        e['text']="labels.json is empty on purpose. Apart from the title, the game map prints no name, and the brief and the data name no hall. The brief lists a way to Alzadaal Undersea Ruins at (964, 1387), set by hand and not exact: it has no exit id and lies on no floor, past the closed south end, so it has no label (E-04). The teleporters lead to map 73/2 and are passages, which get no name; they and the assault seal are markers (N-02)."
    if e['id']=='teleporter-platforms':
        e['text']="The four teleporter platforms are the stencil teleporter-aht-urhgan at 20 by 20 px, upright, as the remark platform-stencil asks. That is smaller than the stencil's own 24 px on purpose. The game map does not show them; the texture does."
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Decorator report, map 73/1 (Zhayolm Remnants), round r0

## Remarks

- **platform-stencil**, done: the four teleporter platforms are now the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with their middles at (832, 960), (1088, 960), (1088, 1216) and (832, 1216). The eight old shapes are taken out. The new ids are `teleporter-platform-a` to `-d`, by the letters of the markers.

There were no open findings.

## The map

- **Stairs**: unchanged, 14 flights of five lines each.
- **Water and landmarks**: none; the game map draws none.
- **Labels**: none; the game map prints no name but the title.

## Unsure

- The brief lists a way to Alzadaal Undersea Ruins at (964, 1387), set by hand and not exact. It lies on no floor, past the closed south end, and has no exit id, so it has no label.
- At 20 px the stencil's outline is about 1 to 2 px inside the pillars that the texture shows at the corners. I kept the size the remark gives.
- The other maps of the zone are not in this folder, so I did not compare their platforms.
""")
