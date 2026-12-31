import re,json
p='out/decor.svg';s=open(p).read()
C={'west-north-end-chamber':(960,768),'east-north-end-chamber':(1088,768),'east-hall-end-chamber':(1216,896),
'west-south-end-chamber':(896,1152),'east-south-end-chamber':(1152,1152),'west-hall-end-chamber':(832,896)}
for k,(x,y) in C.items():
    s,n=re.subn(rf'<path id="teleporter-{k}"[^>]*/>\n<circle id="teleporter-{k}-disc"[^>]*/>',
      f'<use id="platform-{k}" data-layer="landmarks" href="#rm-teleporter-aht-urhgan" x="{x-10}" y="{y-10}" width="20" height="20"/>',s)
    assert n==1,k
assert 'id="teleporter-' not in s
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='teleporter-landmarks':
        e['text']="Six landmarks, the stencil teleporter-aht-urhgan at 20 by 20 px (its own size is 24), stand for the teleporter platforms in the chambers where the way ends. The size, the middles and the stencil are what the remark platform-stencil asks for; it replaces the square with a disc of F001. The game map does not draw the platforms; they are how players get on. The blue discs in the texture are not water."
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Silver Sea Remnants, map 76/3, round r0 (regeneration)

- Remark platform-stencil: done. The six teleporter platforms are now the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, on the middles the remark gives: (960,768), (1088,768), (1216,896), (896,1152), (1152,1152), (832,896). The twelve old shapes are taken out.
- Nothing else of the decor is changed. The two flights of stairs stay as they were.
- No water: the blue discs in the texture are the teleporters.
- No labels: the game map prints only the title, and no exit in the data has a label.
- Left out, as on the game map: the columns and the low bases in the halls.

## Unsure

- The game map does not draw the teleporters. They are there because the remark asks for them and players go on from them.
""")
