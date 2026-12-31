import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='scope-north-rooms':
        e['text']=e['text'].replace('corridors up to the warps.','corridors up to the warps, with a short fading piece behind each (see open-corridor-ends).')
    if e['id']=='open-corridor-ends':
        e['applies_to']['box']=[976,848,1186,978]
        e['text']="By remark corridors-fade-behind-portals, each corridor is drawn in full up to its portal and fades out behind it. The walls in the drawing end at the portals on purpose: south at y 928 (x 979 to 1005), east at x 1136 (y 851 to 877 and y 915 to 941). Behind each lies a 48 px piece of floor in context (floor-5, floor-6, floor-7) with data-covered=\"no\"; compose adds its sides and the fade. Nobody gets behind the portals. Decorator: the coloured waves stand across the corridors at these three lines; the drawing has none."
    if e['id']=='loop-end-left-out':
        e['text']="In 3D the two east corridors join east of x 1136. Nobody gets behind the portals there, so the joining piece is left out, and the two corridors fade out side by side by x 1184 without meeting (remarks north-rooms-only and corridors-fade-behind-portals)."
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Report, map 9/11, regeneration run, round 0

## Remarks answered

- corridors-fade-behind-portals: done. Behind each of the three portals lies a piece of floor in `context`, as wide as the corridor and 48 px long, with data-covered="no": south x 979 to 1005, y 928 to 976 (floor-5); east x 1136 to 1184, y 851 to 877 (floor-6) and y 915 to 941 (floor-7). The corridors and their six side walls already reached the portals and are unchanged. In the preview all three fade out with solid sides and no seam.
- north-rooms-only: still followed, but for the ends above. The map holds the two north rooms and their three corridors. The hall, wings, south rooms and glacier passage stay out.

## Changed

- Only the three new pieces of floor. All else is as in the last run.

## Left out on purpose

- The far end of the north-east loop, which joins the two east corridors behind their portals: nobody gets there.
- Pilasters along the corridors, as small bumps (W-07).

## For the decorator

- The coloured waves across the three corridors, at the portals.

## Unsure

- The south piece ends at y 976, as the remark says. In the texture the corridor starts to bend into the round hall at about y 960. The fade is almost gone by there, so it does not show in the preview.
''')
