import json
json.dump([
{"id":"no-wood","for":["reviewer"],"text":"Remark decorator:wood-round-the-arena: no wood is drawn because the data shows none. The rim is the ragged edge of a floating platform with open air behind it, in the height map and in the 3D views. What stops people there are unseen walls.","applies_to":{"box":[456,520,1592,1528]}},
{"id":"altaieu-place","for":["reviewer"],"text":"The name Al'Taieu stands beside the west ruin, as the brief's table of exits puts the way at (824, 1140), set by hand and not exact. The brief's marker promyvion_exit, which features.geojson gives zone 33 (Al'Taieu), is at (752, 1288), about 165 px away. The data here does not settle which is the true spot. If it is the marker, the name belongs beside that.","applies_to":{"box":[655,1080,890,1300]}},
{"id":"scrub-from-data","for":["reviewer"],"text":"The eight tufts are not invented: each stands at a clump of low scrub seen in the texture map, the height map or the 3D views. One tuft stands for a whole clump.","applies_to":{"box":[715,650,1325,1240]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 38/102 (Apollyon), r0

## Remark
- **decorator:wood-round-the-arena**: nothing to draw. I looked from the middle, from both arms and from the air: no wood stands round the ground. The platform ends in open air, and unseen walls stop people at its edge. There are only a few clumps of low scrub inside.

## Drawn
- West ruin: three low steps round the dais, four pillars.
- East ruin: two low steps round the dais, four pillars at the inner ends of the broken walls.
- The pillar at the north end of the lone wall, and the single pillar near it.
- Eight tufts, one for each clump of scrub in the data.
- The name Al'Taieu, small and pale, beside the west ruin, without an arrow, as there is no zone line.
- No water: the data has none. No one-way arrows: no drop leads down here.

## Unsure
- **Where the way to Al'Taieu is.** The table of exits says (824, 1140), "not exact". The marker promyvion_exit, with Al'Taieu's zone number, is at (752, 1288). I followed the table.
- **The tufts.** The game has no map here to say whether they should show. They can go without loss to the rest.
""")
