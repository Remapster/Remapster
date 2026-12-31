import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-names':
        e['text']="labels.json is empty on purpose. The game map prints no name on this map but the title. The brief now lists two ways out, set by hand and without an id: to Alzadaal Undersea Ruins (72) at (1024, 1450) and to map 75/2 at the teleporter. The first point lies on no floor, 12 px south of the closed end of the entry corridor, so it has no label (E-04); a teleporter inside the zone has none either (N-02)."
        e['applies_to']['box']=[736,832,1312,1460]
    if e['id']=='teleporter-landmark':
        e['text']="The game map leaves the teleporter out. It is drawn with the stencil teleporter-aht-urhgan, upright, its middle at (1024, 1216), at 20 px in place of its own 24, as the remark platform-stencil asks. The smaller size is meant."
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 75/1, round r0

One remark, no findings. Only the teleporter changed; the rest of the decor is as it was.

- **platform-stencil**: done. The old drawing (teleporter.base, teleporter.disc) is out. The stencil `teleporter-aht-urhgan` stands in its place, upright, 20 px square, its middle at (1024, 1216).
- **Stairs**: 12 flights, unchanged.
- **Great hall**: the four low plinths and the middle column, unchanged. The game map does not show them.
- **Water, gold buildings, woods**: none on this map.
- **Labels**: none. The game map prints only the title.

Unsure of:

- Whether the way out to Alzadaal Undersea Ruins should have a name. The brief now lists it at (1024, 1450), set by hand and not exact. That point is 12 px south of the closed end of the entry corridor, on no floor, so I left it without a label (E-04).
- Whether the editors want the plinths and the column, which the game map leaves out. The walkable data counts the plinths as floor, but their paper fill reads as not walked on.
''')
