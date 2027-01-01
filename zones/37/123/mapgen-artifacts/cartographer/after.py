import json
from PIL import Image, ImageChops
a=Image.open('scratch/before.png').convert('RGB'); b=Image.open('preview/map.png').convert('RGB')
d=ImageChops.difference(a,b); k=2048/a.width
print('size',a.size,'changed box px',[round(v*k) for v in d.getbbox()])
w,h=d.size
m=d.crop((0,0,w,int(1408/k))).getbbox(); print('changed above y 1408:',m)
mid=d.crop((int(974/k),0,int(1074/k),h)).getbbox(); print('changed between the chambers:',mid)
p='out/handoff.json'; H=json.load(open(p))
for e in H:
    if e['id']=='chamber-pillars':
        e['text']=("Remark rim-pieces-pale: in each shaft chamber five short lines, the pillars, cut the sloping rim into six pieces. "
        "The two beside the corridor join it on foot and keep full lines. The four behind the pillars are cut off, so their lines are paler on purpose (F-03, data-unreached): "
        "the outer wall there, the three pillars between them, and the shaft's edge along them. Their floor stays as it is. "
        "The two upper pillars, the platform and the way to it have full lines. "
        "The shaft's outline, wall-17 and wall-23, is one closed pale line for the pit fill; wall-30 and wall-33 lie on it as full lines where people get to, so the double line there is meant.")
    if e['id']=='chamber-east':
        e['text']+=" The marker map_to_a belongs on the platform, at about (1151,1455), not on the rim (remark rim-pieces-pale)."
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Temenos, map 37/123, round r0 (regeneration)

No findings to answer. One new remark, rim-pieces-pale. There is no game map to compare with. The rest of the drawing is as it was.

## Remarks
- **rim-pieces-pale**: done in both shaft chambers, alike. The four rim pieces behind the pillars have the paler lines of F-03: the outer wall there, the three pillars between them and the shaft's edge along them. Their floor is unchanged. The platform, the way to it, the two rim pieces beside the corridor and the two pillars that border them keep full lines. The marker is the decorator's; the brief now has it on the platform, at (1151,1455), and the handoff says so.
- **shut-gates**: stays as drawn in the last run, nothing changed.

## How it is drawn
- The outer wall of each chamber is now three lines, cut where the two upper pillars meet it.
- The shaft's outline must be one closed line for its brown fill, so it is pale as a whole, with a full line over it along the platform and the two joined pieces.

## Left out or moved on purpose, as before
- Side niches with blind doors and small bumps of the outer walls (W-07).
- The windows between the small rooms and the west and east halls are closed: the sill is about 1 yalm high.
- The flat catching planes at -4 and -20 in the shafts, and the feet of the pillars in the middle hall.
- The loose traced lines in the shafts and at the door frames.

## Unsure
- The remark does not name the two rim pieces beside the corridor. I kept them full, as they join the corridor on foot.
- Whether the platforms in the shaft chambers are lifts that need the label Elevator (E-10). Only the data has floor there. The remark calls them teleporter shafts, which speaks against it.
- Remark shut-gates names "the sides" as a way into the middle hall. I know of no way up there from the halls below but the two north ramps. This changes no line.
''')
