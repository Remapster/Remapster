import json
p='out/handoff.json'; h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='towers-from-above':
        h[i]={"applies_to":{"box":[735,892,1249,1312]},"for":["reviewer"],"id":"towers-upright","text":"The six stone towers are the stencil tower-beaucedine, upright and in its own size, at the places of the remark glacier-tower-stencil. Nothing of their plan is drawn, on purpose. The drawn door looks south on all six, as the stencil is never turned or mirrored here; in the game people enter the southwest and east towers from the east and the south tower from the north. The drawing has no areas tower-1 to tower-6 any more, so the towers stand in the group snowfields, with the ids tower-1 to tower-6 (4 is the east tower, 5 the southwest one)."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
