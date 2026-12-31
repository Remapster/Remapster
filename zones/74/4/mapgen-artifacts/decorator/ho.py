import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='teleporter-platforms':
        e['text']="The four platforms are not on the game map. All four are the stencil teleporter-aht-urhgan, 20 px instead of its own 24, upright, as the remark platform-stencil asks. The stencil has a pillar at each corner; in the data only the platforms in H-9 (960,1152) and I-7 (1088,896) have four posts, those at (1024,960) and (1024,1088) have none. That difference is known: the remark wants one drawing for all four. People can walk on them, and their blue discs are no water."
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator report, map 74/4, r0 (regeneration)

- platform-stencil, done: the four teleporter platforms are now the stencil `teleporter-aht-urhgan`, upright, 20 px square, with their middles at (960,1152), (1024,1088), (1088,896) and (1024,960). All 16 old platform shapes are taken out.

Nothing else changed: two flights of stairs, ten wide columns, no water, and no labels, as the game map prints no names and the data has no exit to another zone.

Unsure of:
- The stencil shows a pillar at each corner. In the data only the platforms in H-9 (960,1152) and I-7 have posts; the other two have none. All four are drawn alike, as the remark asks.
- Each of the six chambers also has four thinner columns, which are still left out. If 74/5 draws them in chambers like these, they belong here too, with r 4.
""")
