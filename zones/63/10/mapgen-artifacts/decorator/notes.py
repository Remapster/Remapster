import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='lava-ochre':
        e['text']=("lava-1 to lava-19 have no thin edge (F001). Their fill (rm-f-canopy, as on 63/2) has exactly the outline of wall-1 to wall-19, and lies on the water layer, so that it stays under the wall lines. "
        "For ticket-2026-12-31, lava-1 to lava-5 took the new outlines of wall-3, wall-4, wall-8, wall-9 and wall-11. The rock inside wall-13 has no fill.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator's report, map 63/10 (Lebros Cavern), round r0 of the run of 2026-12-31

**ticket-2026-12-31: done for the decorator's part**
- The cartographer had already ended the arms of the five large lava pools earlier. lava-1 to lava-5 now have exactly the new outlines of wall-3, wall-4, wall-8, wall-9 and wall-11.
- No fill is left in the openings: the rocks inside each pool join the floor of the hall. The five fills are one shape, turned and moved.
- The other 14 fills still match their wall lines and are unchanged.

**As before**
- The lava is the darker ochre of `rm-f-canopy`, on the water layer. The rock inside wall-13 stays without fill.
- No labels: the game map prints only the title, and the map has no exits.
- No stairs: the slopes in the tunnels show no lines across them in the texture, so they are ramps.
- Left out: a sliver of lava near (973, 1138), and low rock humps in the north-west cave, about 1 yalm high.

**Unsure**
- The openings are 7 px from the middle of one line to the middle of the other, so about 4 px of floor show between the lines. At zoom 2 they read as open, but small.
- The pools of 63/2 and 63/4 cannot be seen from here, so whether these match them is for the reviewer to check.
''')
