import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('geysers-not-drawn','no-arrows-at-geysers')]
h.append({"id":"geyser-ways-drawn","for":["reviewer","cartographer"],"text":"ledge-1 (J-3/c4), ledge-2 (H-9/d2) and ledge-3 (I-8/d4) each have a red arrow with a head at both ends (two-way.north-east, two-way.middle, two-way.east) and a small geyser (geyser.north-east, geyser.middle, geyser.east), as remark geyser-ways asks for this map: geysers carry players up there. This replaces F004. Sizes and places are those of the remark. The geysers stand 5 to 14 px from the brief's markers on purpose: the remark measured the holes in the 3D model. The game map draws neither. ledge-4 (E-10/b3) and ledge-5 (F-12/d2) have no geyser and keep their one-way arrows. The cartographer's handoffs that call all five ledges one way, down, are out of date for these three. If ledge-1, ledge-2 or ledge-3 moves, the geyser stays on its hole and the arrow has to move."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator's report, 191/1, r0

**Remark geyser-ways**: done. At ledge-1 (J-3/c4), ledge-2 (H-9/d2) and ledge-3 (I-8/d4) there is now a red arrow with a head at both ends across the ledge, and a small geyser over the hole in its mound. Sizes, places and angles are those of the remark; the ledges have not moved. The old one-way arrows there were already gone. The arrows at ledge-4 (E-10/b3) and ledge-5 (F-12/d2) stay as they were. There were no open findings, and nothing else changed.

I looked at the three places on the preview at zoom 8, beside the texture: each geyser covers the place of its hole as the remark gives it, and arrow, geyser and walls are clear of each other. I did not measure the holes again in the 3D model.

The whole decor:

- **Water**: ten hot pools in the pond colour with a thin edge, in the holes of the floorplan.
- **Decorations**: the rock at the north-west side of each large pool, traced from the texture, two one-way arrows, three two-way arrows and three geysers.
- **Stairs**: four flights in the covered ways, two in the north-west, one in the west, one in the south-west. Lines are 4 px apart, so there are fewer than the real steps.
- **Labels**: South Gustaberg where the game map prints it, North Gustaberg at its arrow. The game map names nothing else but the zone, in its title banner, and draws no landmarks.

Unsure:

- The geysers are very small on the whole map (14 by 16 px) and only read as geysers when zoomed in. There is no room for larger ones between ledge and arrow.
- At ledge-3 the geyser stands closest to its ledge, with only a narrow gap.
- The light border of the arrows pales the lines beside it. This is F003, for compose; it now shows at ledge-1, ledge-2 and ledge-3 too, and on short pieces of the walls beside them.
- The game map draws no pools. They are here because the floorplan leaves holes for them and they help people find their way.
- The small puddles, loose boulders and the rocks beside the small pools are left out.
""")
