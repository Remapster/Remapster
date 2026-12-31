import json
p='out/handoff.json';H=json.load(open(p))
H=[h for h in H if h['id'] not in('pond-filled','maw-leader')]
H+=[{"id":"pond-filled","for":["reviewer"],"applies_to":{"box":[1108,1200,1132,1232]},"text":"The hollow at (1120, 1216) is a pond and no pit (cartographer's remark hollows-with-water). It is filled with rm-f-pond up to wall-45, which is its edge, so no thin edge was added. The game map draws no water there."},
{"id":"maw-leader","for":["reviewer"],"applies_to":{"box":[1020,1184,1412,1278]},"text":"The name West Sarutabaruta [S] (teleport.maw_present_right:95) moved 24 px down and its leader has a bend, so that it passes south of the pond and the stone tables. Before, it ran across the pond. The leader still crosses two arms of the road and the cliff line wall-15; the field beside the maw has no free room for the name."}]
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, 115/0, r0

## Changed in this run
- Pond in I-9 at (1120, 1216): filled with the pond colour up to its line, as the cartographer's remark hollows-with-water asks. It was a dry pit before.
- West Sarutabaruta [S]: the name moved 24 px down and its leader got a bend. The leader ran across the pond; it now passes south of the pond and the stone tables.

## Remarks
All five were carried out in the run before. I looked at each again on the new preview and changed nothing.
- horutoto-towers-on-their-place: the three towers are the stencil tower-horutoto, with the middle of the foot at (816, 536), (752, 1368) and (1216, 1032). The stencil is 40 by 53 px in its own size; the remark says about 36 by 48.
- northwest-ruins-leader: a leader in place of the arrow, by the points of the remark. It ends at about y 455 instead of 446, as the added line Map #1 reaches down to 446.
- no-hills-on-open-ground: the 14 hill signs are gone, and hill.c3 too, as it is about twice as wide as the rock under it.
- banner-windurst: the banner stands in the southeast at (1584, 1095), at 80 % of its size. In the run before, full size was free nowhere.
- balga-tunnel-one-way: the red arrow crosses the ledge at (860, 1201) and points east.

## Unsure
- The leader of West Sarutabaruta [S] crosses the road twice and the cliff once. The place of the maw is set by hand in the data and not exact.
- The banner: the tool listed a place in the northeast nearer to the gates of Windurst in the run before. The southeast is what the remark names.
- The drops at the four long ledges of the field come from the simulated walker; nobody has tried them in the game.
- The reports still list Outer Horutoto Ruins (southwest) on water, and the leaders of Outpost and Inner Horutoto Ruins, which cross a road and the cliff.
''')
