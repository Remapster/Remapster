import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='no-names':
        e['text']="The game map prints no name on this map but the title. The brief lists two ways to other maps of the zone, the teleporters from 73/5 and to 73/7; such ways get no label (E-04, N-08), so labels.json is empty on purpose."
    if e['id']=='teleporter-platforms':
        e['text']="The two platforms at (1024, 992) and (1024, 1120) are the stencil teleporter-aht-urhgan, upright, at 20 px in place of its own 24 px, as the remark platform-stencil asks. The game map does not draw them. The blue disc is the top of the platform, not water. The short ramp on the north side of the south platform has no lines across it in the texture, so it stays plain floor."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Zhayolm Remnants, map 73/6: decorator, round r0

There were no findings and one remark.

## Remarks
- `platform-stencil`: done. Both teleporter platforms are now the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (1024, 992) and (1024, 1120). The four old shapes (`teleporter-hall`, `teleporter-hall-disc`, `teleporter-south`, `teleporter-south-disc`) are out. The new ones are `platform-hall` and `platform-south`.

## Left as it was
- Labels: none. The game map prints only the title, and the two teleporters lead to other maps of the zone, which get no label.
- Water: the data has none. The blue discs are the tops of the platforms.
- Stairs: none. The short ramp up to the south platform has no lines across it in the texture.
- Columns and floor pattern: the game map draws none.

## Checked
The decor, label and leader checks report nothing. The preview was compared with the game map and the texture over the whole floor.

## Unsure
- In the texture the hall platform has a wider ornate border, about 28 px across, than the south one. The remark gives one size for both, so the border is not drawn.
- The ten large columns (eight in the hall, one each in the west and east chamber) could be drawn as small circles. They are left out, as on the game map.
- The other maps of this zone cannot be seen from here, so whether their platforms have the same size is not checked.
""")
